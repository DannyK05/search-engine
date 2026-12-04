def init_job_db(con):
    print("Testing connection with SELECT 1")

    result = con.run("SELECT 1")

    print("SELECT 1 completed:", result)

    print("Creating crawl_jobs table")

    con.run("""
        CREATE TABLE IF NOT EXISTS crawl_jobs (
            id SERIAL PRIMARY KEY,
            status TEXT NOT NULL DEFAULT 'pending'
        )
    """)

    print("Table creation completed")


def create_new_job(con):
    print("Inserting new job into crawl_jobs table")
    con.run(
        """
            INSERT INTO crawl_jobs(status)
            VALUES (:status)
        """,
        status="pending",
    )
    print("New job inserted into crawl_jobs table")
