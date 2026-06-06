from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class Company(models.Model):

    name = models.CharField(max_length=120, unique=True)
    country = models.CharField(max_length=60)
    city = models.CharField(max_length=80)
    industry = models.CharField(max_length=100)
    website = models.URLField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Skill(models.Model):

    name = models.CharField(max_length=60, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Job(models.Model):

    class JobType(models.TextChoices):
        INTERNSHIP = "internship", "Internship"
        PART_TIME = "part_time", "Part-time"
        FULL_TIME = "full_time", "Full-time"
        RESEARCH = "research", "Research"
        REMOTE = "remote", "Remote"

    title = models.CharField(max_length=160)
    company = models.ForeignKey(
        Company,
        on_delete=models.PROTECT,
        related_name="jobs",
    )
    skills = models.ManyToManyField(Skill, related_name="jobs")
    description = models.TextField()
    location = models.CharField(max_length=100)
    salary_min = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(1000000)]
    )
    salary_max = models.PositiveIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(1000000)]
    )
    experience_years = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(15)]
    )
    deadline = models.DateField()
    job_type = models.CharField(
        max_length=12,
        choices=JobType.choices,
        default=JobType.INTERNSHIP,
    )
    is_remote = models.BooleanField(default=False)
    fits_study_schedule = models.BooleanField(default=True)
    weekly_hours = models.PositiveSmallIntegerField(
        default=20,
        validators=[MinValueValidator(1), MaxValueValidator(40)],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["deadline", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("catalog:job_detail", kwargs={"pk": self.pk})


class JobDetail(models.Model):

    job = models.OneToOneField(
        Job,
        on_delete=models.CASCADE,
        related_name="detail",
    )
    schedule_type = models.CharField(max_length=80)
    russian_level = models.CharField(max_length=80)
    contact_email = models.EmailField()
    study_schedule_note = models.TextField()

    def __str__(self):
        return f"Detail: {self.job}"


class ApplicationRequirement(models.Model):

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="requirements",
    )
    title = models.CharField(max_length=120)
    description = models.TextField()
    is_required = models.BooleanField(default=True)

    class Meta:
        ordering = ["job", "title"]

    def __str__(self):
        return f"{self.job}: {self.title}"
