from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import RichMan
from mysite.database.schema import RichManOutSchema, RichManInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

rich_man_router = APIRouter(prefix='/richman', tags=['RichMan'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@rich_man_router.post('/', response_model=RichManOutSchema)
async def richman_create(rich_man: RichManInputSchema, db: Session = Depends(get_db)):
    rich_man_db = RichMan(**rich_man.dict())
    db.add(rich_man_db)
    db.commit()
    db.refresh(rich_man_db)
    return rich_man_db


@rich_man_router.get('/', response_model=List[RichManOutSchema])
async def rich_man_list(db: Session = Depends(get_db)):
    return db.query(RichMan).all()


@rich_man_router.get('/{rich_man_id}', response_model=RichManOutSchema)
async def rich_man_detail(rich_man_id: int, db: Session = Depends(get_db)):
    rich_man_db = db.query(RichMan).filter(RichMan.id == rich_man_id).first()
    if not rich_man_db:
        raise HTTPException(detail='Not found', status_code=404)
    return rich_man_db


@rich_man_router.put('/{rich_man_id}')
async def update_rich_man(rich_man_id: int, rich_man: RichManInputSchema, db: Session = Depends(get_db)):
    rich_man_db = db.query(RichMan).filter(RichMan.id == rich_man_id).first()
    if not rich_man_db:
        raise HTTPException(detail='Not found', status_code=404)

    for key, value in rich_man.dict().items():
        setattr(rich_man_db, key, value)
    db.commit()
    db.refresh(rich_man_db)
    return {'message': 'RichMan updated'}


@rich_man_router.delete('/{rich_man_id}')
async def delete_rich_man(rich_man_id: int, db: Session = Depends(get_db)):
    rich_man_db = db.query(RichMan).filter(RichMan.id == rich_man_id).first()
    if not rich_man_db:
        raise HTTPException(detail='Not found', status_code=404)

    db.delete(rich_man_db)
    db.commit()
    return {'message': 'RichMan deleted'}