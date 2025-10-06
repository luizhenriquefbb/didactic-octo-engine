# Create a database instance, and connect to it.
from databases import Database
import asyncio

database = Database("sqlite+aiosqlite:///example.db")


async def main():
    await database.connect()

    # Create a table.
    query = """CREATE TABLE Projects
    (id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    description VARCHAR(50) NOT NULL,
    created_at DATE NOT NULL)
    """
    await database.execute(query=query)

    query = """CREATE TABLE Tasks
    (id INT PRIMARY KEY,
    project_id INT NOT NULL,
    title VARCHAR(50) NOT NULL,
    priority INT NOT NULL,
    completed BOOL NOT NULL,
    due_date DATE)
    """
    await database.execute(query=query)


    # Insert some data.
    # query = "INSERT INTO HighScores(name, score) VALUES (:name, :score)"
    # values = [
    #     {"name": "Daisy", "score": 92},
    #     {"name": "Neil", "score": 87},
    #     {"name": "Carol", "score": 43},
    # ]
    # await database.execute_many(query=query, values=values)

    # Run a database query.
    # query = "SELECT * FROM HighScores"
    # rows = await database.fetch_all(query=query)
    # print("High Scores:", rows)


if __name__ == "__main__":
    asyncio.run(main())
