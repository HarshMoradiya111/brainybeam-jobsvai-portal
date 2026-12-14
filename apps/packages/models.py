from django.db import models


class Package(models.Model):
    """Subscription package an employer company can buy."""

    name = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    duration_days = models.PositiveIntegerField(default=30)
    job_post_limit = models.PositiveIntegerField(default=1)
    features = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_packages"
        ordering = ["price"]

    def __str__(self):
        return self.name
