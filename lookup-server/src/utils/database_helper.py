def init_job_db(con):
    print("INIT 1: Testing connection")
    con.run("SELECT 1")

    print("INIT 2: Creating table")
    con.run("""
        CREATE TABLE IF NOT EXISTS crawl_jobs (
            id SERIAL PRIMARY KEY,
            status TEXT NOT NULL DEFAULT 'pending'
        )
    """)

    print("INIT 3: Table created")


def create_new_job(con):
    print("Inserting new job into crawl_jobs table")

    try:
        result = con.run(
            """
            INSERT INTO crawl_jobs(status)
            VALUES (:status)
            """,
            status="pending",
        )

        print("New job inserted:", result)

    except Exception as e:
        print("JOB INSERT ERROR:", repr(e))
        raise