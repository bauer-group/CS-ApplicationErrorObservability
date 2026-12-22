"""
Task Arguments for Bugsink Messaging Backends
=============================================

Snappea logs the arguments of every task it starts ("Starting ... with
(args), {kwargs}") and stores them in its queue table until then. The
backend tasks therefore receive only non-secret values (the id of their
MessagingServiceConfig, issue id, display texts) and read the config,
secrets included, inside the task. Bugsink's own backends do the same
since 2.7.0 (load_service_config in alerts/service_backends/base.py).

Compatible with: Bugsink 2.1.x+
"""

import functools

try:
    from .base import load_service_config  # Bugsink 2.7.0+
except ImportError:  # older base images: same semantics as Bugsink's helper
    import json

    def load_service_config(service_config_id):
        """Return the stored config dict, or None if the service was deleted after the task was queued."""
        from alerts.models import MessagingServiceConfig

        try:
            return json.loads(MessagingServiceConfig.objects.get(id=service_config_id).config)
        except MessagingServiceConfig.DoesNotExist:
            return None


def ignore_legacy_config_args(arg_count):
    """Run tasks that an older image queued with the backend's settings in front of the arguments.

    Up to 1.0.3 every task received its settings (secrets included) as leading positional arguments, followed by
    the arguments the task takes now. A task still queued at upgrade time keeps only its last arg_count positional
    arguments and reads the settings from the database like any other task, so it neither fails nor uses stale
    values.
    """
    def decorator(task):
        @functools.wraps(task)  # keeps the task name, which Snappea uses to look up queued tasks
        def wrapper(*args, **kwargs):
            return task(*args[-arg_count:], **kwargs)
        return wrapper
    return decorator
