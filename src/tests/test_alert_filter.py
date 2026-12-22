"""
Tests: alert filter of the Jira Cloud and GitHub Issues backends
================================================================

"Only NEW issues" (alert_filter=new_only) must create a ticket for a new
issue and skip regressions and unmutes. Bugsink's own entry points
(alerts/tasks.py) pass the reason code ("NEW", "REGRESSED", "UNMUTED")
as alert_reason and the display text ("New issue", ...) as
state_description, so the tests go through those entry points.

Run inside the built image, see docs/NOTIFICATION_BACKENDS.md
("Automated Tests").
"""

import json
from unittest.mock import patch

from alerts.models import MessagingServiceConfig
from alerts.service_backends import github_issues, jira_cloud
from alerts.tasks import send_new_issue_alert, send_regression_alert, send_unmute_alert
from bugsink.test_utils import TransactionTestCase25251 as TransactionTestCase
from issues.factories import get_or_create_issue
from projects.models import Project


FILTERED_BACKENDS = {
    "github_issues": {
        "config": {
            "repository": "example-org/example-repo",
            "access_token": "dummy-github-token",
            "labels": [],
            "assignees": [],
        },
        "send_alert": github_issues.github_issues_send_alert,
        "send_test_message": github_issues.github_issues_send_test_message,
    },
    "jira_cloud": {
        "config": {
            "jira_url": "https://example.atlassian.net",
            "user_email": "bot@example.com",
            "api_token": "dummy-jira-token",
            "project_key": "BUG",
            "issue_type": "Bug",
            "labels": [],
        },
        "send_alert": jira_cloud.jira_cloud_backend_send_alert,
        "send_test_message": jira_cloud.jira_cloud_backend_send_test_message,
    },
}

UNSET = object()


class AlertFilterTests(TransactionTestCase):

    def setUp(self):
        super().setUp()
        self.project = Project.objects.create(name="Test project")
        issue, _ = get_or_create_issue(project=self.project)
        self.issue_id = str(issue.id)

    def _configure(self, kind, alert_filter):
        config = dict(FILTERED_BACKENDS[kind]["config"])
        if alert_filter is not UNSET:
            config["alert_filter"] = alert_filter
        return MessagingServiceConfig.objects.create(
            project=self.project, display_name=f"Test {kind}", kind=kind, config=json.dumps(config))

    def _alerts_sent(self, kind, send):
        """Run send() and return the alert_reason of every task the backend queued."""
        with patch.object(FILTERED_BACKENDS[kind]["send_alert"], "delay") as delay:
            send()
        # The task's positional arguments end with (..., alert_reason, service_config_id).
        return [call.args[-2] for call in delay.call_args_list]

    def _send_all_kinds(self):
        send_new_issue_alert(self.issue_id)
        send_regression_alert(self.issue_id)
        send_unmute_alert(self.issue_id, "volume")

    def test_new_only_creates_a_ticket_for_a_new_issue_only(self):
        for kind in FILTERED_BACKENDS:
            with self.subTest(kind=kind):
                service = self._configure(kind, "new_only")
                self.assertEqual(self._alerts_sent(kind, self._send_all_kinds), ["NEW"])
                service.delete()

    def test_missing_filter_defaults_to_new_only(self):
        for kind in FILTERED_BACKENDS:
            with self.subTest(kind=kind):
                service = self._configure(kind, UNSET)
                self.assertEqual(self._alerts_sent(kind, self._send_all_kinds), ["NEW"])
                service.delete()

    def test_all_creates_a_ticket_for_every_alert(self):
        for kind in FILTERED_BACKENDS:
            with self.subTest(kind=kind):
                service = self._configure(kind, "all")
                self.assertEqual(self._alerts_sent(kind, self._send_all_kinds), ["NEW", "REGRESSED", "UNMUTED"])
                service.delete()

    def test_new_only_lets_test_alerts_through(self):
        for kind in FILTERED_BACKENDS:
            with self.subTest(kind=kind):
                service = self._configure(kind, "new_only")
                backend = service.get_backend()
                sent = self._alerts_sent(kind, lambda: backend.send_alert(self.issue_id, "Test", "a", "TEST"))
                self.assertEqual(sent, ["TEST"])
                service.delete()

    def test_new_only_does_not_block_test_messages(self):
        for kind, backend_info in FILTERED_BACKENDS.items():
            with self.subTest(kind=kind):
                service = self._configure(kind, "new_only")
                with patch.object(backend_info["send_test_message"], "delay") as delay:
                    service.get_backend().send_test_message()
                delay.assert_called_once()
                service.delete()
