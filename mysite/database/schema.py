from pydantic import BaseModel,EmailStr
from typing import Optional
from .models import StatusChoices, CampaignStatus
from datetime import date,datetime

class UserProfileInputSchema(BaseModel):
    first_name:str
    email:EmailStr
    phone_number:Optional[str]
    password:str
    created_date:datetime


class UserProfileOutSchema(BaseModel):
    id:int
    first_name:str
    email:EmailStr
    phone_number:Optional[str]
    password:str
    status:StatusChoices
    created_date:datetime


class UserProfileLoginSchema(BaseModel):
    user_name:str
    password:str


class CampaignInputSchema(BaseModel):
    title:str
    description:str
    photo:Optional[str]
    target_amount:float
    collected_amount:float
    status:CampaignStatus
    rejection_reason:Optional[str]
    owner_id:int
    created_date:datetime

class CampaignOutSchema(BaseModel):
    id:int
    title:str
    description:str
    photo:Optional[str]
    target_amount:float
    collected_amount:float
    status:CampaignStatus
    rejection_reason:Optional[str]
    owner_id:int
    created_date:datetime


class RichManInputSchema(BaseModel):
    amount:float
    message:Optional[str]
    donor_id:int
    campaign_id:int
    created_date:datetime


class RichManOutSchema(BaseModel):
    id:int
    amount:float
    message:Optional[str]
    donor_id:int
    campaign_id:int
    created_date:datetime

