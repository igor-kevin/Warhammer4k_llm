from db_manager import nova_conexao_db
from create_tables import criar_tabelas
from config_army import populate_db
import psycopg

def popular_tabelas():
    try:
        criar_tabelas()
    except Exception as e:
        print('Erro ao criar tabelas: ', e)
    else:
        try:
            with nova_conexao_db() as conexao:
                try:
                    populate_db()
                    print("Tabelas populadas com sucesso!")
                except psycopg.Error as er:
                    print('Erro ao popular tabelas: ', er)
        except psycopg.Error as er:
            print('Erro de conexão com a database: ', er)


if __name__ == "__main__":
    popular_tabelas()