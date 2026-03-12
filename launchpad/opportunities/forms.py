from django import forms

from .models import Opportunity
from .utils import parse_opportunity_message


class OpportunityForm(forms.ModelForm):
    message_text = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 5, "placeholder": "Paste message here..."}),
        help_text="Optional: paste a message to auto-extract fields.",
    )

    class Meta:
        model = Opportunity
        fields = ["company", "role", "eligibility", "deadline", "link", "message_text"]
        widgets = {
            "deadline": forms.DateInput(attrs={"type": "date"}),
            "eligibility": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Allow message-only submission; enforce required fields in clean().
        for field_name in ["company", "role", "deadline", "link", "eligibility"]:
            self.fields[field_name].required = False

    def clean(self):
        cleaned_data = super().clean()
        message_text = (cleaned_data.get("message_text") or "").strip()
        parsed = parse_opportunity_message(message_text) if message_text else {}

        for field in ["company", "role", "eligibility", "deadline", "link"]:
            if not cleaned_data.get(field) and parsed.get(field):
                cleaned_data[field] = parsed.get(field)

        if not cleaned_data.get("company"):
            self.add_error("company", "Company is required (or provide a message to extract it).")
        if not cleaned_data.get("role"):
            self.add_error("role", "Role is required (or provide a message to extract it).")
        if not cleaned_data.get("deadline"):
            self.add_error("deadline", "Deadline is required (or provide a message to extract it).")

        return cleaned_data
