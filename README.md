# django-entry

Minimal, reusable Django building blocks for "content with a revision history" —
title, markdown body, who edited it, and a diff between any two versions. Nothing else.


## Usage

```python
from django.db import models
from entry.models import AbstractEntryRevision

class Post(models.Model):
    title = models.CharField(max_length=200)
    current_revision = models.OneToOneField("PostRevision", null=True, blank=True,
                                             on_delete=models.SET_NULL, related_name="+")

class PostRevision(AbstractEntryRevision):
    post = models.ForeignKey(Post, related_name="revisions", on_delete=models.CASCADE)

    class Meta(AbstractEntryRevision.Meta):
        unique_together = ("post", "revision_number")
```

```bash
pip install -e ./django_entry
```
