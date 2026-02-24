from django.contrib import admin
from .models import Category, CarbonEntry, Profile, BillUpload


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'unit', 'co2_per_unit', 'icon_code')
    search_fields = ('name',)


@admin.register(CarbonEntry)
class CarbonEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'value', 'co2_total', 'created_at')
    list_filter = ('category', 'created_at', 'user')
    readonly_fields = ('co2_total',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'monthly_budget')
    list_filter = ('department',)


@admin.register(BillUpload)
class BillUploadAdmin(admin.ModelAdmin):
    list_display = ('manager', 'bill_type', 'extracted_value', 'uploaded_at', 'is_processed')
    list_filter = ('bill_type', 'is_processed', 'uploaded_at')
    readonly_fields = ('uploaded_at',)