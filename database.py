try:
    import psycopg2
    import psycopg2.extras
    from psycopg2.extras import Json
    import os
    from dotenv import load_dotenv
    load_dotenv()
    DATABASE_URL = os.getenv('DATABASE_URL')


    db =[]
    clans = []

    pending_create_bot = {}


    admin_mode = {}

    admin_working = {}

    user_working = {}

    admins = [7282802549, 8098043267]



    db = []
    clans = []

    # اتصال به دیتابیس
    def get_conn():
        return psycopg2.connect(DATABASE_URL)

    # -------------------------------------------
    # ساخت جدول‌ها
    # -------------------------------------------
    def create_tables():
        conn = get_conn()
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id BIGINT PRIMARY KEY,
            user_iron BIGINT,
            user_bots BIGINT,
            user_battery INT,
            user_diamonds BIGINT,
            user_cup INT,
            user_last_daily TEXT,
            last_mine_message_id BIGINT,
            user_clan TEXT
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS clans (
            clan_id INT PRIMARY KEY,
            name TEXT,
            leader_id BIGINT
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS clan_treasury (
            clan_id INT REFERENCES clans(clan_id) ON DELETE CASCADE,
            iron BIGINT,
            battery BIGINT,
            robot BIGINT,
            requests JSONB DEFAULT '{}'::jsonb,
            PRIMARY KEY (clan_id)
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS clan_members (
            clan_id INT REFERENCES clans(clan_id) ON DELETE CASCADE,
            user_id BIGINT,
            PRIMARY KEY (clan_id, user_id)
        );
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS clan_join_requests (
            clan_id INT REFERENCES clans(clan_id) ON DELETE CASCADE,
            user_id BIGINT,
            PRIMARY KEY (clan_id, user_id)
        );
        """)

        conn.commit()
        conn.close()


    # -------------------------------------------------
    #  خواندن دیتابیس و ریختن در db لیست
    # -------------------------------------------------
    def load_db():
    
        conn = get_conn()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        cur.execute("SELECT * FROM users")
        rows = [dict(r) for r in cur.fetchall()]

        db.clear()
        db.extend(rows)

        conn.close()
        print("DATABASE loaded!!\n",db)


    # -------------------------------------------------
    #  خواندن کلن ها و ریختن در clans
    # -------------------------------------------------
    def load_clans():
        conn = get_conn()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        # کلن‌ها
        cur.execute("SELECT * FROM clans")
        clan_rows = cur.fetchall()


        clans_new = []
        for clan in clan_rows:
            clan_id = clan["clan_id"]

            # اعضا
            cur.execute("SELECT user_id FROM clan_members WHERE clan_id=%s", (clan_id,))
            members = [r["user_id"] for r in cur.fetchall()]

            # درخواست‌ها
            cur.execute("SELECT user_id FROM clan_join_requests WHERE clan_id=%s", (clan_id,))
            join_requests = [r["user_id"] for r in cur.fetchall()]

            # خزانه
            cur.execute("SELECT * FROM clan_treasury WHERE clan_id=%s", (clan_id,))
            t = cur.fetchone()
            treasury = {
                "iron": t["iron"],
                "battery": t["battery"],
                "robot": t["robot"],
                "requests": t["requests"]
            }

            clans_new.append({
                "clan_id": clan_id,
                "name": clan["name"],
                "leader_id": clan["leader_id"],
                "members": members,
                "treasury": treasury,
                "join_requests": join_requests
            })
        clans.clear()
        clans.extend(clans_new)
        conn.close()
        print("CLANS loaded\n",clans)


    # -------------------------------------------------
    # ذخیره کل db در دیتابیس
    # -------------------------------------------------
    def save_db():
        conn = get_conn()
        cur = conn.cursor()

        # پاک کردن کامل جدول
        cur.execute("DELETE FROM users")

        # ذخیره‌سازی دوباره db در دیتابیس
        for u in db:
            cur.execute("""
                INSERT INTO users (
                    user_id, user_iron, user_bots, user_battery,
                    user_diamonds, user_cup, user_last_daily,
                    last_mine_message_id, user_clan
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                u["user_id"], u["user_iron"], u["user_bots"],
                u["user_battery"], u["user_diamonds"], u["user_cup"],
                u["user_last_daily"], u.get("last_mine_message_id"),
                u["user_clan"]
            ))

        conn.commit()
        conn.close()


    # -------------------------------------------------
    # ذخیره کل clans در دیتابیس
    # -------------------------------------------------
    def save_clans():
        conn = get_conn()
        cur = conn.cursor()

        # حذف کامل جداول
        cur.execute("DELETE FROM clan_members")
        cur.execute("DELETE FROM clan_join_requests")
        cur.execute("DELETE FROM clan_treasury")
        cur.execute("DELETE FROM clans")

        # ذخیره‌سازی
        for c in clans:
            cur.execute("INSERT INTO clans (clan_id, name, leader_id) VALUES (%s,%s,%s)",
                        (c["clan_id"], c["name"], c["leader_id"]))

            # اعضا
            for m in c["members"]:
                cur.execute("INSERT INTO clan_members (clan_id, user_id) VALUES (%s,%s)",
                            (c["clan_id"], m))

            # درخواست‌ها
            for r in c["join_requests"]:
                cur.execute("INSERT INTO clan_join_requests (clan_id, user_id) VALUES (%s,%s)",
                            (c["clan_id"], r))

            # خزانه
            t = c["treasury"]
            cur.execute("""
                INSERT INTO clan_treasury (clan_id, iron, battery, robot, requests)
                VALUES (%s,%s,%s,%s,%s)
            """, (
                c["clan_id"],
                t["iron"], t["battery"], t["robot"],Json(t.get("requests", {}))
            ))

        conn.commit()
        conn.close()


    # -------------------------------------------------
    # createUser بدون تغییر
    # -------------------------------------------------
    def createUser(id):

        # اگر کاربر در db وجود دارد
        for user in db:
            if user["user_id"] == id:
                return

        # ساخت کاربر جدید
        new_user = {
            "user_id": id,
            "user_iron": 10000,
            "user_bots": 1000,
            "user_battery": 10,
            "user_diamonds": 0,
            "user_cup": 0,
            "user_last_daily": "",
            "last_mine_message_id": None,
            "user_clan": None
        }

        db.append(new_user)
        save_db()
except Exception as e:
    print("❌Error:", e)
    pass
