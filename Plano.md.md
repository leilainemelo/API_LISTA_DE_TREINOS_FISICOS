Projeto Individual — API Fullstack com OpenCode



Curso: Programação em IA Generativa — SENAI

Duração:  8 horas (dia completo)

Aluno : Leilaine 





| 1ª hora | Etapas 1 e 2 — Setup + Escolha e planejamento do projeto |

| 2ª hora | Etapa 3 — Escrever o AGENTS.md |

| 3ª hora | Etapa 4 — Gerar o backend com o OpenCode |

| 4ª hora | Etapa 5 — Bateria de testes no Postman |

| 5ª hora | Etapa 6 — Frontend integrado |

| 6ª hora | Etapa 7 — Criar e usar uma skill |

| 7ª hora | Etapa 8 — Desafio extra |

| 8ª hora | Etapa 9 — GitHub + README + entrega |





## 

## **Etapas 1 e 2 — Setup + Escolha e planejamento do projeto |**



1\. Qual é o meu projeto :



O projeto será uma série de treinos que possa ser feito de forma gratuita ou em casa utilizando o peso do corpo.







2\. Quais campos ele tem, e de que tipo :



Treino > Escolha seu treino



Agachamento

Agachamento\_com\_salto

Agachamento\_sumo

Avanço

Burpee

Corda\_1000\_saltos

Corda\_15\_minutos

Correr\_10km

Correr\_5km

Correr\_caminhar

Corrida\_1\_hora

Corrida\_30\_minutos

Flexão

Meditar

Polichinelo

Prancha

Saltos

Stiff

Supino

Tríceps

Yoga



## **Etapa 3 — Escrever o AGENTS.md |**





3.Esse projeto é uma lista de exercicios para os usuarios que não tem uma rotina aplicada de treinos ,mas gostaria de movimentar o corpo e não sabe por onde começar, os treinos são feitos com o peso do corpo e gratuito, possibilitanto que seja feito em casa ou na rua.



A chamada inicial sera "Treino"



A listas do Treino (id) :



agachamento

agachamento\_com\_salto

agachamento\_sumo

avanço

burpee

corda\_1000\_saltos

corda\_15\_minutos

correr\_10km

correr\_5km

correr\_caminhar

corrida\_1\_hora

corrida\_30\_minutos

flexão

meditar

polichinelo

prancha

saltos

stiff

supino

triceps

yoga





\*Regras código\* : 

O código deve ser comentado em portugues 

Tudo em um arquivo só app.py

Python com flask

O sistema nunca pode travar, aponte os erros sempre com uma mensagem "\*retorno de erros\*"





\*Rotas projeto\* :



Treino 

id: agachamento, agachamento\_com\_salto, agachamento\_sumo , avanço , burpee , corda\_1000\_saltos , corda\_15\_minutos , correr\_10km , correr\_5km , correr\_caminhar , corrrida\_1\_hora , corrida\_30\_minutos , flexão , meditar , polichinelo , prancha , saltos , stiff , supino , triceps , yoga







GET    /treino → lista todos 



GET    /treino/<id>   → busca um 



POST   /treino       → cadastra



PUT    /treino/<id>   → atualiza



DELETE /treino/<id>   → remove





\*Retorno de erros\* :



Use sempre o código de resposta certo:

&#x20;  - deu certo ............ Show ! deu certo

&#x20;  - cadastrou ............ Cadastrado com sucesso

&#x20;  - não existe ........... Ops ! exercicio não encontrado











3\. Quais serão minhas 5 rotas Escreva no padrão REST



GET    /treino        → lista todos

GET    /treino/<id>   → busca um

POST   /treino       → cadastra

PUT    /treino/<id>   → atualiza

DELETE /treino/<id>   → remove







## Etapa 4 — Gerar o backend com o OpenCode |





\# Importa os recursos principais do Flask para criar a API e responder em JSON.

from flask import Flask, jsonify, request





\# Cria a aplicacao Flask em um unico arquivo, conforme a regra do projeto.

app = Flask(\_\_name\_\_)





\# Define a porta e o link local usados para acessar esta API.

PORTA = 5000

LINK\_API = f"http://127.0.0.1:{PORTA}"

\#http://127.0.0.1:5000





\# Guarda os treinos em memoria para deixar o exemplo simples e gratuito.

treinos = {

&#x20;   "agachamento": {

&#x20;       "id": "agachamento",

&#x20;       "nome": "Agachamento",

&#x20;       "descricao": "Exercicio para pernas e gluteos usando apenas o peso do corpo.",

&#x20;       "execução": "agache e levante repetidas vezes",    

&#x20;       "média\_caloria\_gasta": 80,

&#x20;   },

&#x20;   "agachamento\_com\_salto": {

&#x20;       "id": "agachamento\_com\_salto",

&#x20;       "nome": "Agachamento com salto",

&#x20;       "descricao": "Agachamento com impulso para aumentar o gasto de energia.",

&#x20;       "execução": "agache e salte repetidas vezes",

&#x20;       "média\_caloria\_gasta": 120,

&#x20;   },

&#x20;   "agachamento\_sumo": {

&#x20;       "id": "agachamento\_sumo",

&#x20;       "nome": "Agachamento sumo",

&#x20;       "descricao": "Variacao do agachamento com pernas mais afastadas.",

&#x20;       "execução": "afaste as pernas e agache",

&#x20;       "média\_caloria\_gasta": 75,

&#x20;   },

&#x20;   "avanço": {

&#x20;       "id": "avanço",

&#x20;       "nome": "Avanco",

&#x20;       "descricao": "Passada alternada para fortalecer pernas e equilibrio.",

&#x20;       "execução": "passadas alternadas",

&#x20;       "média\_caloria\_gasta": 85,

&#x20;   },

&#x20;   "burpee": {

&#x20;       "id": "burpee",

&#x20;       "nome": "Burpee",

&#x20;       "descricao": "Exercicio completo que combina agachamento, prancha e salto.",

&#x20;       "execução":"agache, faça prancha e salte",

&#x20;       "média\_caloria\_gasta": 150,

&#x20;   },

&#x20;   "corda\_1000\_saltos": {

&#x20;       "id": "corda\_1000\_saltos",

&#x20;       "nome": "Corda 1000 saltos",

&#x20;       "descricao": "Treino de cardio com meta de mil saltos de corda.",

&#x20;       "execução": "pule a corda",

&#x20;       "média\_caloria\_gasta": 140,

&#x20;   },

&#x20;   "corda\_15\_minutos": {

&#x20;       "id": "corda\_15\_minutos",

&#x20;       "nome": "Corda 15 minutos",

&#x20;       "descricao": "Treino continuo de corda por quinze minutos.",

&#x20;       "execução": "pule a corda por 15 minutos",

&#x20;       "média\_caloria\_gasta": 180,

&#x20;   },

&#x20;   "correr\_10km": {

&#x20;       "id": "correr\_10km",

&#x20;       "nome": "Correr 10km",

&#x20;       "descricao": "Corrida de dez quilometros para resistencia.",

&#x20;       "execução": "corra por 10 km, no seu tempo e ritmo",

&#x20;       "média\_caloria\_gasta": 700,

&#x20;   },

&#x20;   "correr\_5km": {

&#x20;       "id": "correr\_5km",

&#x20;       "nome": "Correr 5km",

&#x20;       "descricao": "Corrida de cinco quilometros para condicionamento.",

&#x20;       "execução": "corra 5 km no seu tempo e ritmo",

&#x20;       "média\_caloria\_gasta": 350,

&#x20;   },

&#x20;   "correr\_caminhar": {

&#x20;       "id": "correr\_caminhar",

&#x20;       "nome": "Correr e caminhar",

&#x20;       "descricao": "Alternancia entre corrida leve e caminhada.",

&#x20;       "execução": "corra e caminhe",

&#x20;       "média\_caloria\_gasta": 220,

&#x20;   },

&#x20;   "corrida\_1\_hora": {

&#x20;       "id": "corrida\_1\_hora",

&#x20;       "nome": "Corrida 1 hora",

&#x20;       "descricao": "Corrida em ritmo confortavel durante uma hora.",

&#x20;       "execução": "corra por 1 hora",

&#x20;       "média\_caloria\_gasta": 600,

&#x20;   },

&#x20;   "corrida\_30\_minutos": {

&#x20;       "id": "corrida\_30\_minutos",

&#x20;       "nome": "Corrida 30 minutos",

&#x20;       "descricao": "Corrida em ritmo leve ou moderado por trinta minutos.",

&#x20;       "execução":"corra por 30 minutos",

&#x20;       "média\_caloria\_gasta": 300,

&#x20;   },

&#x20;   "flexão": {

&#x20;       "id": "flexão",

&#x20;       "nome": "Flexao",

&#x20;       "descricao": "Exercicio para peito, ombros e triceps com o peso do corpo.",

&#x20;       "execução": "Flexione os cotovelos lentamente, levando o peito em direção ao chão",

&#x20;       "média\_caloria\_gasta": 60,

&#x20;   },

&#x20;   "meditar": {

&#x20;       "id": "meditar",

&#x20;       "nome": "Meditar",

&#x20;       "descricao": "Pratica de respiracao e foco para relaxamento.",

&#x20;       "execução": "Atenção plena na respiração ou nos sons, sem julgamento",

&#x20;       "média\_caloria\_gasta": 20,

&#x20;   },

&#x20;   "polichinelo": {

&#x20;       "id": "polichinelo",

&#x20;       "nome": "Polichinelo",

&#x20;       "descricao": "Exercicio aerobico simples para aquecimento.",

&#x20;       "execução": "Salte levemente, afastando os pés lateralmente. Ao mesmo tempo, eleve os braços até ficarem acima da cabeça",

&#x20;       "média\_caloria\_gasta": 110,

&#x20;   },

&#x20;   "prancha": {

&#x20;       "id": "prancha",

&#x20;       "nome": "Prancha",

&#x20;       "descricao": "Exercicio isometrico para fortalecer o abdomen.",

&#x20;       "execução": "Mantenha o corpo reto, formando uma linha dos ombros até os calcanhares",

&#x20;       "média\_caloria\_gasta": 40,

&#x20;   },

&#x20;   "saltos": {

&#x20;       "id": "saltos",

&#x20;       "nome": "Saltos",

&#x20;       "descricao": "Sequencia de saltos para explosao e condicionamento.",

&#x20;       "execução": "salte e flexione os joelhos ao tocar o chão para absorver o impacto",

&#x20;       "média\_caloria\_gasta": 120,

&#x20;   },

&#x20;   "stiff": {

&#x20;       "id": "stiff",

&#x20;       "nome": "Stiff",

&#x20;       "descricao": "Movimento para posterior de coxa e gluteos.",

&#x20;       "execução" : "Incline o tronco para frente, levando o peso em direção ao chão. Mantenha a coluna reta e o abdômen contraído. O quadril deve ser projetado para trás, como se fosse sentar",

&#x20;       "média\_caloria\_gasta": 70,

&#x20;   },

&#x20;   "supino": {

&#x20;       "id": "supino",

&#x20;       "nome": "Supino",

&#x20;       "descricao": "Exercicio de empurrar adaptavel para treino em casa.",

&#x20;       "execução": "Inspire e desça a barra, pode ser utilizado um cabo de vassoura, lentamente até a altura do peito",

&#x20;       "média\_caloria\_gasta": 60,





&#x20;   },

&#x20;   "triceps": {

&#x20;       "id": "triceps",

&#x20;       "nome": "Triceps",

&#x20;       "descricao": "Exercicio para fortalecer a parte de tras dos bracos.",

&#x20;       "execução": "Sente-se ou fique em pé, segurando o halter ou barra adaptável com ambas as mãos. Eleve o peso acima da cabeça, braços estendidos. Cotovelos próximos à cabeça, sem abrir lateralmente.",

&#x20;       "média\_caloria\_gasta": 50,

&#x20;   },

&#x20;   "yoga": {

&#x20;       "id": "yoga",

&#x20;       "nome": "Yoga",

&#x20;       "descricao": "Sequencia de mobilidade, respiracao e alongamento.",

&#x20;       "execução" : "A execução de yoga não é um único movimento, mas sim a prática de posturas (ásanas), respiração (pranayama) e concentração. O objetivo é alinhar corpo e mente, promovendo força, flexibilidade e calma interior. Sugerimos a pratica com algum video do youtube",

&#x20;       "média\_caloria\_gasta": 120,

&#x20;   },

}





\# Monta um retorno padrao para erros e evita respostas quebradas.

def retorno\_erro(mensagem, status\_code):

&#x20;   return jsonify({"retorno de erros": mensagem}), status\_code





\# Monta um retorno padrao para sucesso com dados opcionais.

def retorno\_sucesso(mensagem, dados=None, status\_code=200):

&#x20;   resposta = {"mensagem": mensagem}



&#x20;   if dados is not None:

&#x20;       resposta\["dados"] = dados



&#x20;   return jsonify(resposta), status\_code





\# Corrige pequenas divergencias de escrita dos ids definidos no enunciado.

def normalizar\_id(treino\_id):

&#x20;   if treino\_id == "corrrida\_1\_hora":

&#x20;       return "corrida\_1\_hora"



&#x20;   return treino\_id





\# Le o corpo JSON de forma segura para a API nao travar com entrada invalida.

def pegar\_json():

&#x20;   dados = request.get\_json(silent=True)



&#x20;   if not isinstance(dados, dict):

&#x20;       return None



&#x20;   return dados





\# Rota inicial da API com a chamada definida como Treino.

@app.get("/")

def inicio():

&#x20;   return retorno\_sucesso(

&#x20;       "Show ! deu certo",

&#x20;       {

&#x20;           "chamada": "Treino",

&#x20;           "porta": PORTA,

&#x20;           "link": LINK\_API,

&#x20;           "rota\_treinos": f"{LINK\_API}/treino",

&#x20;       },

&#x20;   )





\# Lista todos os treinos cadastrados.

@app.get("/treino")

def listar\_treinos():

&#x20;   return retorno\_sucesso("Show ! deu certo", list(treinos.values()))





\# Busca um treino pelo id informado na URL.

@app.get("/treino/<id>")

def buscar\_treino(id):

&#x20;   id = normalizar\_id(id)

&#x20;   treino = treinos.get(id)



&#x20;   if treino is None:

&#x20;       return retorno\_erro("Ops ! exercicio não encontrado", 404)



&#x20;   return retorno\_sucesso("Show ! deu certo", treino)





\# Cadastra um novo treino recebido pelo corpo da requisicao.

@app.post("/treino")

def cadastrar\_treino():

&#x20;   dados = pegar\_json()



&#x20;   if dados is None:

&#x20;       return retorno\_erro("Envie um JSON valido", 400)



&#x20;   treino\_id = dados.get("id")



&#x20;   if not treino\_id:

&#x20;       return retorno\_erro("Informe o id do exercicio", 400)



&#x20;   if treino\_id in treinos:

&#x20;       return retorno\_erro("Exercicio ja cadastrado", 409)



&#x20;   dados\["id"] = treino\_id

&#x20;   # Mantem o novo campo em todos os treinos cadastrados pela API.

&#x20;   dados.setdefault("média\_caloria\_gasta", 0)

&#x20;   treinos\[treino\_id] = dados



&#x20;   return retorno\_sucesso("Cadastrado com sucesso", dados, 201)





\# Atualiza um treino existente pelo id informado na URL.

@app.put("/treino/<id>")

def atualizar\_treino(id):

&#x20;   id = normalizar\_id(id)



&#x20;   if id not in treinos:

&#x20;       return retorno\_erro("Ops ! exercicio não encontrado", 404)



&#x20;   dados = pegar\_json()



&#x20;   if dados is None:

&#x20;       return retorno\_erro("Envie um JSON valido", 400)



&#x20;   dados\["id"] = id

&#x20;   treinos\[id].update(dados)



&#x20;   return retorno\_sucesso("Show ! deu certo", treinos\[id])





\# Remove um treino existente pelo id informado na URL.

@app.delete("/treino/<id>")

def remover\_treino(id):

&#x20;   id = normalizar\_id(id)

&#x20;   treino = treinos.pop(id, None)



&#x20;   if treino is None:

&#x20;       return retorno\_erro("Ops ! exercicio não encontrado", 404)



&#x20;   return retorno\_sucesso("Show ! deu certo", treino)





\# Retorna erro amigavel quando a rota nao existe.

@app.errorhandler(404)

def rota\_nao\_encontrada(erro):

&#x20;   return retorno\_erro("Rota nao encontrada", 404)





\# Retorna erro amigavel quando o metodo HTTP nao e permitido.

@app.errorhandler(405)

def metodo\_nao\_permitido(erro):

&#x20;   return retorno\_erro("Metodo nao permitido", 405)





\# Captura erros inesperados para o sistema nunca travar sem resposta JSON.

@app.errorhandler(Exception)

def erro\_inesperado(erro):

&#x20;   return retorno\_erro("Erro inesperado no servidor", 500)





\# Inicia o servidor Flask somente quando o arquivo for executado diretamente.

if \_\_name\_\_ == "\_\_main\_\_":

&#x20;   app.run(host="127.0.0.1", port=PORTA, debug=False)









## Etapa 5 — Bateria de testes no Postman |





Ok para GET - Apresente treinos na tela - http://127.0.0.1:5000/treino

Ok para post - adiciona treino 

Ok para delete - deletar treino

Ok para GET por ID (treino) -  Apresente treinos na tela -  http://127.0.0.1:5000/treino/saltos







## Etapa 6 — Frontend integrado |



6. Solicitação "opencode" para criação do Frontend.



6.1 - Solicitei ajuda a IA COWBOY para criação desse prompt.



Prompt



Copy

Você é um desenvolvedor full-stack que trabalha com Flask, HTML, CSS e JavaScript puro. Sua tarefa é criar uma página web responsiva e visualmente atrativa para gerenciamento de exercícios físicos.



Objetivo:

Construir uma interface web completa que consume uma API Flask existente de \[treino], permitindo operações CRUD (criar, listar, editar, excluir) com uma experiência visual marcante e funcional.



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



Formulário para cadastrar novo exercício (campos do seu modelo de \[treino])

Tabela listando todos os exercícios

Botões de edição inline na tabela (abra modal ou expanda a linha)

Botões de exclusão com confirmação

Validação básica no cliente (campos obrigatórios, tipos)

Feedback visual ao usuário (loading, sucesso, erro)

Integração com Flask:



Consuma os endpoints existentes da API de \[treino] (GET, POST, PUT/PATCH, DELETE)

Assuma que a API retorna JSON e trata os campos conforme seu modelo

Capture e exiba qualquer erro retornado pela API na interface

Entregue o código pronto para usar: coloque o HTML em /templates, configure o Flask para servir a rota / com esse template, e certifique-se de que tudo funciona abrindo o navegador em localhost:5000.





### **Criado o index.html**



<!DOCTYPE html>

<html lang="pt-BR">

<head>

&#x20;   <meta charset="UTF-8">

&#x20;   <meta name="viewport" content="width=device-width, initial-scale=1.0">

&#x20;   <title>Treino - Gerenciador de Exercicios</title>

&#x20;   <style>

&#x20;       :root {

&#x20;           --verde: #38d979;

&#x20;           --verde-escuro: #0b6b3b;

&#x20;           --azul: #14213d;

&#x20;           --grafite: #101820;

&#x20;           --branco: #ffffff;

&#x20;           --vidro: rgba(255, 255, 255, 0.88);

&#x20;           --erro: #c62828;

&#x20;           --sucesso: #087f5b;

&#x20;           --sombra: 0 24px 70px rgba(0, 0, 0, 0.24);

&#x20;       }



&#x20;       \* {

&#x20;           box-sizing: border-box;

&#x20;       }



&#x20;       body {

&#x20;           margin: 0;

&#x20;           min-height: 100vh;

&#x20;           color: var(--grafite);

&#x20;           font-family: Arial, Helvetica, sans-serif;

&#x20;           background:

&#x20;               radial-gradient(circle at 12% 18%, rgba(56, 217, 121, 0.35), transparent 28%),

&#x20;               radial-gradient(circle at 88% 12%, rgba(255, 255, 255, 0.24), transparent 22%),

&#x20;               linear-gradient(135deg, rgba(16, 24, 32, 0.92), rgba(20, 33, 61, 0.88)),

&#x20;               url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='1100' height='700' viewBox='0 0 1100 700'%3E%3Cg fill='none' stroke='%23ffffff' stroke-opacity='.18' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M88 520c55-80 110-80 165 0M170 205l62 86 82-38 68 104M754 170c48 0 88 40 88 88s-40 88-88 88-88-40-88-88 40-88 88-88zM760 346v174M688 430h144M930 520l70-120 66 120M435 150l46 76 82-24 54 92M430 480h205M480 480l-34 78M588 480l46 78'/%3E%3Ccircle cx='145' cy='155' r='42'/%3E%3Ccircle cx='932' cy='340' r='34'/%3E%3C/g%3E%3C/svg%3E");

&#x20;           background-size: cover;

&#x20;           background-attachment: fixed;

&#x20;       }



&#x20;       .faixa-motivacional {

&#x20;           overflow: hidden;

&#x20;           background: var(--verde);

&#x20;           color: #052e1a;

&#x20;           font-weight: 800;

&#x20;           letter-spacing: 0.08em;

&#x20;           text-transform: uppercase;

&#x20;           white-space: nowrap;

&#x20;       }



&#x20;       .faixa-motivacional span {

&#x20;           display: inline-block;

&#x20;           padding: 12px 0;

&#x20;           min-width: 100%;

&#x20;           animation: passar 16s linear infinite;

&#x20;       }



&#x20;       @keyframes passar {

&#x20;           from { transform: translateX(100%); }

&#x20;           to { transform: translateX(-100%); }

&#x20;       }



&#x20;       .pagina {

&#x20;           width: min(1180px, calc(100% - 32px));

&#x20;           margin: 0 auto;

&#x20;           padding: 36px 0 48px;

&#x20;       }



&#x20;       .hero {

&#x20;           display: grid;

&#x20;           grid-template-columns: 1.2fr 0.8fr;

&#x20;           gap: 24px;

&#x20;           align-items: stretch;

&#x20;           margin-bottom: 24px;

&#x20;       }



&#x20;       .cartao {

&#x20;           border: 1px solid rgba(255, 255, 255, 0.35);

&#x20;           border-radius: 28px;

&#x20;           background: var(--vidro);

&#x20;           box-shadow: var(--sombra);

&#x20;           backdrop-filter: blur(12px);

&#x20;       }



&#x20;       .chamada {

&#x20;           padding: 34px;

&#x20;           color: var(--branco);

&#x20;           background: linear-gradient(135deg, rgba(8, 127, 91, 0.92), rgba(20, 33, 61, 0.92));

&#x20;           position: relative;

&#x20;           overflow: hidden;

&#x20;       }



&#x20;       .chamada::after {

&#x20;           content: "";

&#x20;           position: absolute;

&#x20;           right: -70px;

&#x20;           bottom: -95px;

&#x20;           width: 270px;

&#x20;           height: 270px;

&#x20;           border: 38px solid rgba(255, 255, 255, 0.12);

&#x20;           border-radius: 50%;

&#x20;       }



&#x20;       .chamada h1 {

&#x20;           margin: 0 0 12px;

&#x20;           font-size: clamp(2.3rem, 6vw, 5.4rem);

&#x20;           line-height: 0.95;

&#x20;       }



&#x20;       .chamada p {

&#x20;           max-width: 620px;

&#x20;           margin: 0;

&#x20;           color: rgba(255, 255, 255, 0.86);

&#x20;           font-size: 1.08rem;

&#x20;           line-height: 1.6;

&#x20;       }



&#x20;       .painel-status {

&#x20;           padding: 26px;

&#x20;           display: grid;

&#x20;           gap: 16px;

&#x20;       }



&#x20;       .contador {

&#x20;           display: flex;

&#x20;           align-items: center;

&#x20;           justify-content: space-between;

&#x20;           gap: 16px;

&#x20;           padding: 18px;

&#x20;           border-radius: 22px;

&#x20;           color: var(--branco);

&#x20;           background: var(--azul);

&#x20;       }



&#x20;       .link-frontend {

&#x20;           display: block;

&#x20;           padding: 14px 16px;

&#x20;           border-radius: 16px;

&#x20;           color: var(--azul);

&#x20;           background: #dff8e9;

&#x20;           font-weight: 800;

&#x20;           text-decoration: none;

&#x20;           word-break: break-all;

&#x20;       }



&#x20;       .link-frontend:hover {

&#x20;           text-decoration: underline;

&#x20;       }



&#x20;       .contador strong {

&#x20;           display: block;

&#x20;           font-size: 2.5rem;

&#x20;       }



&#x20;       .mensagem {

&#x20;           display: none;

&#x20;           padding: 14px 16px;

&#x20;           border-radius: 16px;

&#x20;           font-weight: 700;

&#x20;       }



&#x20;       .mensagem.visivel {

&#x20;           display: block;

&#x20;       }



&#x20;       .mensagem.erro {

&#x20;           color: var(--erro);

&#x20;           background: #ffebee;

&#x20;       }



&#x20;       .mensagem.sucesso {

&#x20;           color: var(--sucesso);

&#x20;           background: #e6fcf5;

&#x20;       }



&#x20;       .layout {

&#x20;           display: grid;

&#x20;           grid-template-columns: 360px 1fr;

&#x20;           gap: 24px;

&#x20;       }



&#x20;       .formulario, .lista {

&#x20;           padding: 24px;

&#x20;       }



&#x20;       h2 {

&#x20;           margin: 0 0 18px;

&#x20;           color: var(--azul);

&#x20;       }



&#x20;       label {

&#x20;           display: block;

&#x20;           margin-bottom: 14px;

&#x20;           color: #263238;

&#x20;           font-size: 0.92rem;

&#x20;           font-weight: 700;

&#x20;       }



&#x20;       input, textarea {

&#x20;           width: 100%;

&#x20;           margin-top: 7px;

&#x20;           border: 2px solid #d7eadf;

&#x20;           border-radius: 14px;

&#x20;           padding: 12px 13px;

&#x20;           font: inherit;

&#x20;           background: rgba(255, 255, 255, 0.92);

&#x20;           outline: none;

&#x20;           transition: border-color 0.2s, box-shadow 0.2s;

&#x20;       }



&#x20;       textarea {

&#x20;           min-height: 92px;

&#x20;           resize: vertical;

&#x20;       }



&#x20;       input:focus, textarea:focus {

&#x20;           border-color: var(--verde);

&#x20;           box-shadow: 0 0 0 4px rgba(56, 217, 121, 0.18);

&#x20;       }



&#x20;       .botoes {

&#x20;           display: flex;

&#x20;           flex-wrap: wrap;

&#x20;           gap: 10px;

&#x20;       }



&#x20;       button {

&#x20;           border: 0;

&#x20;           border-radius: 999px;

&#x20;           padding: 11px 16px;

&#x20;           color: var(--branco);

&#x20;           background: var(--verde-escuro);

&#x20;           font-weight: 800;

&#x20;           cursor: pointer;

&#x20;           transition: transform 0.2s, opacity 0.2s;

&#x20;       }



&#x20;       button:hover {

&#x20;           transform: translateY(-2px);

&#x20;       }



&#x20;       button:disabled {

&#x20;           cursor: wait;

&#x20;           opacity: 0.65;

&#x20;           transform: none;

&#x20;       }



&#x20;       .secundario {

&#x20;           color: var(--azul);

&#x20;           background: #dff8e9;

&#x20;       }



&#x20;       .perigo {

&#x20;           background: #c62828;

&#x20;       }



&#x20;       .tabela-area {

&#x20;           overflow-x: auto;

&#x20;           border-radius: 18px;

&#x20;           border: 1px solid #dbece2;

&#x20;       }



&#x20;       table {

&#x20;           width: 100%;

&#x20;           border-collapse: collapse;

&#x20;           min-width: 760px;

&#x20;           background: var(--branco);

&#x20;       }



&#x20;       th, td {

&#x20;           padding: 14px;

&#x20;           border-bottom: 1px solid #e8f2ed;

&#x20;           text-align: left;

&#x20;           vertical-align: top;

&#x20;       }



&#x20;       th {

&#x20;           color: var(--branco);

&#x20;           background: var(--azul);

&#x20;           font-size: 0.86rem;

&#x20;           text-transform: uppercase;

&#x20;           letter-spacing: 0.05em;

&#x20;       }



&#x20;       td {

&#x20;           line-height: 1.45;

&#x20;       }



&#x20;       .acoes {

&#x20;           display: flex;

&#x20;           gap: 8px;

&#x20;           white-space: nowrap;

&#x20;       }



&#x20;       .modal-fundo {

&#x20;           position: fixed;

&#x20;           inset: 0;

&#x20;           display: none;

&#x20;           place-items: center;

&#x20;           padding: 18px;

&#x20;           background: rgba(0, 0, 0, 0.58);

&#x20;           z-index: 10;

&#x20;       }



&#x20;       .modal-fundo.aberto {

&#x20;           display: grid;

&#x20;       }



&#x20;       .modal {

&#x20;           width: min(620px, 100%);

&#x20;           max-height: 92vh;

&#x20;           overflow: auto;

&#x20;           padding: 24px;

&#x20;       }



&#x20;       .carregando {

&#x20;           display: none;

&#x20;           align-items: center;

&#x20;           gap: 10px;

&#x20;           color: var(--azul);

&#x20;           font-weight: 800;

&#x20;       }



&#x20;       .carregando.visivel {

&#x20;           display: flex;

&#x20;       }



&#x20;       .bolinha {

&#x20;           width: 14px;

&#x20;           height: 14px;

&#x20;           border-radius: 50%;

&#x20;           background: var(--verde);

&#x20;           animation: pulsar 0.75s infinite alternate;

&#x20;       }



&#x20;       @keyframes pulsar {

&#x20;           to { transform: scale(1.45); opacity: 0.45; }

&#x20;       }



&#x20;       @media (max-width: 900px) {

&#x20;           .hero, .layout {

&#x20;               grid-template-columns: 1fr;

&#x20;           }

&#x20;       }



&#x20;       @media (max-width: 560px) {

&#x20;           .pagina {

&#x20;               width: min(100% - 20px, 1180px);

&#x20;               padding-top: 18px;

&#x20;           }



&#x20;           .chamada, .formulario, .lista, .painel-status {

&#x20;               padding: 18px;

&#x20;               border-radius: 22px;

&#x20;           }



&#x20;           .contador {

&#x20;               align-items: flex-start;

&#x20;               flex-direction: column;

&#x20;           }

&#x20;       }

&#x20;   </style>

</head>

<body>

&#x20;   <div class="faixa-motivacional">

&#x20;       <span>Saúde é o que interessa, o resto não tem pressa</span>

&#x20;   </div>



&#x20;   <main class="pagina">

&#x20;       <section class="hero">

&#x20;           <div class="cartao chamada">

&#x20;               <h1>Treino</h1>

&#x20;               <p>Gerencie exercicios gratuitos com peso do corpo para fazer em casa, na rua ou onde houver vontade de se movimentar.</p>

&#x20;           </div>



&#x20;           <aside class="cartao painel-status">

&#x20;               <div class="contador">

&#x20;                   <div>

&#x20;                       <span>Exercicios cadastrados</span>

&#x20;                       <strong id="totalTreinos">0</strong>

&#x20;                   </div>

&#x20;                   <span>CRUD Flask</span>

&#x20;               </div>

&#x20;               <a class="link-frontend" href="http://localhost:5000" target="\_blank" rel="noopener noreferrer">

&#x20;                   Acessar backend: http://localhost:5000

&#x20;               </a>

&#x20;               <div id="loading" class="carregando" aria-live="polite"><span class="bolinha"></span> Carregando dados...</div>

&#x20;               <div id="mensagem" class="mensagem" role="alert"></div>

&#x20;           </aside>

&#x20;       </section>



&#x20;       <section class="layout">

&#x20;           <form id="formCadastro" class="cartao formulario">

&#x20;               <h2>Novo exercicio</h2>

&#x20;               <label for="id">ID obrigatório

&#x20;                   <input id="id" name="id" type="text" placeholder="ex: abdominal" required>

&#x20;               </label>

&#x20;               <label for="nome">Nome

&#x20;                   <input id="nome" name="nome" type="text" placeholder="Nome do exercicio" required>

&#x20;               </label>

&#x20;               <label for="descricao">Descricao

&#x20;                   <textarea id="descricao" name="descricao" placeholder="Explique o objetivo do treino" required></textarea>

&#x20;               </label>

&#x20;               <label for="execucao">Execucao

&#x20;                   <textarea id="execucao" name="execução" placeholder="Explique como executar" required></textarea>

&#x20;               </label>

&#x20;               <div class="botoes">

&#x20;                   <button type="submit">Cadastrar</button>

&#x20;                   <button type="reset" class="secundario">Limpar</button>

&#x20;               </div>

&#x20;           </form>



&#x20;           <section class="cartao lista">

&#x20;               <h2>Lista de treinos</h2>

&#x20;               <div class="tabela-area">

&#x20;                   <table>

&#x20;                       <thead id="cabecalhoTabela"></thead>

&#x20;                       <tbody id="corpoTabela"></tbody>

&#x20;                   </table>

&#x20;               </div>

&#x20;           </section>

&#x20;       </section>

&#x20;   </main>



&#x20;   <div id="modalEdicao" class="modal-fundo" aria-hidden="true">

&#x20;       <form id="formEdicao" class="cartao modal">

&#x20;           <h2>Editar exercicio</h2>

&#x20;           <label for="editarId">ID

&#x20;               <input id="editarId" name="id" type="text" readonly>

&#x20;           </label>

&#x20;           <label for="editarNome">Nome

&#x20;               <input id="editarNome" name="nome" type="text" required>

&#x20;           </label>

&#x20;           <label for="editarDescricao">Descricao

&#x20;               <textarea id="editarDescricao" name="descricao" required></textarea>

&#x20;           </label>

&#x20;           <label for="editarExecucao">Execucao

&#x20;               <textarea id="editarExecucao" name="execução" required></textarea>

&#x20;           </label>

&#x20;           <div class="botoes">

&#x20;               <button type="submit">Salvar alteracoes</button>

&#x20;               <button id="fecharModal" type="button" class="secundario">Cancelar</button>

&#x20;           </div>

&#x20;       </form>

&#x20;   </div>



&#x20;   <script>

&#x20;       const API\_TREINO = "/treino";

&#x20;       const camposPrincipais = \["id", "nome", "descricao", "execução"];

&#x20;       let treinos = \[];

&#x20;       let treinoEditando = null;



&#x20;       const mensagem = document.getElementById("mensagem");

&#x20;       const loading = document.getElementById("loading");

&#x20;       const totalTreinos = document.getElementById("totalTreinos");

&#x20;       const cabecalhoTabela = document.getElementById("cabecalhoTabela");

&#x20;       const corpoTabela = document.getElementById("corpoTabela");

&#x20;       const formCadastro = document.getElementById("formCadastro");

&#x20;       const formEdicao = document.getElementById("formEdicao");

&#x20;       const modalEdicao = document.getElementById("modalEdicao");

&#x20;       const fecharModal = document.getElementById("fecharModal");



&#x20;       function mostrarLoading(ativo) {

&#x20;           loading.classList.toggle("visivel", ativo);

&#x20;           document.querySelectorAll("button").forEach((botao) => {

&#x20;               botao.disabled = ativo;

&#x20;           });

&#x20;       }



&#x20;       function mostrarMensagem(texto, tipo = "sucesso") {

&#x20;           mensagem.textContent = texto || "retorno de erros";

&#x20;           mensagem.className = `mensagem visivel ${tipo}`;

&#x20;       }



&#x20;       function limparMensagem() {

&#x20;           mensagem.textContent = "";

&#x20;           mensagem.className = "mensagem";

&#x20;       }



&#x20;       function textoErro(dados, resposta) {

&#x20;           if (dados \&\& dados\["retorno de erros"]) {

&#x20;               return dados\["retorno de erros"];

&#x20;           }



&#x20;           if (dados \&\& dados.mensagem) {

&#x20;               return dados.mensagem;

&#x20;           }



&#x20;           return `retorno de erros: status ${resposta.status}`;

&#x20;       }



&#x20;       async function chamarApi(url, opcoes = {}) {

&#x20;           mostrarLoading(true);

&#x20;           limparMensagem();



&#x20;           try {

&#x20;               const resposta = await fetch(url, opcoes);

&#x20;               const dados = await resposta.json().catch(() => null);



&#x20;               if (!resposta.ok) {

&#x20;                   throw new Error(textoErro(dados, resposta));

&#x20;               }



&#x20;               return dados;

&#x20;           } catch (erro) {

&#x20;               mostrarMensagem(erro.message || "retorno de erros", "erro");

&#x20;               throw erro;

&#x20;           } finally {

&#x20;               mostrarLoading(false);

&#x20;           }

&#x20;       }



&#x20;       function pegarCamposTabela() {

&#x20;           const todosCampos = new Set(camposPrincipais);

&#x20;           treinos.forEach((treino) => {

&#x20;               Object.keys(treino).forEach((campo) => todosCampos.add(campo));

&#x20;           });



&#x20;           return Array.from(todosCampos);

&#x20;       }



&#x20;       function criarLinhaVazia(colunas) {

&#x20;           const linha = document.createElement("tr");

&#x20;           const celula = document.createElement("td");

&#x20;           celula.colSpan = colunas + 1;

&#x20;           celula.textContent = "Nenhum exercicio cadastrado.";

&#x20;           linha.appendChild(celula);

&#x20;           corpoTabela.appendChild(linha);

&#x20;       }



&#x20;       function renderizarTabela() {

&#x20;           const campos = pegarCamposTabela();

&#x20;           cabecalhoTabela.innerHTML = "";

&#x20;           corpoTabela.innerHTML = "";



&#x20;           const linhaCabecalho = document.createElement("tr");

&#x20;           \[...campos, "Ações"].forEach((campo) => {

&#x20;               const th = document.createElement("th");

&#x20;               th.textContent = campo;

&#x20;               linhaCabecalho.appendChild(th);

&#x20;           });

&#x20;           cabecalhoTabela.appendChild(linhaCabecalho);



&#x20;           if (treinos.length === 0) {

&#x20;               criarLinhaVazia(campos.length);

&#x20;               return;

&#x20;           }



&#x20;           treinos.forEach((treino) => {

&#x20;               const linha = document.createElement("tr");



&#x20;               campos.forEach((campo) => {

&#x20;                   const celula = document.createElement("td");

&#x20;                   celula.textContent = treino\[campo] ?? "";

&#x20;                   linha.appendChild(celula);

&#x20;               });



&#x20;               const celulaAcoes = document.createElement("td");

&#x20;               celulaAcoes.className = "acoes";



&#x20;               const botaoEditar = document.createElement("button");

&#x20;               botaoEditar.type = "button";

&#x20;               botaoEditar.className = "secundario";

&#x20;               botaoEditar.textContent = "Editar";

&#x20;               botaoEditar.addEventListener("click", () => abrirEdicao(treino));



&#x20;               const botaoExcluir = document.createElement("button");

&#x20;               botaoExcluir.type = "button";

&#x20;               botaoExcluir.className = "perigo";

&#x20;               botaoExcluir.textContent = "Excluir";

&#x20;               botaoExcluir.addEventListener("click", () => excluirTreino(treino.id));



&#x20;               celulaAcoes.append(botaoEditar, botaoExcluir);

&#x20;               linha.appendChild(celulaAcoes);

&#x20;               corpoTabela.appendChild(linha);

&#x20;           });

&#x20;       }



&#x20;       async function listarTreinos() {

&#x20;           try {

&#x20;               const resposta = await chamarApi(API\_TREINO);

&#x20;               treinos = Array.isArray(resposta.dados) ? resposta.dados : \[];

&#x20;               totalTreinos.textContent = treinos.length;

&#x20;               renderizarTabela();

&#x20;           } catch (erro) {

&#x20;               treinos = \[];

&#x20;               totalTreinos.textContent = "0";

&#x20;               renderizarTabela();

&#x20;           }

&#x20;       }



&#x20;       function dadosFormulario(formulario) {

&#x20;           const dados = Object.fromEntries(new FormData(formulario).entries());

&#x20;           return {

&#x20;               id: dados.id.trim(),

&#x20;               nome: dados.nome.trim(),

&#x20;               descricao: dados.descricao.trim(),

&#x20;               "execução": dados\["execução"].trim(),

&#x20;           };

&#x20;       }



&#x20;       function validarTreino(dados) {

&#x20;           return dados.id \&\& dados.nome \&\& dados.descricao \&\& dados\["execução"];

&#x20;       }



&#x20;       formCadastro.addEventListener("submit", async (evento) => {

&#x20;           evento.preventDefault();

&#x20;           const dados = dadosFormulario(formCadastro);



&#x20;           if (!validarTreino(dados)) {

&#x20;               mostrarMensagem("retorno de erros: preencha todos os campos obrigatorios", "erro");

&#x20;               return;

&#x20;           }



&#x20;           try {

&#x20;               const resposta = await chamarApi(API\_TREINO, {

&#x20;                   method: "POST",

&#x20;                   headers: { "Content-Type": "application/json" },

&#x20;                   body: JSON.stringify(dados),

&#x20;               });

&#x20;               formCadastro.reset();

&#x20;               mostrarMensagem(resposta.mensagem || "Cadastrado com sucesso");

&#x20;               await listarTreinos();

&#x20;           } catch (erro) {

&#x20;               // A mensagem ja foi exibida por chamarApi para evitar tela em branco.

&#x20;           }

&#x20;       });



&#x20;       function abrirEdicao(treino) {

&#x20;           treinoEditando = { ...treino };

&#x20;           formEdicao.id.value = treino.id || "";

&#x20;           formEdicao.nome.value = treino.nome || "";

&#x20;           formEdicao.descricao.value = treino.descricao || "";

&#x20;           formEdicao\["execução"].value = treino\["execução"] || "";

&#x20;           modalEdicao.classList.add("aberto");

&#x20;           modalEdicao.setAttribute("aria-hidden", "false");

&#x20;       }



&#x20;       function fecharEdicao() {

&#x20;           modalEdicao.classList.remove("aberto");

&#x20;           modalEdicao.setAttribute("aria-hidden", "true");

&#x20;           treinoEditando = null;

&#x20;       }



&#x20;       formEdicao.addEventListener("submit", async (evento) => {

&#x20;           evento.preventDefault();

&#x20;           const dados = { ...treinoEditando, ...dadosFormulario(formEdicao) };



&#x20;           if (!validarTreino(dados)) {

&#x20;               mostrarMensagem("retorno de erros: preencha todos os campos obrigatorios", "erro");

&#x20;               return;

&#x20;           }



&#x20;           try {

&#x20;               const resposta = await chamarApi(`${API\_TREINO}/${encodeURIComponent(dados.id)}`, {

&#x20;                   method: "PUT",

&#x20;                   headers: { "Content-Type": "application/json" },

&#x20;                   body: JSON.stringify(dados),

&#x20;               });

&#x20;               fecharEdicao();

&#x20;               mostrarMensagem(resposta.mensagem || "Show ! deu certo");

&#x20;               await listarTreinos();

&#x20;           } catch (erro) {

&#x20;               // A mensagem ja foi exibida por chamarApi para evitar tela em branco.

&#x20;           }

&#x20;       });



&#x20;       async function excluirTreino(id) {

&#x20;           if (!confirm(`Excluir o exercicio "${id}"?`)) {

&#x20;               return;

&#x20;           }



&#x20;           try {

&#x20;               const resposta = await chamarApi(`${API\_TREINO}/${encodeURIComponent(id)}`, {

&#x20;                   method: "DELETE",

&#x20;               });

&#x20;               mostrarMensagem(resposta.mensagem || "Show ! deu certo");

&#x20;               await listarTreinos();

&#x20;           } catch (erro) {

&#x20;               // A mensagem ja foi exibida por chamarApi para evitar tela em branco.

&#x20;           }

&#x20;       }



&#x20;       fecharModal.addEventListener("click", fecharEdicao);

&#x20;       modalEdicao.addEventListener("click", (evento) => {

&#x20;           if (evento.target === modalEdicao) {

&#x20;               fecharEdicao();

&#x20;           }

&#x20;       });



&#x20;       listarTreinos();

&#x20;   </script>

</body>

</html>



## 

## Etapa 7 — Criar e usar uma skill |



Criado a pasta ".opencode"

Dentro da pasta ".opencode" criado a pasta "command"

Dentro da pasta "command" criado o arquivo "campo-novo"









\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\# Adicionar um campo novo



Quando eu pedir para adicionar um campo novo no \[treino],

faça sempre nesta ordem, sem pular nenhum passo:



1\. Adicione o campo nos dados de exemplo que já estão na lista

2\. Aceite o campo no cadastro e na atualização

3\. o campo é obrigatório, recuse com erro 400 quando faltar

4\. Adicione a coluna do campo na tabela da tela

5\. Adicione o campo no formulário de cadastro e no de edição

6\. No final, me diga em uma frase o que mudou e como eu testo





Criado o campo "média\_caloria\_gasta"





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_



## Etapa 8 — Desafio extra |



###### Rota de busca

###### Peça ao OpenCode uma rota que filtra por um campo. Exemplo:

###### `GET /filmes/genero/<genero>` retorna só os filmes daquele gênero.

###### \*\*Exija que ele siga o AGENTS.md\*\* (status code, formato de erro).



"Crie uma rota de busca por gêneros , dividindo cada parte do exercícios por parte do corpo, considere as regras do "AGENTE.MD"."



Criado o campo "gênero"





\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

















