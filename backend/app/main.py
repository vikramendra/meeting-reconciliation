from fastapi import FastAPI

from app.routes.meetings import router

application = FastAPI()

application.include_router(router)


@application.get("/")
def home():

    return {
        "message": "Meeting Reconciliation Service"
    }