from fastapi import FastAPI
from mysite.api import users,campaign,richman,auth
import uvicorn
from mysite.admin.setup import setup_admin
mysite = FastAPI(title='Sadaqa Project')
mysite.include_router(users.user_router)
mysite.include_router(campaign.campaign_router)
mysite.include_router(richman.rich_man_router)
mysite.include_router(auth.auth_router)
setup_admin(mysite)


if __name__ == '__main__':
    uvicorn.run(mysite, host='127.0.0.1', port=8001)

