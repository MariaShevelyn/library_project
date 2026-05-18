from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

class Author(models.Model):

    name = models.CharField(_("Name"), max_length=100)
    birth_year = models.IntegerField(_("Birth year"))

    def __str__(self):
        return self.name


class Book(models.Model):

    title = models.CharField(_("Title"), max_length=200)
    year = models.IntegerField(_("Year"))
    author = models.ForeignKey(
        Author,
        verbose_name=_("Author"),
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title


class UserSession(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    login_time = models.DateTimeField(_("Login time"))

    logout_time = models.DateTimeField(
        _("Logout time"),
        null=True,
        blank=True
    )

    duration = models.DurationField(
        _("Duration"),
        null=True,
        blank=True
    )

    def __str__(self):
        return self.user.username