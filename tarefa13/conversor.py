from zeep import Client

wsdl = "https://www.dataaccess.com/webservicesserver/NumberConversion.wso?WSDL"

cliente = Client(wsdl)

try:
    # Solicita um número inteiro ao usuário
    numero = int(input("Digite um número inteiro: "))
    if numero < 0:
        print("Digite um número positivo.")
    else:
        # Chama a função NumberToWords da API
        resultado = cliente.service.NumberToWords(numero)

        print(f"Número: {numero}")
        print(f"Por extenso em inglês: {resultado.strip()}")

except ValueError:
    print("Erro: digite um número inteiro válido.")
except Exception as erro:
    print(f"Erro ao acessar a API: {erro}")