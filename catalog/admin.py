from django.contrib import admin

from .models import ApplicationRequirement, Company, Job, JobDetail, Skill


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "job_type", "location", "weekly_hours", "deadline")
    list_filter = ("job_type", "is_remote", "fits_study_schedule")
    search_fields = ("title", "company__name", "location")
    filter_horizontal = ("skills",)


admin.site.register(Company)
admin.site.register(Skill)
admin.site.register(JobDetail)
admin.site.register(ApplicationRequirement)
