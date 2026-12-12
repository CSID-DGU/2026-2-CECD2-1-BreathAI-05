"""Check the same DB connection used by the FAQ service."""
import sys
from contextlib import closing
from pathlib import Path


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from services.faq_kb import _default_connection_factory

    with closing(_default_connection_factory()) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1")
            print("DB connection success:", cursor.fetchone())


if __name__ == "__main__":
    main()
