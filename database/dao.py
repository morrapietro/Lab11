from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_stazioni():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = f"""
                    SELECT *
                    FROM stazione
                 """
        cursor.execute(query)

        result = []
        for row in cursor:
            s = Stazione(**row)
            result.append(s)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def read_tratte(year):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = f"""
                    SELECT *
                    FROM tratta
                    WHERE anno <=%s
                 """
        cursor.execute(query, (year,))

        result = []
        for row in cursor:
            t = Tratta(**row)
            result.append(t)
        cursor.close()
        conn.close()
        return result




