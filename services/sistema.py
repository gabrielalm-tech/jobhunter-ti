import json
from pathlib import Path

from models.vaga import Vaga

vagas = []

CAMINHO_ARQUIVO = Path(__file__).resolve().parent.parent / "data" / "vagas.json"

def cadastrar_vaga():
  empresa = input("Empresa: ")
  cargo = input("Cargo: ")
  link = input("Link: ")
  status = input("Status (Enter para 'Candidatado'): ") or "Candidatado"

  novo_id = max((vaga.id for vaga in vagas), default=0) + 1

  nova_vaga = Vaga(
      id=novo_id, empresa=empresa, cargo=cargo, link=link, status=status
  )

  vagas.append(nova_vaga)  # Salva na lista do sistema
  salvar_vagas()

  return nova_vaga


def listar_vagas():
  if not vagas:
    print("\nNenhuma vaga cadastrada.")
  else:
    print("\n--- Vagas Cadastradas ---")
    for vaga in vagas:
      print(vaga)


def pesquisar_vaga():
  termo = input("Pesquisar: ").lower()
  resultados = []
  for vaga in vagas:
    if (
        termo in vaga.empresa.lower()
        or termo in vaga.cargo.lower()
        or termo in vaga.status.lower()
    ):
      resultados.append(vaga)

  if not resultados:
    print(f"\nNenhuma vaga encontrada para '{termo}'.")
  else:
    print(f"\n=== Resultados para '{termo}' ===")
    for vaga in resultados:
      print(vaga)


def atualizar_status():
  if not vagas:
    print("\nNenhuma vaga cadastrada.")
    return

  while True:
    try:
      id_procurado = int(
          input("\nDigite o ID da vaga (ou 0 para voltar ao menu): ")
      )
    except ValueError:
      print("Entrada inválida! Digite apenas números.")
      continue  # Volta para o início do while True e pede o ID novamente

    if id_procurado == 0:
      print("Voltando ao menu...")
      return  # Sai da função e volta para o menu principal

    for vaga in vagas:
      if vaga.id == id_procurado:
        print(vaga)
        print(f"Status atual: {vaga.status}")

        novo_status = input("Novo status: ")
        vaga.status = novo_status
        salvar_vagas()
        print("Status atualizado com sucesso!")
        return  # Concluiu a tarefa, sai da função

    # Se o 'for' terminar sem encontrar o ID, o código chega aqui e repete o while:
    print(f"Nenhuma vaga encontrada com o ID {id_procurado}. Tente novamente.")


def salvar_vagas():
    dados = []

    for vaga in vagas:
      dados.append(vaga.para_dicionario())

    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
      json.dump(
        dados,
        arquivo,
        ensure_ascii=False,
        indent=4
      )


def carregar_vagas():
  if not CAMINHO_ARQUIVO.exists():
    return

  with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

  for item in dados:
    vaga = Vaga(
      id=item["id"],
      empresa=item["empresa"],
      cargo=item["cargo"],
      link=item["link"],
      status=item["status"]
    )

    vagas.append(vaga)


carregar_vagas()


def excluir_vaga():
  if not vagas:
    print("\nNenhuma vaga cadastrada.")
    return

  while True:
    try:
      id_procurado = int(
        input("\nDigite o ID da vaga (ou 0 para voltar ao menu): ")
      )
    except ValueError:
      print("Entrada inválida! Digite apenas números.")
      continue

      if id_procurado == 0:
        print("Voltando ao menu...")
        return

    for vaga in vagas:
      if vaga.id == id_procurado:
        print("\nVaga encontrada:")
        print(vaga)

        confirmacao = input(
          "Tem certeza que deseja excluir? (S/N): "
        ).strip().upper()

        if confirmacao == "S":
          vagas.remove(vaga)
          salvar_vagas()
          print("Vaga excluída com sucesso!")
        else:
          print("Exclusão cancelada.")

        return

    print(
      f"Nenhuma vaga encontrada com o ID {id_procurado}. "
      "Tente novamente."
    )
