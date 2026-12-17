import os

import pg8000.native
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from search import query_db
from utils.database_helper import create_new_job, init_job_db
from workers import WorkerEntrypoint, asgi

app = FastAPI()

origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "Hello from FastAPI on Cloudflare Workers!"}


@app.get("/query")
async def query(q: str, request: Request):

    print("STEP 1: Connecting")
    
    print("DB_HOST configured:", bool(os.getenv("DB_HOST")))
    print("DB_PORT configured:", bool(os.getenv("DB_PORT")))
    print("DB_NAME configured:", bool(os.getenv("DB_NAME")))
    print("DB_USER configured:", bool(os.getenv("DB_USER")))
    print("DB_PASSWORD configured:", bool(os.getenv("DB_PASSWORD")))

    con = pg8000.native.Connection(
        user=os.getenv("PROD_DB_USER"),
        password=os.getenv("PROD_DB_PASSWORD"),
        database=os.getenv("PROD_DB_NAME"),
        host=os.getenv("PROD_DB_HOST"),
        port=os.getenv("PROD_DB_PORT"),
    )

    print("STEP 2: Connected")

    try:
        print("STEP 1: Initializing DB")
        init_job_db(con)
       
        print("STEP 3: Creating new job")
        create_new_job(con)
        con.run(
            """
            INSERT INTO crawl_jobs(status)
            VALUES (:status)
            """,
            status="pending",
        )
        print("STEP 4: Querying DB")
        results = query_db(q, con)
        return {"results": results}
    finally:
        con.close()

    
   


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return await asgi.fetch(app, request, self.env)
