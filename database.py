import aiomysql

class Database:
    host = "127.0.0.1"
    port = 3306
    user = "root"
    password = "diyorbek"
    database = "monk_bot"

    @classmethod
    async def connect(cls):
        return await aiomysql.connect(
            host=cls.host,
            port=cls.port,
            user=cls.user,
            password=cls.password,
            db=cls.database,
            autocommit=True
        )


class User:
    @staticmethod
    async def create_table():
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                await cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        chatID BIGINT UNIQUE NOT NULL,
                        full_name VARCHAR(255) NOT NULL,
                        username VARCHAR(255),
                        is_admin BOOLEAN,
                        created_at DATETIME default CURRENT_TIMESTAMP
                    )
                """)
        finally:
            conn.close()


    @staticmethod
    async def create(full_name, chatID, username, is_admin=False):
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                sql = "INSERT INTO users (full_name, chatID, username, is_admin) values (%s, %s, %s, %s)"
                await cursor.execute(sql, (full_name, chatID, username, is_admin))
                print(f"Yangi user: {full_name} ({chatID})")

        except Exception as e:
            print(f"User -> create() xatolik: {e}")
        finally:
            conn.close()

    @staticmethod
    async def get(chatID):
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                sql = f"select * from users where chatID={chatID}"
                await cursor.execute(sql)
                user = await cursor.fetchone()
                return user
        except Exception as e:
            print(f"User -> get() xatolik: {e}")
        finally:
            conn.close()

    @staticmethod
    async def create_not_exists(full_name, chatID, username, is_admin=False):
        user = await User.get(chatID=chatID)
        if not user:
            await User.create(
                full_name=full_name,
                chatID=chatID,
                username=username
            )
        return await User.get(chatID=chatID)


class Group:
    columns = ['id', 'chatID', 'title', 'is_welcome', 'is_join_delete', 'is_link_delete', 'is_bad_word_delete', 'is_admin', 'created_at']
    
    @staticmethod
    async def create_table():
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                await cursor.execute("""
                    CREATE TABLE IF NOT EXISTS guruhlar (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        chatID BIGINT UNIQUE NOT NULL,
                        title VARCHAR(255) NOT NULL,
                        is_welcome BOOLEAN,
                        is_join_delete BOOLEAN,
                        is_link_delete BOOLEAN,
                        is_bad_word_delete BOOLEAN,
                        is_admin BOOLEAN,
                        created_at DATETIME default CURRENT_TIMESTAMP
                    )
                """)
        finally:
            conn.close()

    @staticmethod
    async def create(title, chatID):
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                sql = "INSERT INTO guruhlar (title, chatID) values (%s, %s)"
                await cursor.execute(sql, (title, chatID))
                print(f"Yangi guruh: {title} ({chatID})")

        except Exception as e:
            print(f"Guruh -> create() xatolik: {e}")
        finally:
            conn.close()

    @staticmethod
    async def get(chatID):
        conn = await Database.connect()

        try:
            async with conn.cursor() as cursor:
                sql = f"select * from guruhlar where chatID={chatID}"
                await cursor.execute(sql)
                group = await cursor.fetchone()
                return group
        except Exception as e:
            print(f"guruhlar -> get() xatolik: {e}")
        finally:
            conn.close()

    @staticmethod
    async def create_not_exists(title, chatID):
        group = await Group.get(chatID=chatID)
        if not group:
            await Group.create(
                title=title,
                chatID=chatID
            )
        return await Group.get(chatID=chatID)

    @staticmethod
    async def update_admin(chatID, admin=False):
        conn = await Database.connect()
        
        try:
            async with conn.cursor() as cursor:
                sql = f"UPDATE guruhlar SET is_admin={admin} WHERE chatID={chatID}"
                await cursor.execute(sql)
                print(f"Bot guruhda admin bo'ldimi?: {admin}")

        except Exception as e:
            print(f"Guruh -> update_admin() xatolik: {e}")
        finally:
            conn.close()

    @staticmethod
    async def update(chatID, column, value):
        conn = await Database.connect()
        
        try:
            async with conn.cursor() as cursor:
                sql = f"UPDATE guruhlar SET {column}={value} WHERE chatID={chatID}"
                await cursor.execute(sql)
                print(f"Bot guruhda ma'lumot o'zgardi: {column} -> {value}")

        except Exception as e:
            print(f"Guruh -> update() xatolik: {e}")
        finally:
            conn.close()
    