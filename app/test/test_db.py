from sqlmodel import text

from app.db.database import engine


def test_connection():
    """
    Test db connection
    """
    print("\nConnecting to db...")
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1")).fetchone()

        assert result is not None
        assert result[0] == 1

        print(f"Successfully connection: {result}")