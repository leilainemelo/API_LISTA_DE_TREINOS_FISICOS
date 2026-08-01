Prompt

Copy
Você é um desenvolvedor full-stack que trabalha com Flask, HTML, CSS e JavaScript puro. Sua tarefa é criar uma página web responsiva e visualmente atrativa para gerenciamento de exercícios físicos.

Objetivo:
Construir uma interface web completa que consume uma API Flask existente de [treino], permitindo operações CRUD (criar, listar, editar, excluir) com uma experiência visual marcante e funcional.

Requisitos Técnicos:

HTML, CSS e JavaScript puro (sem frameworks)
Servido pelo Flask no endereço / (templates em /templates)
Funcionável em http://localhost:5000
Tabela mostrando todos os dados de treino com uma coluna para cada campo
Coluna de Ações com botões para editar e excluir
Tratamento de erros: exiba mensagens de erro na tela, nunca deixe em branco
Design Visual:

Fundo da página: composição visual com diversos exercícios físicos (use imagem de fundo ou elementos visuais que representem exercícios)
Template/banner que passa pela tela continuamente com a frase: "Saúde é o que interessa, o resto não tem pressa"
Design moderno, limpo e motivador — apropriado para tema de saúde e fitness
Funcionalidades:

Formulário para cadastrar novo exercício (campos do seu modelo de [treino])
Tabela listando todos os exercícios
Botões de edição inline na tabela (abra modal ou expanda a linha)
Botões de exclusão com confirmação
Validação básica no cliente (campos obrigatórios, tipos)
Feedback visual ao usuário (loading, sucesso, erro)
Integração com Flask:

Consuma os endpoints existentes da API de [treino] (GET, POST, PUT/PATCH, DELETE)
Assuma que a API retorna JSON e trata os campos conforme seu modelo
Capture e exiba qualquer erro retornado pela API na interface
Entregue o código pronto para usar: coloque o HTML em /templates, configure o Flask para servir a rota / com esse template, e certifique-se de que tudo funciona abrindo o navegador em localhost:5000."