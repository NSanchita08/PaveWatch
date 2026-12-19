import os

# Make tests independent of a local .env file.
# load_dotenv() in settings uses override=False, so these values win.
os.environ["DEBUG"] = "True"
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("ALLOWED_HOSTS", "127.0.0.1,localhost,testserver")
# Prevent accidental external service usage during tests.
os.environ.setdefault("AI_ENABLED", "False")
os.environ.setdefault("CLOUDINARY_URL", "")
