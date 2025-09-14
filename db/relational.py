from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Base, Profile, Session
from config import load_configuration

configuration = load_configuration()
#اینجا ظاهرا مشکلی داشتیم ... قبلا به فرم زیر بود
#engine = create_engine(f"sqlite:///{configuration['SQLITE_DB_PATH']}")

engine = create_engine(f"sqlite:///{configuration['SQLITE_DB_PATH']}")
SessionLocal = sessionmaker(bind=engine)

# ایجاد جداول در صورت عدم وجود
Base.metadata.create_all(bind=engine)

def save_profile(data):
    """
    ذخیره یک پروفایل جدید در پایگاه داده
    """
    db = SessionLocal()
    profile = Profile(
        name=data.get("name"),
        role=data.get("role"),
        skills=data.get("skills")
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    db.close()
    return f"✅ ✅ ✅ پروفایل {profile.name} با موفقیت ذخیره شد. "

def save_session(user_id , session_ID , messages , summary):
    db = SessionLocal()
    session = Session(
        session_ID=session_ID,
        user_id=user_id,
        messages=messages,
        summary=summary
    )
    db.add(session)
    db.commit()
    db.close()

def search_profiles(query):
    """
    جستجوی پروفایل‌ها بر اساس رشته جستجو
    """
    db = SessionLocal()
    results = db.query(Profile).filter(
        Profile.skills.like(f"%{query}%") |
        Profile.role.like(f"%{query}%") |
        Profile.name.like(f"%{query}%")
    ).all()
    db.close()

    if not results:
        return "❌ هیچ پروفایلی مطابق با جستجو یافت نشد."

    output = "🔍 پروفایل‌های یافت‌شده:\n"
    for p in results:
        output += f"- {p.name} | {p.role} | {p.skills}\n"
    return output

def get_profile_by_id(profile_id):
    db = SessionLocal()
    profile = db.query(Profile).filter(Profile.id == profile_id).first()
    db.close()
    if profile:
        return f"{profile.name} | {profile.role} | {profile.skills}"
    return None