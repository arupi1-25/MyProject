from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Campaign
from mysite.database.schema import CampaignOutSchema, CampaignInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

campaign_router = APIRouter(prefix='/campaigns', tags=['Campaigns'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@campaign_router.post('/', response_model=CampaignOutSchema)
async def campaign_create(campaign: CampaignInputSchema, db: Session = Depends(get_db)):
    campaign_db = Campaign(**campaign.dict())
    db.add(campaign_db)
    db.commit()
    db.refresh(campaign_db)
    return campaign_db


@campaign_router.get('/', response_model=List[CampaignOutSchema])
async def campaign_list(db: Session = Depends(get_db)):
    return db.query(Campaign).filter(Campaign.status == 'approved').all()


@campaign_router.get('/{campaign_id}', response_model=CampaignOutSchema)
async def campaign_detail(campaign_id: int, db: Session = Depends(get_db)):
    campaign_db = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign_db:
        raise HTTPException(detail='Campaign not found', status_code=404)
    return campaign_db


@campaign_router.put('/{campaign_id}')
async def update_campaign(campaign_id: int, campaign: CampaignInputSchema, db: Session = Depends(get_db)):
    campaign_db = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign_db:
        raise HTTPException(detail='Campaign not found', status_code=404)

    for key, value in campaign.dict().items():
        setattr(campaign_db, key, value)
    db.commit()
    db.refresh(campaign_db)
    return {'message': 'Campaign updated'}


@campaign_router.delete('/{campaign_id}')
async def delete_campaign(campaign_id: int, db: Session = Depends(get_db)):
    campaign_db = db.query(Campaign).filter(Campaign.id == campaign_id).first()
    if not campaign_db:
        raise HTTPException(detail='Campaign not found', status_code=404)

    db.delete(campaign_db)
    db.commit()
    return {'message': 'Campaign deleted'}