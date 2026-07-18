from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from starlette import status

# routers
from routers import router

app = FastAPI(
    title="PII Service",
    version="1.0.0",
)

app.include_router(router, prefix='/v1')


@app.get("/")
async def home():
    return HTMLResponse(
        """<html>
    <head>
        <meta http-equiv="refresh" content="0; url='/docs'" />
    </head>
    <body>
        <p>If you are not redirected, <a href="/docs">click here</a> to go the documentation</p>
    </body>
</html>""",
        status_code=status.HTTP_301_MOVED_PERMANENTLY,
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
