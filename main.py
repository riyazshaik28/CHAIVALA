from fastapi import  FastAPI
app = FastAPI(
    title="CHAIVALA",
    description=(
        "CHAIVALA is a backend web application developed using FastAPI"
        "a modern and high-performance Python framework for building RESTful APIs"
         " The project is designed to manage and streamline operations related to a tea shop or café business by providing fast, scalable, and secure API services."
    ),
    docs_url="/docs",
    redocs_url="/redocs",
    openapi_url="/openapi")

@app.get("/")
def chaimenu():
    return {
        "menu":[
            {"chai":"20","samosa":"25"}
        ]
    }