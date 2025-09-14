from db.relational import save_profile, search_profiles
from db.relational import *

def profile_create(data):
    #این تابع، تابعی است برای ذخیره‌سازی پروفایل جدید در پایگاه داده
    return (save_profile(data) , "✅ پروفایل ساخته شد.")

def profile_search(query):
    return search_profiles(query)

def profile_export(profile_id):
    # خروجی گرفتن از پروفایل به Markdown یا JSON
    ...
def Trip_Search(self , distination , budget , date):
    self.distination = distination
    self.budget = budget
    self.date = date
    MyTrip =[]
    MyTrip.append(self.distination)
    MyTrip.append(self.budget)
    MyTrip.append(self.date)
    return MyTrip