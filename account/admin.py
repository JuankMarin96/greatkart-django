from django.contrib import admin

from account.models import Account

class AccountAdmin(admin.ModelAdmin):
    list_display = ('email','username','first_name','is_active')
    list_display_links = ('email','username')

    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()


# Register your models here.
admin.site.register(Account, AccountAdmin)
