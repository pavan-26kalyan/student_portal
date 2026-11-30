"""Create the first admin account using a trusted local command."""
from getpass import getpass
from sqlalchemy import select
from database import Base, engine, SessionLocal
from models import User
from security import hash_password

Base.metadata.create_all(bind=engine)
name = input("Admin full name: ").strip()
email = input("Admin email: ").strip().lower()
password = getpass("Admin password (minimum 8 characters): ")
if not name or not email or len(password) < 8:
    raise SystemExit("Name/email are required and password must be at least 8 characters.")
with SessionLocal() as db:
    if db.scalar(select(User).where(User.email == email)):
        raise SystemExit("That email already exists. Promote an existing trusted account manually.")
    db.add(User(name=name, email=email, password_hash=hash_password(password), role="admin"))
    db.commit()
print("Admin account created.")
