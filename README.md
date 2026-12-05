# JobHunter TI 🎯

Sistema desenvolvido em **Python** para centralizar vagas de emprego em TI e acompanhar o andamento das candidaturas pelo terminal, com persistência de dados em **JSON**.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)
![PyCharm](https://img.shields.io/badge/PyCharm-000000?style=for-the-badge&logo=pycharm&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-yellow?style=for-the-badge)

---

## 💡 Sobre o Projeto

O projeto nasceu de um problema real: as oportunidades aparecem espalhadas em diversas plataformas — como **LinkedIn**, **Indeed**, **Glassdoor**, **CIEE**, **InfoJobs**, **Catho** e sites de empresas — e muitas vagas acabam se perdendo entre e-mails, páginas e formulários de candidatura.

A proposta do **JobHunter TI** é centralizar essas informações em um único local, permitir o controle de cada etapa seletiva e, futuramente, ajudar a descobrir novas oportunidades com mais rapidez.

> **Zero dependências externas:** O projeto utiliza apenas recursos da biblioteca padrão do Python (`json`, `pathlib`), dispensando instalações com `pip`.

---

## ✅ Funcionalidades Implementadas

- [x] **Cadastro de vagas** com geração automática de identificador único (`ID`)
- [x] **Listagem completa** de todas as oportunidades registradas
- [x] **Pesquisa inteligente** por empresa, cargo ou status
- [x] **Atualização de status** com validação de `ID` e tratamento de entradas inválidas
- [x] **Persistência automática** em arquivo `JSON` (salva alterações e carrega os dados ao iniciar)

---

## 📋 Estrutura de Dados da Vaga

Cada vaga cadastrada é representada como um objeto com os seguintes atributos:

| Campo | Descrição | Exemplo |
| :--- | :--- | :--- |
| **`id`** | Identificador único gerado automaticamente | `1` |
| **`empresa`** | Nome da empresa contratante | `TechCorp` |
| **`cargo`** | Título ou posição da vaga | `Desenvolvedor Python Júnior` |
| **`link`** | URL da página da vaga ou candidatura | `https://...` |
| **`status`** | Etapa atual do processo seletivo | `Candidatado` |

**Fluxo de status planejado:**
`Candidatado` ➔ `Em análise` ➔ `Entrevista` ➔ `Teste técnico` ➔ `Aprovado` / `Rejeitado`

---

## 📂 Estrutura e Arquitetura do Projeto

```text
jobhunter_ti/
├── main.py              # Interface de terminal e menu principal
├── README.md            # Documentação do projeto
├── models/
│   └── vaga.py          # Definição da classe Vaga
├── services/
│   └── sistema.py       # Regras de negócio, busca e persistência JSON
├── data/
│   └── vagas.json       # Base de dados local das candidaturas
├── docs/
│   └── requisitos.md    # Escopo, requisitos e planejamento
└── tests/               # Reservada para testes automatizados futuros
```

| Arquivo / Diretório | Responsabilidade |
| :--- | :--- |
| **`main.py`** | Apresenta o menu, recebe as escolhas do usuário e aciona as funções do sistema |
| **`models/vaga.py`** | Define a classe `Vaga` e estrutura os atributos de cada oportunidade |
| **`services/sistema.py`** | Concentra as regras de negócio: cadastro, busca, atualização e leitura/gravação em JSON |
| **`data/vagas.json`** | Armazena os registros salvos entre as execuções do programa |
| **`docs/requisitos.md`** | Documenta o problema, objetivos, requisitos e evolução planejada |
| **`tests/`** | Diretório preparado para os futuros testes automatizados |

**Fluxo de camadas:**
```text
main.py  ➔  services/sistema.py  ➔  models/vaga.py  ➔  data/vagas.json
```

---

## 🚀 Como Executar

### Pré-requisitos
- **Python 3** instalado
- **PyCharm**, **VS Code** ou terminal compatível

### Passo a passo

1. Clone o repositório:
   ```bash
   git clone https://github.com/gabrielalm-tech/jobhunter-ti.git
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd jobhunter-ti
   ```
3. Execute a aplicação:
   ```bash
   python main.py
   ```
   *(Em sistemas Linux/macOS, utilize `python3 main.py` se necessário.)*

### Menu do Terminal

```text
=== GERENCIADOR DE VAGAS ===

1 - Cadastrar vaga
2 - Listar vagas
3 - Pesquisar vaga
4 - Atualizar status
0 - Sair
```

> **Dica para versionamento:** Para publicar ou compartilhar o projeto sem expor suas candidaturas pessoais, mantenha o arquivo `data/vagas.json` apenas com uma lista vazia: `[]`.

---

## 🗺️ Roadmap

### Próximos Passos
- [ ] Validar os status permitidos na entrada de dados
- [ ] Adicionar data da candidatura e data da entrevista
- [ ] Aprimorar mensagens e validações no terminal
- [ ] Implementar testes automatizados na pasta `tests/`
- [ ] Desenvolver interface gráfica (GUI)

### Evoluções Futuras
- [ ] Dashboard de acompanhamento de candidaturas e filtros avançados
- [ ] Leitura automática de e-mails para detectar novas oportunidades e atualizações
- [ ] Sistema de notificações de novas vagas
- [ ] Integração com APIs e fontes externas de emprego
- [ ] Migração do armazenamento de `JSON` para **SQLite** e criação de versão **Web**

---

## 🧠 Tecnologias & Conceitos Praticados

- **Python & POO:** Classes, objetos, métodos especiais (`__init__`, `__str__`) e encapsulamento de dados
- **Arquitetura Modular:** Separação de responsabilidades entre interface (`main`), serviços (`services`) e modelos (`models`)
- **Estruturas & Fluxo:** Listas, compreensão/iteração, condicionais, laços `while` e tratamento de exceções (`try` / `except`)
- **Persistência & Arquivos:** Serialização/desserialização com `json` e manipulação segura de caminhos com `pathlib`

---

## 👨‍💻 Autor

Desenvolvido por **Gabriel Ribeiro Almeida** — estudante de Técnico em Informática e Tecnologia em Análise e Desenvolvimento de Sistemas.
