import os

import pg8000.native
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from search import query_db
from utils.database_helper import create_new_job

app = FastAPI()
load_dotenv()

origins = [
    "http://localhost:5173","https://look-up-iota.vercel.app/",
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
    db = {
        "host": os.getenv("PROD_DB_HOST"),
        "port": int(os.getenv("PROD_DB_PORT")),
        "database": os.getenv("PROD_DB_NAME"),
        "user": os.getenv("PROD_DB_USER"),
        "password": os.getenv("PROD_DB_PASSWORD"),
    }

    print("STEP 1: Connecting")

    print("DB_HOST configured:", bool(db["host"]))
    print("DB_PORT configured:", bool(db["port"]))
    print("DB_NAME configured:", bool(db["database"]))
    print("DB_USER configured:", bool(db["user"]))
    print("DB_PASSWORD configured:", bool(db["password"]))

    con = pg8000.native.Connection(
        user=db["user"],
        password=db["password"],
        database=db["database"],
        host=db["host"],
        port=db["port"],
        timeout=15,
    )

    print("STEP 2: Connected")

    try:
        # print("STEP 3a: Initializing DB")
        # init_job_db(con)

        print("STEP 3b: Creating new job")
        create_new_job(con)

        print("STEP 4: Querying DB")
        results = query_db(q, con)
        return {"results": results}
    finally:
        con.close()
