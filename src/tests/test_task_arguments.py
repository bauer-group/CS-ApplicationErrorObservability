"""
Tests: backend tasks receive no secrets as arguments
====================================================

Snappea logs the arguments of every task it starts and stores them in
its queue table until then. The backends must therefore queue only
non-secret values and let the task load the config (tokens, webhook
URLs, routing keys, secret headers) when it runs. The tests queue real
Snappea tasks, inspect the queue table, then run the queued tasks the
way the foreman does (registry lookup, JSON-decoded arguments).

Run inside the built image, see docs/NOTIFICATION_BACKENDS.md
("Automated Tests").
"""

import json
from base64 import b64decode
from unittest.mock import Mock, patch

from alerts.models import MessagingServiceConfig
from alerts.tasks import send_new_issue_alert
from bugsink.test_utils import TransactionTestCase25251 as TransactionTestCase
from issues.factories import get_or_create_issue
from projects.models import Project
from snappea import registry
from snappea.models import Task


GITHUB_TOKEN = "SECRET-github-token-4c1f"
JIRA_TOKEN = "SECRET-jira-token-9b2e"
TEAMS_URL = "https://example.webhook.office.com/webhookb2/SECRET-teams-path-77d0"
PAGERDUTY_KEY = "SECRETpagerdutyroutingkey0000a1b"  # 32 characters, as the form requires
WEBHOOK_URL = "https://hooks.example.com/SECRET-webhook-path-31aa"
WEBHOOK_SECRET = "SECRET-webhook-header-value-e5c3"
WEBHOOK_CUSTOM = "SECRET-custom-header-value-08f6"

SECRETS = [GITHUB_TOKEN, JIRA_TOKEN, TEAMS_URL, PAGERDUTY_KEY, WEBHOOK_URL, WEBHOOK_SECRET, WEBHOOK_CUSTOM]

CONFIGS = {
    "github_issues": {
        "repository": "example-org/example-repo", "access_token": GITHUB_TOKEN,
        "labels": ["bugsink"], "assignees": [], "alert_filter": "new_only",
    },
    "jira_cloud": {
        "jira_url": "https://example.atlassian.net", "user_email": "bot@example.com", "api_token": JIRA_TOKEN,
        "project_key": "BUG", "issue_type": "Bug", "labels": [], "alert_filter": "new_only",
    },
    "microsoft_teams": {
        "webhook_url": TEAMS_URL, "channel_name": "#alerts", "mention_users": [], "title_color": "attention",
    },
    "pagerduty": {
        "routing_key": PAGERDUTY_KEY, "default_severity": "error", "service_name": "Bugsink", "include_link": "yes",
    },
    "webhook": {
        "webhook_url": WEBHOOK_URL, "http_method": "POST", "secret_header": "X-Webhook-Secret",
        "secret_value": WEBHOOK_SECRET, "custom_headers": {"X-Custom": WEBHOOK_CUSTOM}, "payload_type": "full",
    },
}

TASK_PREFIX = {
    "github_issues": "alerts.service_backends.github_issues.github_issues_",
    "jira_cloud": "alerts.service_backends.jira_cloud.jira_cloud_backend_",
    "microsoft_teams": "alerts.service_backends.microsoft_teams.microsoft_teams_",
    "pagerduty": "alerts.service_backends.pagerduty.pagerduty_",
    "webhook": "alerts.service_backends.webhook.webhook_",
}

# Number of settings that 1.0.3 and older passed in front of the remaining task arguments.
LEGACY_SETTINGS_COUNT = {"github_issues": 4, "jira_cloud": 6, "microsoft_teams": 4, "pagerduty": 4, "webhook": 6}


def _ok_response():
    response = Mock()
    response.status_code = 200
    response.raise_for_status.return_value = None
    return response


class OutgoingRequests:
    """Patch every HTTP call the five backends make and record what they would have sent."""

    def __enter__(self):
        ok = _ok_response()
        self._patches = [
            # GitHub Issues and PagerDuty call requests.post directly, after validating their fixed API host.
            patch("requests.post", return_value=ok),
            patch("alerts.service_backends.github_issues.validate_webhook_url"),
            patch("alerts.service_backends.pagerduty.validate_webhook_url"),
            # Jira Cloud and Microsoft Teams use Bugsink's SSRF-safe safe_post().
            patch("alerts.service_backends.base.BaseWebhookBackend.safe_post", return_value=ok),
            # The generic webhook supports PUT/PATCH too and has its own safe_request().
            patch("alerts.service_backends.webhook.WebhookBackend.safe_request", return_value=ok),
        ]
        self.requests_post, _, _, self.safe_post, self.safe_request = [p.start() for p in self._patches]
        return self

    def __exit__(self, *exc):
        for p in self._patches:
            p.stop()

    def all_calls(self):
        return self.requests_post.call_args_list + self.safe_post.call_args_list + self.safe_request.call_args_list


class TaskArgumentTests(TransactionTestCase):
    databases = {"default", "snappea"}

    def setUp(self):
        super().setUp()
        self.project = Project.objects.create(name="Test project")
        issue, _ = get_or_create_issue(project=self.project)
        self.issue_id = str(issue.id)
        self.services = {
            kind: MessagingServiceConfig.objects.create(
                project=self.project, display_name=f"Test {kind}", kind=kind, config=json.dumps(config))
            for kind, config in CONFIGS.items()
        }

    def _queue_test_messages_and_a_new_issue_alert(self):
        for service in self.services.values():
            service.get_backend().send_test_message()
        send_new_issue_alert(self.issue_id)  # Bugsink's own entry point, as after digesting a new issue

    def _run_queued_tasks(self):
        """Run the queued tasks like Snappea's foreman: look up the task by name, JSON-decode its arguments."""
        tasks = list(Task.objects.order_by("id"))
        Task.objects.all().delete()
        for task in tasks:
            registry[task.task_name](*json.loads(task.args), **json.loads(task.kwargs))
        return tasks

    def _assert_settings_used(self, requests_made):
        """Every backend reached its target with the secrets stored in its config."""
        github = [c for c in requests_made.requests_post.call_args_list if "api.github.com" in c.args[0]]
        self.assertEqual(len(github), 2)
        for call in github:
            self.assertEqual(call.kwargs["headers"]["Authorization"], f"Bearer {GITHUB_TOKEN}")

        pagerduty = [c for c in requests_made.requests_post.call_args_list if "pagerduty.com" in c.args[0]]
        self.assertEqual(len(pagerduty), 2)
        for call in pagerduty:
            self.assertEqual(json.loads(call.kwargs["data"])["routing_key"], PAGERDUTY_KEY)

        jira = [c for c in requests_made.safe_post.call_args_list if c.args[0].startswith("https://example.atlassian")]
        self.assertEqual(len(jira), 2)
        for call in jira:
            credentials = b64decode(call.kwargs["headers"]["Authorization"].split(" ", 1)[1]).decode()
            self.assertEqual(credentials, f"bot@example.com:{JIRA_TOKEN}")

        teams = [c for c in requests_made.safe_post.call_args_list if c.args[0] == TEAMS_URL]
        self.assertEqual(len(teams), 2)

        webhook = requests_made.safe_request.call_args_list
        self.assertEqual(len(webhook), 2)
        for call in webhook:
            self.assertEqual(call.args[:2], ("POST", WEBHOOK_URL))
            self.assertEqual(call.kwargs["headers"]["X-Webhook-Secret"], WEBHOOK_SECRET)
            self.assertEqual(call.kwargs["headers"]["X-Custom"], WEBHOOK_CUSTOM)

        for service in self.services.values():
            service.refresh_from_db()
            self.assertIsNone(service.last_failure_timestamp, f"{service.kind}: {service.last_failure_error_message}")

    def test_queued_tasks_contain_no_secrets(self):
        self._queue_test_messages_and_a_new_issue_alert()

        tasks = list(Task.objects.order_by("id"))
        self.assertEqual(len(tasks), 2 * len(CONFIGS))
        queue_content = json.dumps([[t.task_name, t.args, t.kwargs] for t in tasks])
        for secret in SECRETS:
            self.assertNotIn(secret, queue_content)

        queued = {(t.task_name, t.args) for t in tasks}
        for kind, service in self.services.items():
            self.assertIn(
                (TASK_PREFIX[kind] + "send_test_message", json.dumps(["Test project", f"Test {kind}", service.id])),
                queued)
            self.assertIn(
                (TASK_PREFIX[kind] + "send_alert", json.dumps([self.issue_id, "New issue", "a", "NEW", service.id])),
                queued)

    def test_tasks_load_the_settings_when_they_run(self):
        self._queue_test_messages_and_a_new_issue_alert()
        with OutgoingRequests() as requests_made:
            self.assertEqual(len(self._run_queued_tasks()), 2 * len(CONFIGS))
        self._assert_settings_used(requests_made)

    def test_tasks_queued_by_older_images_still_run_with_current_settings(self):
        stale = "stale-value-from-old-queue"
        for kind, service in self.services.items():
            legacy_prefix = [stale] * LEGACY_SETTINGS_COUNT[kind]
            Task.objects.create(task_name=TASK_PREFIX[kind] + "send_test_message",
                                args=json.dumps(legacy_prefix + ["Test project", f"Test {kind}", service.id]))
            Task.objects.create(task_name=TASK_PREFIX[kind] + "send_alert",
                                args=json.dumps(legacy_prefix + [self.issue_id, "New issue", "a", "NEW", service.id]))

        with OutgoingRequests() as requests_made:
            self._run_queued_tasks()

        self._assert_settings_used(requests_made)
        self.assertNotIn(stale, repr(requests_made.all_calls()))

    def test_tasks_of_a_deleted_service_send_nothing(self):
        self._queue_test_messages_and_a_new_issue_alert()
        MessagingServiceConfig.objects.all().delete()

        with OutgoingRequests() as requests_made:
            self._run_queued_tasks()

        self.assertEqual(requests_made.all_calls(), [])
