from urllib.request import Request, urlopen
from xml.dom import minidom

URL = "http://webservices.oorsprong.org/websamples.countryinfo/CountryInfoService.wso"

def consultar_api(funcao, parametro, valor):
    xml_envio = f"""<?xml version="1.0" encoding="utf-8"?>
    <soap:Envelope
        xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"
        xmlns:web="http://www.oorsprong.org/websamples.countryinfo">
        <soap:Header/>
        <soap:Body>
            <web:{funcao}>
                <web:{parametro}>{valor}</web:{parametro}>
            </web:{funcao}>
        </soap:Body>
    </soap:Envelope>
    """

    requisicao = Request(
        URL,
        data=xml_envio.encode("utf-8"),
        headers={
            "Content-Type": "text/xml; charset=utf-8"
        },
        method="POST"
    )

    with urlopen(requisicao, timeout=20) as resposta:
        conteudo = resposta.read()

    documento = minidom.parseString(conteudo)
    erros = documento.getElementsByTagNameNS("*", "Fault")

    if erros:
        raise Exception(erros[0].toxml())

    resultado = documento.getElementsByTagName("*")
    for elemento in resultado:
        if elemento.localName and elemento.localName.endswith("Result"):
            return "".join(
                no.data for no in elemento.childNodes
                if no.nodeType == no.TEXT_NODE
            ).strip()
    return "Nenhum resultado encontrado."

# - - - - MENU PRINCIPAL - - - -
while True:
    print("\n========== COUNTRY INFO SERVICE ==========")
    print("1 - Consultar capital de um país")
    print("2 - Consultar moeda de um país")
    print("3 - Consultar nome de um país")
    print("0 - Sair")
    print("==========================================")

    opcao = input("Digite a opção desejada: ")
    if opcao == "0":
        print("Programa encerrado!")
        break

    if opcao in ["1", "2", "3"]:
        codigo = input(
            "Digite a sigla ISO do país (ex: BR, US, PT): "
        ).strip().upper()

        if len(codigo) != 2 or not codigo.isalpha():
            print("Digite uma sigla ISO válida de dois caracteres.")
            continue

        try:
            if opcao == "1":
                resultado = consultar_api(
                    "CapitalCity",
                    "sCountryISOCode",
                    codigo
                )
                print(f"\nCapital: {resultado}")
            elif opcao == "2":
                resultado = consultar_api(
                    "CountryCurrency",
                    "sCountryISOCode",
                    codigo
                )
                print(f"\nMoeda: {resultado}")
            elif opcao == "3":
                resultado = consultar_api(
                    "CountryName",
                    "sCountryISOCode",
                    codigo
                )
                print(f"\nPaís: {resultado}")
        except Exception as erro:
            print(f"\nErro ao consultar a API: {erro}")
    else:
        print("Opção inválida! Tente novamente.")