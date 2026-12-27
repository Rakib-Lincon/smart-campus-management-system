import csv

from django.contrib import admin
from django.http import HttpResponse
from .models import Student


admin.site.site_header = "Smart Campus Command Center"
admin.site.site_title = "Smart Campus Admin"
admin.site.index_title = "Campus Management Dashboard"


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = ("id", "name", "email", "age")
    search_fields = ("name", "email")
    list_filter = ("age",)
    ordering = ("id",)
    list_display_links = ("name",)
    list_per_page = 1

    @admin.action(description="Export selected students to CSV")
    def export_students_csv(self, request, queryset):

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="students.csv"'

        writer = csv.writer(response)

        writer.writerow(["ID", "Name", "Email", "Age"])

        for student in queryset:
            writer.writerow([
                student.id,
                student.name,
                student.email,
                student.age
            ])

        return response

    actions = ["export_students_csv"]