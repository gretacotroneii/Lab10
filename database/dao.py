from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_filiali():
        conn=DBConnect.get_connection()
        try:
            cursor=conn.cursor(dictionary=True)
            try:
                cursor.execute('''SELECT id, codice, nome, citta, provincia, latitudine, longitudine
                                FROM filiale''')
                result={}
                for row in cursor:
                    filiale=Filiale(
                        id=row['id'],
                        codice=row['codice'],
                        nome=row['nome'],
                        citta=row['citta'],
                        provincia=row['provincia'],
                        latitudine=row['latitudine'],
                        longitudine=row['longitudine'],
                    )
                    result[filiale.id]=filiale
                return result
            finally:
                cursor.close()
        finally:
            conn.close()


    @staticmethod
    def get_collegamenti():
        conn=DBConnect.get_connection()
        try:
            cursor=conn.cursor(dictionary=True)
            try:
                query='''SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                                GREATEST (id_filiale_origine, id_filiale_destinazione) AS f2,
                                SUM(importo) AS tot_importo,
                                COUNT(*) AS num_bonifici
                         FROM bonifico
                         GROUP BY f1, f2
                    '''
                cursor.execute(query)
                result=[]
                for row in cursor:
                    result.append((row['f1'], row['f2'], row['tot_importo'], row['num_bonifici']))
                return result
            finally:
                cursor.close()
        finally:
            conn.close()







