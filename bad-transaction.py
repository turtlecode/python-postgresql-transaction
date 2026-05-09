'''
CREATE TABLE accounts (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    balance NUMERIC(10, 2) NOT NULL CHECK (balance >= 0)
);

INSERT INTO accounts (name, balance) VALUES ('Alice', 1000.00);
INSERT INTO accounts (name, balance) VALUES ('Bob', 500.00);
'''

import psycopg2

def get_conn():
    return psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="turtlecode",
        host="localhost"
    )
def transfer_without_transaction(from_id: int, to_id: int, amount: float):
    conn = get_conn()
    conn.autocommit = True  # each query runs independently

    try:
        cur = conn.cursor()

        cur.execute(
            "UPDATE accounts SET balance = balance - %s WHERE id = %s",
            (amount, from_id)
        )

        # simulating a crash right here
        raise Exception("Server crashed!")

        cur.execute(
            "UPDATE accounts SET balance = balance + %s WHERE id = %s",
            (amount, to_id)
        )

        print("Transfer successful.")

    except Exception as e:
        print(f"Something went wrong: {e}")

    finally:
        cur.close()
        conn.close()


transfer_without_transaction(1, 2, 200)
