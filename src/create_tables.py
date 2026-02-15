from db_manager import nova_conexao_db
import psycopg


def criar_tabelas():
    comandos = [{
        "tabela": "militatary_forces",
        "command": """CREATE TABLE IF NOT EXISTS military_forces (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(40) NOT NULL,
                    description TEXT,
                    small_description varchar(150))"""
        },
        {
        "tabela": "chapters_regiments",
        "command": """CREATE TABLE IF NOT EXISTS chapters_regiments (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(60) NOT NULL,
                    homeworld VARCHAR(20),
                    primarch VARCHAR(60),
                    military_id INTEGER NOT NULL,
                    specializations TEXT,
                    notes TEXT,
                    FOREIGN KEY (military_id)
                        REFERENCES military_forces (id)
                        ON DELETE CASCADE)"""
        },
        {
        "tabela": "membros",
        "command": """CREATE TABLE IF NOT EXISTS membros(
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(40) NOT NULL,
                    description TEXT,
                    accepted_date DATE,
                    military_force_id INTEGER NOT NULL,
                    sub_unit_id INTEGER,
                    FOREIGN KEY (military_force_id)
                        REFERENCES chapters_regiments (id)
                        ON DELETE CASCADE,
                    FOREIGN KEY (sub_unit_id)
                        REFERENCES chapters_regiments(id)
                        ON DELETE SET NULL)"""
        },
        
        {
        "tabela": "generated_images",
        "command": """CREATE TABLE IF NOT EXISTS generated_images (
                    id SERIAL PRIMARY KEY,
                    image_url TEXT NOT NULL,
                    description TEXT,
                    membro_id INTEGER,
                    created_at DATE DEFAULT NOW(),
                    FOREIGN KEY (membro_id)
                        REFERENCES membros (id)
                        ON DELETE CASCADE)"""

        }]

    try:
        with nova_conexao_db() as conexao:
            for comando in comandos:
                try:
                    cur = conexao.cursor()
                    cur.execute(comando['command'])
                    conexao.commit()
                    print(f"Tabela {comando['tabela']} criada com sucesso!")
                except psycopg.Error as er:
                    print(f'Erro ao criar tabela {comando["tabela"]}: ', er)
                finally:
                    print(f"Fim da criação da tabela {comando['tabela']}")
    except psycopg.Error as er:
        print('Erro de conexão com a database: ', er)


if __name__ == "__main__":
    try:
        criar_tabelas()
    except Exception as e:
        print('Erro ao criar tabelas: ', e)
    else:
        try:
            with nova_conexao_db() as conexao:
                try:
                    cur = conexao.cursor()
                    cur.execute("DROP TABLE IF EXISTS generated_images, membros, chapters_regiments, military_forces")
                    conexao.commit()
                    print("Tabelas apagadas com sucesso!")
                except psycopg.Error as er:
                    print('Erro ao apagar tabelas: ', er)
        except psycopg.Error as er:
            print('Erro de conexão com a database: ', er)