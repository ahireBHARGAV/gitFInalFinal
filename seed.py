import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "green_step.settings")
django.setup()

from core.models import Category
cats = [
    ('CAR', 'km', 0.2),
    ('METRO', 'km', 0.05),
    ('EV', 'km', 0.08),
    ('AUTO', 'km', 0.15),
    ('Office Energy', 'hours', 0.5),
    ('Cloud Infrastructure', 'vCPU hours', 0.1)
]

for name, unit, factor in cats:
    Category.objects.get_or_create(name=name, defaults={'unit': unit, 'co2_per_unit': factor})

print('Categories added successfully!')
