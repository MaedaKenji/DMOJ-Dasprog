import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dmoj.settings')
sys.path.append('/home/dmoj/site')
django.setup()

# Sekarang baru import models
from judge.models import Problem, Judge

# Ambil problem coba
problem = Problem.objects.get(code='coba4')

# Ambil judge yang tersedia
judge = Judge.objects.get(name='judge')

# Assign judge ke problem
problem.judges.add(judge)
problem.save()

print(f"Problem {problem.code} assigned to judges: {list(problem.judges.all())}")