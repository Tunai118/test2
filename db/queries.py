from db.main_db import get_conn

def add_item(name, qty):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("INSERT INTO items (name, quantity, is_bought) VALUES (?, ?, 0)",(name, qty))

    conn.commit()
    conn.close()


def get_items(filter_type="all"):
    conn = get_conn()
    cur = conn.cursor()

    if filter_type == "bought":
        cur.execute("SELECT * FROM items WHERE is_bought = 1")
    elif filter_type == "not_bought":
        cur.execute("SELECT * FROM items WHERE is_bought = 0")
    else:
        cur.execute("SELECT * FROM items")

    rows = cur.fetchall()
    conn.close()
    return rows


def toggle_item(item_id, value):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE items SET is_bought = ? WHERE id = ?",(value, item_id))

    conn.commit()
    conn.close()


def delete_item(item_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()


def count_bought():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM items WHERE is_bought = 1")
    result = cur.fetchone()[0]
    conn.close()
    return result