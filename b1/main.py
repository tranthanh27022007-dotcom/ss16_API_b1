from fastapi import FastAPI

from routers.students import router

app = FastAPI(
    title="Student Management API"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Student Management API"
    }