from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from .forms import JobForm
from .models import Company, Job, Skill


def home(request):
    jobs = Job.objects.select_related("company").prefetch_related("skills")

    context = {
        "job_count": Job.objects.count(),
        "company_count": Company.objects.count(),
        "skill_count": Skill.objects.count(),
        "student_jobs": jobs.filter(fits_study_schedule=True)[:4],
    }
    return render(request, "catalog/home.html", context)


def job_list(request):
    jobs = (
        Job.objects.select_related("company")
        .prefetch_related("skills")
        .annotate(skill_count=Count("skills"))
    )

    context = {
        "jobs": jobs,
    }
    return render(request, "catalog/job_list.html", context)


def job_detail(request, pk):
    job = get_object_or_404(
        Job.objects.select_related("company", "detail").prefetch_related(
            "skills",
            "requirements",
        ),
        pk=pk,
    )
    return render(request, "catalog/job_detail.html", {"job": job})


def job_create(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save()
            messages.success(request, f'"{job.title}" has been added.')
            return redirect(job)
    else:
        form = JobForm()

    return render(request, "catalog/job_form.html", {"form": form})
