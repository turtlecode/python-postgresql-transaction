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

def transfer(from_id: int, to_id: int, amount: float):
    conn = get_conn()
    conn.autocommit = False  # we handle the transaction manually

    try:
        cur = conn.cursor()

        cur.execute(
            "UPDATE accounts SET balance = balance - %s WHERE id = %s",
            (amount, from_id)
        )

        cur.execute(
            "UPDATE accounts SET balance = balance + %s WHERE id = %s",
            (amount, to_id)
        )

        conn.commit()
        print("Transfer successful.")

    except Exception as e:
        conn.rollback()
        print(f"Transaction failed, rolled back. Reason: {e}")

    finally:
        cur.close()
        conn.close()


# Successful transfer — Alice sends $200 to Bob
transfer(1, 2, 200)
