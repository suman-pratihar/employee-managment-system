import psycopg2
from config import DB_HOST,DB_PORT,DB_NAME,DB_USER,DB_PASSWORD
class Database:
    def __init__ (self):
        self.conn=None
        self.cursor=None
    def connect (self):
        try:
            self.conn=psycopg2.connect (
                host=DB_HOST,
                port=DB_PORT,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD
            )
            self.cursor=self.conn.cursor()
            print("database connected")
        except Exception as e:
            print("connection error:",e)    

    def close (self):
        if self.cursor:
            self.cursor.close()  
        if self.conn:
            self.conn.close()         
            print("database connection close")

    