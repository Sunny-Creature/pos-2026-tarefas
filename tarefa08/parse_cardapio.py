from pathlib import Path
from xml.dom.minidom import parse

def obter_texto(elemento, nome_tag):
    """Retorna o texto de uma tag filha, removendo espaços extras."""
    elementos = elemento.getElementsByTagName(nome_tag)
    if not elementos or elementos[0].firstChild is None:
        return "Não informado"
    return elementos[0].firstChild.nodeValue.strip()

def carregar_cardapio():
    """Carrega o cardápio XML localizado na mesma pasta deste script."""
    caminho_xml = Path(__file__).resolve().parent / "cardapio.xml"
    documento = parse(str(caminho_xml))
    return documento.getElementsByTagName("prato")

def exibir_menu(pratos):
    print("\n========== CARDÁPIO ==========")
    for prato in pratos:
        identificador = prato.getAttribute("id")
        nome = obter_texto(prato, "nome")
        print(f"{identificador} - {nome}")
    print("==============================")

def exibir_detalhes(prato):
    """Imprime todas as informações disponíveis para o prato escolhido."""
    identificador = prato.getAttribute("id")
    nome = obter_texto(prato, "nome")
    descricao = obter_texto(prato, "descricao")

    elementos_ingredientes = prato.getElementsByTagName("ingrediente")
    ingredientes = [
        ingrediente.firstChild.nodeValue.strip()
        for ingrediente in elementos_ingredientes
        if ingrediente.firstChild is not None
    ]

    elemento_preco = prato.getElementsByTagName("preco")
    if elemento_preco:
        preco_elemento = elemento_preco[0]
        preco = (preco_elemento.firstChild.nodeValue.strip()
                 if preco_elemento.firstChild is not None else "Não informado")
        moeda = preco_elemento.getAttribute("moeda") or "Não informada"
    else:
        preco = "Não informado"
        moeda = "Não informada"

    calorias = obter_texto(prato, "calorias")
    tempo_preparo = obter_texto(prato, "tempoPreparo")

    print("\n====== DETALHES DO PRATO ======")
    print(f"ID: {identificador}")
    print(f"Nome: {nome}")
    print(f"Descrição: {descricao}")
    print("Ingredientes:")
    if ingredientes:
        for ingrediente in ingredientes:
            print(f"- {ingrediente}")
    else:
        print("- Não informado")
    print(f"Preço: {moeda} {preco}")
    print(f"Calorias: {calorias}")
    print(f"Tempo de preparo: {tempo_preparo}")
    print("===============================")

def main():
    try:
        pratos = carregar_cardapio()
    except (OSError, Exception) as erro:
        print(f"Não foi possível carregar o arquivo cardapio.xml: {erro}")
        return
    if not pratos:
        print("O arquivo cardapio.xml não contém pratos.")
        return

    exibir_menu(pratos)
    opcao = input("Digite o ID do prato que deseja consultar: ").strip().upper()

    prato_escolhido = next(
        (prato for prato in pratos if prato.getAttribute("id").upper() == opcao),
        None,
    )
    if prato_escolhido is None:
        print(f"Não foi encontrado nenhum prato com o ID '{opcao}'.")
        return

    exibir_detalhes(prato_escolhido)

if __name__ == "__main__":
    main()