from db_manager import nova_conexao_db
import psycopg


def listar_military_forces():
    listagem = []
    chapters = []
    try:
        with nova_conexao_db() as conexao:
            with conexao.cursor() as cursor:
                cursor.execute("SELECT id, name FROM military_forces")
                resultado = cursor.fetchall()
                for row in resultado:
                    listagem.append(f"{row[0]} - {row[1]}")
                cursor.execute("SELECT id, name FROM chapters_regiments")
                resultado = cursor.fetchall()
                for row in resultado:
                    chapters.append(f"{row[0]} - {row[1]}")

    except psycopg.Error as e:
        print(f"Erro ao listar forças militares: {e}")
    else:
        print(f"Militares = {listagem} \n Chapters = {chapters}")


def descreve_forca_militar(military_name: str):
    print(f"Descrevendo a força militar {military_name}...")
    descricao = ""
    query = """SELECT description
                FROM military_forces
                WHERE name LIKE %s"""
    args = (military_name,)

    try:
        with nova_conexao_db() as conexao:
            with conexao.cursor() as cursor:
                cursor.execute(query, args)
                resultado = cursor.fetchone()
                if resultado:
                    descricao += resultado[0]
                else:
                    print(f"Militar {military_name} não encontrado.")
    except psycopg.Error as e:
        print(f"Erro ao descrever força militar: {e}")
    else:
        print(f"Descrição de {military_name}: {descricao}")
    return descricao


def descreve_chapter_regiment(chapter_name: str):
    print(f"Descrevendo o chapter/regimento {chapter_name}...")
    descricao = dict()
    query = """SELECT notes, specializations, primarch
                FROM chapters_regiments
                WHERE name LIKE %s"""
    args = (chapter_name,)
    try:
        with nova_conexao_db() as conexao:
            with conexao.cursor() as cursor:
                cursor.execute(query, args)
                resultado = cursor.fetchone()
                if resultado:
                    descricao = {
                        "notes": resultado[0],
                        "specializations": resultado[1],
                        "primarch": resultado[2]}
                else:
                    print(f"Chapter/Regimento {chapter_name} não encontrado.")
    except psycopg.Error as e:
        print(f"Erro ao descrever chapter/regimento: {e}")
    else:
        print(f"Descrição de {chapter_name}: {descricao}")
    texto = gerar_descricao_chapter(chapter_name, descricao)
    return texto


def gerar_descricao_chapter(chapter_name: str, descricao: dict) -> str:    
    if chapter_name == "Grey Knights":
        return f"""O capítulo {chapter_name} foi criado diretamente da gene-seed do Imperador, e é o único capítulo de Space Marines criado diretamente por ele. O capítulo é composto exclusivamente por Irmãos de Batalha psicologicamente resistentes e geneticamente modificados, selecionados entre os mais devotos e corajosos dos Space Marines. Eles são conhecidos por sua devoção inabalável ao Imperador e por sua missão sagrada de combater as forças do Caos, especialmente os demônios do Warp. Os Cavaleiros Cinzentos são a primeira linha de defesa contra as ameaças demoníacas, e são frequentemente enviados em missões suicidas para enfrentar os horrores que outros capítulos evitam."""
    
    return f"""O regimento {chapter_name} é descendente do primarca {descricao['primarch']}, e é especializado em {descricao['specializations']}.
Notas adicionais: {descricao['notes']}"""


if __name__ == "__main__":
    listar_military_forces()
    descreve_forca_militar("Adeptus Astartes")
    ultramarines = descreve_chapter_regiment("Ultramarines")
    assert "O regimento Ultramarines é descendente do primarca Roboute Guilliman," in ultramarines, "error no guillimna"
    print(ultramarines)
    g_knights = descreve_chapter_regiment("Grey Knights")
    assert "O capítulo Grey Knights foi criado diretamente da gene-seed do Imperador" in g_knights, "erro no g knights"
    print(g_knights)