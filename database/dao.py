from database.DB_connect import DBConnect

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_tratte(guadagno_medio_minimo):
        '''la prima query risolve già il problema facendo la group by indipendetemente dall ordine dei 2 elementi
        e predendo solo quelle con guadagno medio per tratta maggiore della soglia data in input'''
        from model.tratta import Tratta         #per evitare importo circ
        tratte= {}
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query='''SELECT 
                    t.id1, 
                    h1.nome AS nome_hub1, 
                    t.id2, 
                    h2.nome AS nome_hub2, 
                    t.media_tratta
                    FROM (SELECT 
                            LEAST(id_hub_origine, id_hub_destinazione) AS id1,
                            GREATEST(id_hub_origine, id_hub_destinazione) AS id2,
                            AVG(valore_merce) AS media_tratta
                            FROM spedizione
                            GROUP BY id1, id2) AS t
                    JOIN hub h1 ON t.id1 = h1.id
                    JOIN hub h2 ON t.id2 = h2.id
                    WHERE t.media_tratta >= %s'''
        cursor.execute(query, (guadagno_medio_minimo,))
        for row in cursor:
            if row['id1'] is not None and row['id2'] is not None and ((row['id1'], row['id2']) not in tratte or (row['id2'], row['id1']) not in tratte):
                tratte[(row['id1'], row['id2'])] = Tratta(row['id1'], row['id2'], row['nome_hub1'], row['nome_hub2'], row['media_tratta'])
        cursor.close()
        conn.close()
        print(tratte)
        return tratte

    @staticmethod
    def get_tot_hub():
        '''restituisce solo lo scalare con numero totale di hub'''
        tot_hub = -1
        conn = DBConnect.get_connection()
        cursor = conn.cursor()
        query = '''SELECT count(*) as tot_hub
                    FROM hub'''
        cursor.execute(query)
        for row in cursor:
            if row[0] >= 0:
                tot_hub = row[0]
        cursor.close()
        conn.close()
        print(tot_hub)
        return tot_hub

    @staticmethod
    def get_tot_tratte(guadagno_medio_minimo):
        '''restituisce solo il totale delle tratte'''
        from model.tratta import Tratta  # per evitare importo circ
        tot_tratte = -1
        conn = DBConnect.get_connection()
        cursor = conn.cursor()
        query = '''SELECT 				count(*) as num_tratte
                    FROM (SELECT 
                            LEAST(id_hub_origine, id_hub_destinazione) AS id1,
                            GREATEST(id_hub_origine, id_hub_destinazione) AS id2,
                            AVG(valore_merce) AS media_tratta
                            FROM spedizione
                            GROUP BY id1, id2) AS t
                    WHERE t.media_tratta >= %s'''
        cursor.execute(query, (guadagno_medio_minimo,))
        for row in cursor:
            if row[0] >= 0:
                tot_tratte = row[0]
        cursor.close()
        conn.close()
        print(tot_tratte)
        return tot_tratte
