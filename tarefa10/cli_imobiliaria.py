#!/usr/bin/env python3
"""Consulta interativa dos imóveis cadastrados em imoveis.json."""

import json
from pathlib import Path


ARQUIVO_DADOS = Path(__file__).with_name("imoveis.json")


def carregar_imoveis():
    """Carrega os imóveis do arquivo JSON."""
    try:
        with ARQUIVO_DADOS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        print(f"Erro: arquivo '{ARQUIVO_DADOS.name}' não encontrado.")
        return []
    except json.JSONDecodeError as erro:
        print(f"Erro: o JSON contém dados inválidos ({erro}).")
        return []

    imoveis = dados.get("imoveis", [])
    if not isinstance(imoveis, list):
        print("Erro: a propriedade 'imoveis' deve ser uma lista.")
        return []
    return imoveis


def mostrar_menu(imoveis):
    """Exibe o índice de imóveis disponíveis."""
    print("\n" + "=" * 58)
    print("              CONSULTA DE IMÓVEIS")
    print("=" * 58)
    for imovel in imoveis:
        endereco = imovel.get("endereco") or {}
        cidade = endereco.get("cidade") or "Cidade não informada"
        descricao = imovel.get("descricao") or "Sem descrição"
        print(f"ID: {imovel.get('id')} | {descricao} ({cidade})")
    print("-" * 58)
    print("Digite o ID para ver os detalhes ou 'sair' para encerrar.")


def valor_ou_padrao(valor):
    return valor if valor not in (None, "") else "Não informado"


def mostrar_detalhes(imovel):
    """Imprime todos os dados de um imóvel em formato legível."""
    proprietario = imovel.get("proprietario") or {}
    endereco = imovel.get("endereco") or {}
    caracteristicas = imovel.get("caracteristicas") or {}
    telefones = proprietario.get("telefones") or []

    print("\n" + "=" * 58)
    print(f"                 IMÓVEL ID {imovel.get('id')}")
    print("=" * 58)
    print("\nDESCRIÇÃO")
    print(f"  {valor_ou_padrao(imovel.get('descricao'))}")

    print("\nPROPRIETÁRIO")
    print(f"  Nome:     {valor_ou_padrao(proprietario.get('nome'))}")
    print(f"  E-mail:   {valor_ou_padrao(proprietario.get('email'))}")
    print(f"  Telefone(s): {', '.join(telefones) if telefones else 'Não informado'}")

    print("\nENDEREÇO")
    print(f"  Rua:      {valor_ou_padrao(endereco.get('rua'))}")
    print(f"  Número:   {valor_ou_padrao(endereco.get('numero'))}")
    print(f"  Bairro:   {valor_ou_padrao(endereco.get('bairro'))}")
    print(f"  Cidade:   {valor_ou_padrao(endereco.get('cidade'))}")

    print("\nCARACTERÍSTICAS")
    print(f"  Tamanho:  {valor_ou_padrao(caracteristicas.get('tamanho_m2'))} m²")
    print(f"  Quartos:  {valor_ou_padrao(caracteristicas.get('quartos'))}")
    print(f"  Banheiros:{valor_ou_padrao(caracteristicas.get('banheiros'))}")

    print("\nVALOR")
    print(f"  {valor_ou_padrao(imovel.get('valor'))}")
    print("=" * 58)


def main():
    imoveis = carregar_imoveis()
    if not imoveis:
        print("Nenhum imóvel disponível para consulta.")
        return

    while True:
        mostrar_menu(imoveis)
        escolha = input("\nID do imóvel: ").strip()

        if escolha.lower() in ("sair", "q", "quit", "exit"):
            print("\nPrograma encerrado. Até logo!")
            break

        try:
            identificador = int(escolha)
        except ValueError:
            print("Entrada inválida. Digite um ID numérico ou 'sair'.")
            continue

        imovel_encontrado = next(
            (imovel for imovel in imoveis
             if str(imovel.get("id")) == str(identificador)),
            None
        )

        if imovel_encontrado is None:
            print(f"Não existe imóvel com ID {identificador}. Tente novamente.")
        else:
            mostrar_detalhes(imovel_encontrado)
            input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
