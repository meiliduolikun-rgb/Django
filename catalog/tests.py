from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import ApplicationRequirement, Company, Job, JobDetail, Skill


class CatalogViewsTests(TestCase):
    def setUp(self):
        self.company = Company.objects.create(
            name="TestTech",
            country="Demo",
            city="Moscow",
            industry="Software",
        )
        self.skill = Skill.objects.create(
            name="Python",
            description="Demo skill for backend jobs.",
        )
        self.job = Job.objects.create(
            title="Python Developer Intern",
            company=self.company,
            description="Student-friendly internship for learning backend development with Python and SQL.",
            location="Moscow",
            salary_min=50000,
            salary_max=80000,
            experience_years=0,
            weekly_hours=20,
            deadline=date(2026, 9, 20),
            job_type=Job.JobType.INTERNSHIP,
            is_remote=False,
            fits_study_schedule=True,
        )
        self.job.skills.add(self.skill)
        JobDetail.objects.create(
            job=self.job,
            schedule_type="Hybrid",
            russian_level="English B2",
            contact_email="hr@testtech.test",
            study_schedule_note="Good first job for students with Python basics.",
        )
        ApplicationRequirement.objects.create(
            job=self.job,
            title="CV",
            description="Prepare a short CV in English.",
        )

    def test_required_pages_render_successfully(self):
        urls = [
            reverse("catalog:home"),
            reverse("catalog:job_list"),
            reverse("catalog:job_detail", args=[self.job.pk]),
            reverse("catalog:job_create"),
        ]

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

    def test_job_create_form_saves_new_record(self):
        response = self.client.post(
            reverse("catalog:job_create"),
            data={
                "title": "Data Analyst Intern",
                "company": self.company.pk,
                "skills": [self.skill.pk],
                "description": "Analyze product metrics and prepare clear reports for the business team.",
                "location": "Remote",
                "salary_min": 60000,
                "salary_max": 90000,
                "experience_years": 0,
                "weekly_hours": 18,
                "deadline": "2026-10-01",
                "job_type": Job.JobType.INTERNSHIP,
                "is_remote": "on",
                "fits_study_schedule": "on",
                "schedule_type": "Remote",
                "russian_level": "English B2",
                "contact_email": "data@testtech.test",
                "study_schedule_note": "Good role for students who like data and communication.",
            },
        )

        self.assertEqual(response.status_code, 302)
        job = Job.objects.get(title="Data Analyst Intern")
        self.assertEqual(job.weekly_hours, 18)
        self.assertEqual(job.detail.schedule_type, "Remote")

    def test_invalid_job_form_returns_errors(self):
        response = self.client.post(
            reverse("catalog:job_create"),
            data={
                "title": "QA",
                "company": self.company.pk,
                "skills": [self.skill.pk],
                "description": "Too short",
                "location": "Moscow",
                "salary_min": 90000,
                "salary_max": 60000,
                "experience_years": 0,
                "weekly_hours": 15,
                "deadline": "2026-10-01",
                "job_type": Job.JobType.INTERNSHIP,
                "schedule_type": "Office",
                "russian_level": "Russian B1",
                "contact_email": "qa@testtech.test",
                "study_schedule_note": "Entry-level testing role.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Job title must contain at least 3 characters.")
        self.assertContains(response, "Description must contain at least 30 characters.")
        self.assertContains(response, "Minimum salary cannot be greater than maximum salary.")
