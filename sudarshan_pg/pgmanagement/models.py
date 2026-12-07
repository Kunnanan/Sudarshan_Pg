from django.db import models
from django.contrib.auth.models import User
import uuid


class Facility(models.Model):
    name = models.CharField(max_length=100)

    description = models.TextField(
        blank=True,
        null=True
    )

    icon = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Emoji or FontAwesome class"
    )

    is_active = models.BooleanField(
        default=True
    )

    display_order = models.IntegerField(
        default=0
    )

    class Meta:
        verbose_name_plural = "Facilities"
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class RoomPlan(models.Model):
    sharing = models.CharField(
        max_length=50,
        help_text="e.g. 2 Sharing, 3 Sharing"
    )

    rent = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    is_active = models.BooleanField(
        default=True
    )

    display_order = models.IntegerField(
        default=0
    )

    class Meta:
        ordering = ["display_order", "rent"]

    def __str__(self):
        return f"{self.sharing} - ₹{self.rent}"


class Tenant(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    room_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    rent_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    joining_date = models.DateField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-joining_date"]

    def __str__(self):
        return (
            f"{self.name} - "
            f"Room {self.room_number or 'Not Assigned'}"
        )


class Payment(models.Model):

    tenant = models.ForeignKey(
        Tenant,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="payments"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=50
    )

    transaction_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    payment_date = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    receipt_number = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
        null=True
    )

    # Email notification tracking
    confirmation_email_sent = models.BooleanField(
        default=False
    )

    # SMS notification tracking
    confirmation_sms_sent = models.BooleanField(
        default=False
    )

    paid_at = models.DateTimeField(
        blank=True,
        null=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-payment_date"]

    def save(self, *args, **kwargs):

        if not self.receipt_number:
            self.receipt_number = (
                f"REC-{uuid.uuid4().hex[:8].upper()}"
            )

        super().save(*args, **kwargs)

    def __str__(self):

        return (
            f"{self.receipt_number or 'PAY-' + str(self.id or '')} "
            f"| ₹{self.amount} "
            f"| {self.status}"
        )