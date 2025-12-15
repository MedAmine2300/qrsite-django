from django.db import models


class ProfileLink(models.Model):
    slug = models.SlugField(unique=True)  # ex : "zaki", "iteip", "mon-profil"
    title = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.slug


class Link(models.Model):
    profile = models.ForeignKey(ProfileLink, on_delete=models.CASCADE, related_name='links')
    label = models.CharField(max_length=100)  # ex : "Site web", "WhatsApp"
    url = models.URLField()

    def __str__(self):
        return f"{self.profile.slug} - {self.label}"

