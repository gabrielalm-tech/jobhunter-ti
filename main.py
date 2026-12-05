from services.sistema import (
  cadastrar_vaga,
  listar_vagas,
  pesquisar_vaga,
  atualizar_status,
  excluir_vaga
)

while True:
  print("\n=== GERENCIADOR DE VAGAS ===")
  print("1 - Cadastrar vaga")
  print("2 - Listar vagas")
  print("3 - Pesquisar vaga")
  print("4 - atualizar vagas")
  print("5 - excluir vagas")
  print("0 - Sair")

  opcao = input("Escolha uma opção: ")

  if opcao == "1":
    vaga = cadastrar_vaga()
    print(f"\nVaga cadastrada com sucesso: {vaga}")
  elif opcao == "2":
    listar_vagas()
  elif opcao == "3":
    pesquisar_vaga()
  elif opcao == "4":
    atualizar_status()
  elif opcao == "5":
    excluir_vaga()
  elif opcao == "0":
    print("Encerrando o sistema...")
    break
  else:
    print("Opção inválida! Tente novamente.")

# aqui fica a interação com o usuário

