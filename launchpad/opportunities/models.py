from django.db import models
from django.utils import timezone


class Opportunity(models.Model):
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    eligibility = models.TextField(blank=True)
    deadline = models.DateField()
    link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["deadline", "-created_at"]

    def __str__(self) -> str:
        return f"{self.company} - {self.role}"

    @property
    def days_left(self) -> int:
        today = timezone.now().date()
        return (self.deadline - today).days

    @property
    def severity(self) -> str:
        days = self.days_left
        if days < 3:
            return "red"
        if days <= 7:
            return "yellow"
        return "green"
