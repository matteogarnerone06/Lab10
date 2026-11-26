from model.bonifico import Bonifico
from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.banca import Banca
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    def get_all_bonifici(self):
        lista_bonifici = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = '''SELECT * FROM bonifico b '''
        cursor.execute(query)
        for riga in cursor:
            bonifico = Bonifico(riga["id"],riga["id_banca"],riga["codice_operazione"],riga["id_filiale_origine"],riga["id_filiale_destinazione"],riga["data_disposizione"],riga["commissione"],riga["data_accredito"],riga["importo"])
            lista_bonifici.append(bonifico)
        cursor.close()
        cnx.close()
        return lista_bonifici

    def get_all_filiali(self):
        dizionario_filiali = {}
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = '''SELECT * FROM filiale f '''
        cursor.execute(query)
        for riga in cursor:
            filiale = Filiale(riga["id"],riga["codice"],riga["nome"],riga["citta"],riga["provincia"],riga["latitudine"],riga["longitudine"])
            dizionario_filiali[filiale.id] = (filiale)
        cursor.close()
        cnx.close()
        return dizionario_filiali

    def get_all_banca(self):
        lista_banca = []
        cnx = DBConnect.get_connection()
        cursore = cnx.cursor(dictionary=True)
        query = '''SELECT * FROM banca b '''
        cursore.execute(query)
        # print(cursore.fetchall())
        for riga in cursore:
            banca = Banca(riga["id"],riga["codice"],riga["nome"])
            lista_banca.append(banca)
        cursore.close()
        cnx.close()
        return lista_banca

