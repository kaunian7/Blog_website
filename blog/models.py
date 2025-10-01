from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100, default="Anonymous")  # Optional: Author name
    slug = models.SlugField(max_length=200, unique=True, blank=True)  # Optional: For URL-friendly titles

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:  # Auto-generate slug if not provided
            import uuid
            self.slug = f"{self.title}-{uuid.uuid4().hex[:8]}"
        super().save(*args, **kwargs)

# Create your models here.
