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
    hyperdrive = request.app.state.hyperdrive
    print("Start db connection")
    # start db connection
    con = pg8000.native.Connection(
        user=hyperdrive.user,
        password=hyperdrive.password,
        database=hyperdrive.database,
        host=hyperdrive.host,
        port=int(hyperdrive.port),
    )
    print("DB connection started")
    print("Initializing DB for jobs")
    init_job_db(con)
    print("DB initialized for jobs")
    # TODO make creating a new job only when the results are insufficient
    print("Creating new job")
    create_new_job(con)
    print("New job created")
    print("Querying db")
    results = query_db(q, con)
    print("Query results obtained")
    con.close()
    return {"results": results}


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        app.state.hyperdrive = self.env.HYPERDRIVE
        return await asgi.fetch(app, request, self.env)
