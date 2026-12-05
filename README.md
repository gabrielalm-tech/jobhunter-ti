JobHunter TI

O JobHunter TI é um sistema desenvolvido em Python para organizar vagas de emprego e acompanhar o andamento das candidaturas em um único lugar.

O projeto nasceu de um problema real: as oportunidades aparecem em diferentes plataformas, como LinkedIn, Indeed, Glassdoor, CIEE, InfoJobs, Catho e sites de empresas. Muitas vagas acabam se perdendo entre e-mails, páginas e formulários de candidatura.

A proposta do JobHunter TI é centralizar essas informações e, futuramente, ajudar o usuário a descobrir novas oportunidades com mais rapidez.
Status do projeto

🚧 Projeto em desenvolvimento.

A versão atual funciona pelo terminal e utiliza um arquivo JSON para manter as vagas salvas mesmo após o encerramento do programa.
Funcionalidades implementadas

    Cadastrar uma nova vaga
    Gerar um identificador único para cada vaga
    Listar todas as vagas cadastradas
    Pesquisar vagas por empresa, cargo ou status
    Atualizar o status de uma candidatura
    Validar o ID informado pelo usuário
    Salvar as vagas em um arquivo JSON
    Carregar automaticamente as vagas ao iniciar o programa
    Manter as alterações após o encerramento do sistema

Informações de uma vaga

Cada vaga possui:

    ID
    Empresa
    Cargo
    Link
    Status

Os status utilizados no planejamento do projeto são:

    Candidatado
    Em análise
    Entrevista
    Teste técnico
    Aprovado
    Rejeitado

Tecnologias e conceitos utilizados

    Python
    Programação orientada a objetos
    Classes e objetos
    Funções
    Listas
    Estruturas condicionais
    Laços de repetição
    Tratamento de exceções com try e except
    Importação de módulos
    Persistência de dados com JSON
    Manipulação de caminhos com pathlib
    Separação de responsabilidades

O projeto utiliza apenas recursos da biblioteca padrão do Python. Portanto, a versão atual não precisa de dependências externas instaladas com pip.
Estrutura do projeto

jobhunter_ti/
├── main.py
├── README.md
├── models/
│   └── vaga.py
├── services/
│   └── sistema.py
├── data/
│   └── vagas.json
├── docs/
│   └── requisitos.md
└── tests/

Responsabilidade dos arquivos

    main.py: apresenta o menu, recebe as escolhas do usuário e chama as funções do sistema.
    models/vaga.py: define a classe Vaga e os dados que representam uma oportunidade.
    services/sistema.py: contém as regras do sistema, como cadastro, busca, atualização, salvamento e carregamento.
    data/vagas.json: armazena as vagas cadastradas.
    docs/requisitos.md: registra o problema, o objetivo, os requisitos e a evolução planejada.
    tests/: reservada para os testes automatizados que serão adicionados futuramente.

Arquitetura atual

O projeto foi organizado para separar as responsabilidades:

main.py
   ↓
services/sistema.py
   ↓
models/vaga.py
   ↓
data/vagas.json

O main.py cuida da interação com o usuário. O sistema.py executa as regras da aplicação. O vaga.py representa cada vaga como um objeto. O arquivo vagas.json mantém os dados armazenados.
Como executar
Requisitos

Python 3 instalado
PyCharm, VS Code ou outro editor compatível com Python

Passos

Clone ou baixe este repositório.
Abra a pasta do projeto no PyCharm ou em outro editor.
Certifique-se de que o interpretador Python está configurado.

Execute o arquivo:

python main.py

Dependendo da configuração do sistema, pode ser necessário usar:

python3 main.py

Menu atual

=== GERENCIADOR DE VAGAS ===

1 - Cadastrar vaga
2 - Listar vagas
3 - Pesquisar vaga
4 - Atualizar status
0 - Sair

Persistência dos dados

As vagas são armazenadas em:

data/vagas.json

Ao iniciar o programa, os registros do arquivo são carregados e transformados novamente em objetos da classe Vaga.

Quando uma vaga é cadastrada ou tem seu status atualizado, a lista é salva novamente no arquivo. Dessa forma, os dados não são perdidos ao encerrar o sistema.

Para distribuir ou publicar o projeto sem dados pessoais, o arquivo pode ser mantido com uma lista vazia:

[]

Roadmap
Próximos passos

Criar uma interface gráfica
Validar os status permitidos
Adicionar data da candidatura
Adicionar data da entrevista
Melhorar as mensagens e validações
Criar testes automatizados
Publicar a primeira versão no GitHub

Evoluções futuras

Criar um dashboard de candidaturas
Adicionar filtros avançados
Ler automaticamente e-mails relacionados a vagas
Identificar novas oportunidades recebidas por e-mail
Enviar notificações sobre novas vagas
Integrar APIs e fontes externas
Migrar o armazenamento de JSON para SQLite
Criar uma versão web

Objetivo de longo prazo

A evolução planejada é transformar o JobHunter TI em uma ferramenta capaz de centralizar candidaturas, identificar novas oportunidades e reduzir o tempo entre a publicação de uma vaga e a candidatura do usuário.
Aprendizados

Este projeto está sendo desenvolvido como meu primeiro projeto completo em Python.

Durante o desenvolvimento, estou praticando:

análise de um problema real;
definição de requisitos e de um MVP;
modelagem de entidades;
organização de arquivos e módulos;
programação orientada a objetos;
tratamento de entradas inválidas;
pesquisa e alteração de objetos em listas;
persistência de dados;
depuração de erros;
evolução incremental de software.

Autor
Desenvolvido por Gabriel Ribeiro Almeida, estudante de Técnico em Informática e Tecnologia em Análise e Desenvolvimento de Sistemas.