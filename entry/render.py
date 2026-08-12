import markdown
from django.utils.safestring import mark_safe

MARKDOWN_EXTENSIONS = ["fenced_code", "tables", "nl2br"]


def render_markdown(content):
    return mark_safe(markdown.markdown(content or "", extensions=MARKDOWN_EXTENSIONS))
