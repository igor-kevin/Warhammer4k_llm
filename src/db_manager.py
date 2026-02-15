import psycopg
from contextlib import contextmanager
from dotenv import load_dotenv
import os

load_dotenv(override=True)

PARAMETROS = dict(
    host=os.getenv('DB_HOST'),
    port=os.getenv('DB_PORT'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    dbname=os.getenv('DB_NAME')
)


@contextmanager
def nova_conexao_db():
    conexao = psycopg.connect(**PARAMETROS)
    try:
        print('\nconectado')
        yield conexao
    finally:
        if (conexao):
            conexao.close()
            print('fim')


if __name__ == "__main__":
    try:
        with nova_conexao_db() as conexao:
            try:
                cur = conexao.cursor()
                cur.execute("SELECT * FROM brotherhoods")
                rows = cur.fetchall()
            except psycopg.Error as er:
                print('erro: ', er)
            else:
                print('Vamo ve')
            finally:
                print("Acabou a consulta")
    except psycopg.Error as err:
        print('erro de conexão com a database: ', err)
