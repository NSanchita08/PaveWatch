import os

# Make tests independent of a local .env file.
os.environ["DEBUG"] = "True"
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("ALLOWED_HOSTS", "127.0.0.1,localhost,testserver")
os.environ.setdefault("AI_ENABLED", "False")
os.environ.setdefault("CLOUDINARY_URL", "")

from .settings import *  # noqa: F401,F403

# Keep tests local and deterministic.
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
