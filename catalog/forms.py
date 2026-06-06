from django import forms
from .models import Job, JobDetail


class JobForm(forms.ModelForm):

    schedule_type = forms.CharField(max_length=80, label="Schedule type")
    russian_level = forms.CharField(max_length=80, label="Russian level")
    contact_email = forms.EmailField(label="Contact email")
    study_schedule_note = forms.CharField(
        label="Study schedule note",
        widget=forms.Textarea(attrs={"rows": 3}),
    )

    class Meta:
        model = Job
        fields = [
            "title",
            "company",
            "skills",
            "description",
            "location",
            "salary_min",
            "salary_max",
            "experience_years",
            "weekly_hours",
            "deadline",
            "job_type",
            "is_remote",
            "fits_study_schedule",
        ]
        widgets = {
            "skills": forms.CheckboxSelectMultiple,
            "description": forms.Textarea(attrs={"rows": 5}),
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if len(title) < 3:
            raise forms.ValidationError("Job title must contain at least 3 characters.")
        return title

    def clean_description(self):
        description = self.cleaned_data["description"].strip()
        if len(description) < 30:
            raise forms.ValidationError("Description must contain at least 30 characters.")
        return description

    def clean(self):
        cleaned_data = super().clean()
        salary_min = cleaned_data.get("salary_min")
        salary_max = cleaned_data.get("salary_max")

        if salary_min is not None and salary_max is not None and salary_min > salary_max:
            raise forms.ValidationError("Minimum salary cannot be greater than maximum salary.")

        return cleaned_data

    def save(self, commit=True):
        job = super().save(commit=commit)

        if commit:
            JobDetail.objects.update_or_create(
                job=job,
                defaults={
                    "schedule_type": self.cleaned_data["schedule_type"],
                    "russian_level": self.cleaned_data["russian_level"],
                    "contact_email": self.cleaned_data["contact_email"],
                    "study_schedule_note": self.cleaned_data["study_schedule_note"],
                },
            )

        return job
