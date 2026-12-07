from django.contrib import admin

from .models import Facility, RoomPlan, Tenant, Payment


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "description",
        "icon",
        "is_active",
        "display_order",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )

    list_editable = (
        "is_active",
        "display_order",
    )

    ordering = (
        "display_order",
        "name",
    )


@admin.register(RoomPlan)
class RoomPlanAdmin(admin.ModelAdmin):

    list_display = (
        "sharing",
        "rent",
        "description",
        "is_active",
        "display_order",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "sharing",
        "description",
    )

    list_editable = (
        "rent",
        "is_active",
        "display_order",
    )

    ordering = (
        "display_order",
    )


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "phone",
        "room_number",
        "rent_amount",
        "joining_date",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "room_number",
    )

    list_filter = (
        "joining_date",
    )

    ordering = (
        "-joining_date",
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "receipt_number",
        "tenant",
        "amount",
        "payment_method",
        "transaction_id",
        "status",
        "payment_date",
    )

    search_fields = (
        "receipt_number",
        "tenant__name",
        "tenant__email",
        "tenant__phone",
        "transaction_id",
    )

    list_filter = (
        "status",
        "payment_method",
        "payment_date",
    )

    ordering = (
        "-payment_date",
    )