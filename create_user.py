import os
import django

# Atur settings Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site.settings')  # ganti 'site.settings' sesuai nama project-mu
django.setup()

from django.contrib.auth.models import User
from judge.models import Profile

username = "coba"
password = "coba"

# Cek apakah user sudah ada
if not User.objects.filter(username=username).exists():
    user = User.objects.create_user(username=username, password=password)
    user.is_active = True
    user.save()

    # Tambahkan Profile
    profile = Profile(user=user)
    profile.save()

    print(f"✅ User '{username}' dan profile-nya berhasil dibuat.")
else:
    print(f"⚠️ User '{username}' sudah ada.")

    # Tambahkan profil jika belum ada
    user = User.objects.get(username=username)
    if not hasattr(user, 'profile'):
        Profile.objects.create(user=user)
        print(f"✅ Profile untuk user '{username}' telah dibuat.")
