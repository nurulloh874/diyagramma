from django.contrib import admin, messages
from .models import Customer, Product, Order, Transaction, Report
from django.http import HttpResponse
import csv
from .models import Client
from django.utils.html import format_html
from django.contrib.auth.models import User



@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("user_link", "company_name", "phone", "license_key", "license_active", "license_expires", "last_ip", "last_login_at")
    search_fields = ("user__username", "user__email", "phone", "license_key", "company_name")
    list_filter = ("license_active",)
    readonly_fields = ("license_key", "license_created", "last_ip", "last_login_at")

    fieldsets = (
        (None, {
            "fields": ("user", "company_name", "phone", "notes")
        }),
        ("License", {
            "fields": ("license_key", "license_active", "license_created", "license_expires"),
        }),
        ("Tracking", {
            "fields": ("last_ip", "last_login_at"),
        }),
    )

    actions = ["deactivate_licenses", "export_as_csv"]

    def user_link(self, obj):
        url = f"/admin/auth/user/{obj.user.id}/change/"
        return format_html('<a href="{}">{}</a>', url, obj.user.username)
    user_link.short_description = "Username"

    def deactivate_licenses(self, request, queryset):
        updated = queryset.update(license_active=False)
        self.message_user(request, f"{updated} ta litsenziya o‘chirildi.", level=messages.SUCCESS)
    deactivate_licenses.short_description = "Tanlangan litsenziyalarni o‘chirish"

    def export_as_csv(self, request, queryset):
        meta = self.model._meta
        field_names = ["user__username", "user__email", "company_name", "phone", "license_key", "license_active", "license_expires", "last_ip"]
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename=clients.csv'
        writer = csv.writer(response)
        writer.writerow(["username", "email", "company", "phone", "license_key", "active", "expires", "last_ip"])
        for obj in queryset:
            writer.writerow([obj.user.username, obj.user.email, obj.company_name, obj.phone, obj.license_key, obj.license_active, obj.license_expires, obj.last_ip])
        return response
    export_as_csv.short_description = "Tanlangan mijozlarni CSV ga eksport qilish"


# Register your models here.
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Order)



@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "amount", "type", "date")
    list_filter = ("type", "date")
    search_fields = ("title",)


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("id", "month", "year", "total_income", "total_expense")
    list_filter = ("year",)