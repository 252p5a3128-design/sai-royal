from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120, default="Vanam Guru Venkata Sai")
    role = models.CharField(max_length=120, default="Python Django Developer")
    education = models.CharField(max_length=120, default="B.Tech")
    short_bio = models.TextField(
        blank=True,
        default="I build practical, responsive web applications using Python and Django."
    )
    profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    email = models.EmailField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    class Meta:
        verbose_name = "Portfolio profile"
        verbose_name_plural = "Portfolio profile"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    technologies = models.CharField(
        max_length=250, help_text="Separate technologies with commas."
    )
    project_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.subject}"
