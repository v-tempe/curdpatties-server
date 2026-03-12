from fastapi import FastAPI


app = FastAPI(title="My FastAPI Project")


@app.get("/")
async def root():
    return {"message": "Hello World"}
