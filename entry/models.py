from django.conf import settings
from django.db import models
from django.utils import timezone


class AbstractEntryRevision(models.Model):
    content = models.TextField(help_text="Markdown source.")
    title = models.CharField(max_length=512)
    revision_number = models.PositiveIntegerField(editable=False)
    previous_revision = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    created = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        abstract = True
        get_latest_by = "revision_number"
        ordering = ["-revision_number"]
