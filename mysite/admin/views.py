from mysite.database.models import UserProfile, Campaign, RichMan
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name, UserProfile.email, UserProfile.role]

class CampaignAdmin(ModelView, model=Campaign):
    column_list = [Campaign.id, Campaign.title, Campaign.status, Campaign.collected_amount, Campaign.target_amount]

class RichManAdmin(ModelView, model=RichMan):
    column_list = [RichMan.id, RichMan.amount, RichMan.donor_id, RichMan.campaign_id]