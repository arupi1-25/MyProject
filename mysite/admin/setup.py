from .views import UserProfileAdmin, CampaignAdmin, RichManAdmin
from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CampaignAdmin)
    admin.add_view(RichManAdmin)