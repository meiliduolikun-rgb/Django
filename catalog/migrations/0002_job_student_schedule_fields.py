# Generated manually after renaming student schedule fields.

import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0001_initial"),
    ]

    operations = [
        migrations.RenameField(
            model_name="job",
            old_name="is_student_friendly",
            new_name="fits_study_schedule",
        ),
        migrations.AddField(
            model_name="job",
            name="weekly_hours",
            field=models.PositiveSmallIntegerField(
                default=20,
                validators=[
                    django.core.validators.MinValueValidator(1),
                    django.core.validators.MaxValueValidator(40),
                ],
            ),
        ),
        migrations.RenameField(
            model_name="jobdetail",
            old_name="work_format",
            new_name="schedule_type",
        ),
        migrations.RenameField(
            model_name="jobdetail",
            old_name="language_level",
            new_name="russian_level",
        ),
        migrations.RenameField(
            model_name="jobdetail",
            old_name="note_for_students",
            new_name="study_schedule_note",
        ),
    ]
