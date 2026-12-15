"""
Drop-down Form Field for Bugsink Messaging Backends
====================================================

Bugsink 2.7.0+ derives the canonical API's schema for every messaging
backend from its config form (alerts/api_schema.py, config_schema()).
That function supports forms.CharField (and subclasses) and
forms.IntegerField only; any other field raises NotImplementedError while
alerts/serializers.py is imported, so a single forms.ChoiceField stops
Bugsink from starting.

StringChoiceField is a CharField that renders as a <select> and accepts
only the given choices. The UI, the validation and the stored JSON value
stay the same as with forms.ChoiceField, and the API schema documents it
as a string whose description lists the allowed values.

Compatible with: Bugsink 2.1.x+
"""

from django import forms


class StringChoiceField(forms.CharField):
    """CharField with a fixed set of allowed values, rendered as a drop-down."""

    default_error_messages = {
        "invalid_choice": "Select a valid choice. %(value)s is not one of the available choices.",
    }

    def __init__(self, *, choices, help_text="", **kwargs):
        self.choices = list(choices)
        allowed = ", ".join(value for value, _ in self.choices)
        help_text = f"{help_text} (one of: {allowed})" if help_text else f"One of: {allowed}"
        kwargs.setdefault("widget", forms.Select)
        super().__init__(help_text=help_text, **kwargs)
        self.widget.choices = self.choices

    def validate(self, value):
        super().validate(value)
        if value in self.empty_values:
            return
        if value not in {str(choice) for choice, _ in self.choices}:
            raise forms.ValidationError(
                self.error_messages["invalid_choice"],
                code="invalid_choice",
                params={"value": value},
            )
