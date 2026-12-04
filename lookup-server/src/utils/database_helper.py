def init_job_db(con):
    print("Creating crawl_jobs table if it doesn't exist")
    con.run(
        """
        CREATE TABLE IF NOT EXISTS crawl_jobs (
            id SERIAL PRIMARY KEY,
            status TEXT NOT NULL DEFAULT 'pending'
        )
        """
    )
    print("crawl_jobs table created or already exists")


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
