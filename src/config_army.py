from db_manager import nova_conexao_db
import psycopg


def populate_db():
    data = {"chapters_regiments": [{
                        "name": "Dark Angels",
                        "homeworld": "",
                        "primarch": "Lion El’Jonson",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "White Scars",
                        "homeworld": "",
                        "primarch": "Jaghatai Khan",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Space Wolves",
                        "homeworld": "",
                        "primarch": "Leman Russ",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Imperial Fists",
                        "homeworld": "",
                        "primarch": "Rogal Dorn",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Blood Angels",
                        "homeworld": "",
                        "primarch": "Sanguinius",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Iron Hands",
                        "homeworld": "",
                        "primarch": "Ferrus Manus",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Ultramarines",
                        "homeworld": "",
                        "primarch": "Roboute Guilliman",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Salamanders",
                        "homeworld": "",
                        "primarch": "Vulkan",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Raven Guard",
                        "homeworld": "",
                        "primarch": "Corvus Corax",
                        "specializations": "",
                        "notes": ""
                    },
                    {
                        "name": "Grey Knights",
                        "homeworld": "",
                        "primarch": "",
                        "specializations": "",
                        "notes": """
                            Os Cavaleiros Cinzentos são os defensores secretos da humanidade contra os habitantes da Distorção. Eles são os campeões não
                            vistos e não ouvidos que, fora do conhecimento das massas, evitaram desastre numa escala galáctica em incontáveis ocasiões. Os
                            Cavaleiros Cinzentos são um Capítulo de Fuzileiros Espaciais altamente especializado, servindo aos Caçadores de Daemônios do
                            Ordo Malleus. Cada um é um guerreiro-psyker de habilidade e potência prodigiosas e sua fé é tão forte que nenhum Irmão de
                            Batalha se curvou aos Poderes Ruinosos nos dez mil anos de existência do Capítulo. Trajados em armadura inscrita com os mais
                            poderosos sigilos de proteção e portando armas de fabricação arcana e às vezes até alienígena, os Cavaleiros Cinzentos enfrentam
                            inimigos que nenhum outro poderia, ou iria, enfrentar.
                        """
                    }
                ],
            "militatary_forces": [
                    {
                        "name": "Astra Militarum",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Navis Imperialis",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Adeptus Astartes",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Adeptus Mechanicus",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Collegia Titanica",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Militarum Tempestus",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Questor Imperialis",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Legio Cybernetica",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Adepta Sororitas",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Adeptus Custodes",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Adeptus Arbites",
                        "description": "",
                        "small_description": ""
                    },
                    {
                        "name": "Sisters of Silence",
                        "description": "",
                        "small_description": ""
                    }
                    ]

        }   
    flag_ok = False
    try:
        with nova_conexao_db() as conexao:
            for item in data['militatary_forces']:
                try:
                    cur = conexao.cursor()
                    cur.execute(f"""INSERT INTO military_forces (name, description, small_description) 
                                    VALUES (%s, %s, %s)""",
                                (item['name'], item['description'], item['small_description']))
                    
                    print("Cadastro realizado")
                except psycopg.Error as er:
                    flag_ok = False
                    print('erro: ', er)
                else:
                    flag_ok = True

            try:
                cur = conexao.cursor()
                cur.execute("SELECT id FROM military_forces where name = 'Adeptus Astartes'")
                astartes_id = cur.fetchone()[0]
                print(astartes_id, ' = id do astartes do tipo', type(astartes_id))
            except psycopg.Error as er:
                print('erro: ', er)
                flag_ok = False
            else:
                flag_ok = True

            for item in data['chapters_regiments']:
                try:
                    cur = conexao.cursor()
                    cur.execute(f"""INSERT INTO chapters_regiments (name, homeworld, primarch, military_id, specializations, notes) 
                                    VALUES (%s, %s, %s, %s, %s, %s)""",
                                (item['name'], item['homeworld'], item['primarch'], astartes_id, item['specializations'], item['notes']))
                    
                    print("Cadastro realizado")
                except psycopg.Error as er:
                    print('erro: ', er)
                    flag_ok = False
                else:
                    flag_ok = True

            if flag_ok is True:
                conexao.commit()
                print('Commitado e tudo foi feito')
            else:
                conexao.rollback()
                print('Deu erro em algum momento, então foi feito rollback')
            print("Acabou a consulta")
    except psycopg.Error as err:
        print('erro de conexão com a database: ', err)


if __name__ == "__main__":
    populate_db()
