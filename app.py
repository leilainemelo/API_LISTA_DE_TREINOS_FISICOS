# Importa os recursos principais do Flask para criar a API, responder em JSON e renderizar HTML.
from flask import Flask, jsonify, render_template_string, request


# Cria a aplicacao Flask em um unico arquivo, conforme a regra do projeto.
app = Flask(__name__)


# Libera o acesso do frontend quando o index.html for aberto pelo navegador ou Live Server.
@app.after_request
def liberar_frontend(resposta):
    resposta.headers["Access-Control-Allow-Origin"] = "*"
    resposta.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    return resposta


# Define a porta e os links locais usados para acessar o frontend e a API.
PORTA = 5000
LINK_FRONTEND = f"http://localhost:{PORTA}/"
LINK_API = f"http://localhost:{PORTA}"
# http://localhost:5000/


# Guarda os treinos em memoria para deixar o exemplo simples e gratuito.
treinos = {
    "agachamento": {
        "id": "agachamento",
        "nome": "Agachamento",
        "descricao": "Exercicio para pernas e gluteos usando apenas o peso do corpo.",
        "execução": "agache e levante repetidas vezes",    
        "média_caloria_gasta": 80,
        "genero": "pernas",
    },
    "agachamento_com_salto": {
        "id": "agachamento_com_salto",
        "nome": "Agachamento com salto",
        "descricao": "Agachamento com impulso para aumentar o gasto de energia.",
        "execução": "agache e salte repetidas vezes",
        "média_caloria_gasta": 120,
        "genero": "pernas",
    },
    "agachamento_sumo": {
        "id": "agachamento_sumo",
        "nome": "Agachamento sumo",
        "descricao": "Variacao do agachamento com pernas mais afastadas.",
        "execução": "afaste as pernas e agache",
        "média_caloria_gasta": 75,
        "genero": "pernas",
    },
    "avanço": {
        "id": "avanço",
        "nome": "Avanco",
        "descricao": "Passada alternada para fortalecer pernas e equilibrio.",
        "execução": "passadas alternadas",
        "média_caloria_gasta": 85,
        "genero": "pernas",
    },
    "burpee": {
        "id": "burpee",
        "nome": "Burpee",
        "descricao": "Exercicio completo que combina agachamento, prancha e salto.",
        "execução":"agache, faça prancha e salte",
        "média_caloria_gasta": 150,
        "genero": "corpo_todo",
    },
    "corda_1000_saltos": {
        "id": "corda_1000_saltos",
        "nome": "Corda 1000 saltos",
        "descricao": "Treino de cardio com meta de mil saltos de corda.",
        "execução": "pule a corda",
        "média_caloria_gasta": 140,
        "genero": "cardio",
    },
    "corda_15_minutos": {
        "id": "corda_15_minutos",
        "nome": "Corda 15 minutos",
        "descricao": "Treino continuo de corda por quinze minutos.",
        "execução": "pule a corda por 15 minutos",
        "média_caloria_gasta": 180,
        "genero": "cardio",
    },
    "correr_10km": {
        "id": "correr_10km",
        "nome": "Correr 10km",
        "descricao": "Corrida de dez quilometros para resistencia.",
        "execução": "corra por 10 km, no seu tempo e ritmo",
        "média_caloria_gasta": 700,
        "genero": "cardio",
    },
    "correr_5km": {
        "id": "correr_5km",
        "nome": "Correr 5km",
        "descricao": "Corrida de cinco quilometros para condicionamento.",
        "execução": "corra 5 km no seu tempo e ritmo",
        "média_caloria_gasta": 350,
        "genero": "cardio",
    },
    "correr_caminhar": {
        "id": "correr_caminhar",
        "nome": "Correr e caminhar",
        "descricao": "Alternancia entre corrida leve e caminhada.",
        "execução": "corra e caminhe",
        "média_caloria_gasta": 220,
        "genero": "cardio",
    },
    "corrida_1_hora": {
        "id": "corrida_1_hora",
        "nome": "Corrida 1 hora",
        "descricao": "Corrida em ritmo confortavel durante uma hora.",
        "execução": "corra por 1 hora",
        "média_caloria_gasta": 600,
        "genero": "cardio",
    },
    "corrida_30_minutos": {
        "id": "corrida_30_minutos",
        "nome": "Corrida 30 minutos",
        "descricao": "Corrida em ritmo leve ou moderado por trinta minutos.",
        "execução":"corra por 30 minutos",
        "média_caloria_gasta": 300,
        "genero": "cardio",
    },
    "flexão": {
        "id": "flexão",
        "nome": "Flexao",
        "descricao": "Exercicio para peito, ombros e triceps com o peso do corpo.",
        "execução": "Flexione os cotovelos lentamente, levando o peito em direção ao chão",
        "média_caloria_gasta": 60,
        "genero": "peito",
    },
    "meditar": {
        "id": "meditar",
        "nome": "Meditar",
        "descricao": "Pratica de respiracao e foco para relaxamento.",
        "execução": "Atenção plena na respiração ou nos sons, sem julgamento",
        "média_caloria_gasta": 20,
        "genero": "mente_corpo",
    },
    "polichinelo": {
        "id": "polichinelo",
        "nome": "Polichinelo",
        "descricao": "Exercicio aerobico simples para aquecimento.",
        "execução": "Salte levemente, afastando os pés lateralmente. Ao mesmo tempo, eleve os braços até ficarem acima da cabeça",
        "média_caloria_gasta": 110,
        "genero": "cardio",
    },
    "prancha": {
        "id": "prancha",
        "nome": "Prancha",
        "descricao": "Exercicio isometrico para fortalecer o abdomen.",
        "execução": "Mantenha o corpo reto, formando uma linha dos ombros até os calcanhares",
        "média_caloria_gasta": 40,
        "genero": "abdomen",
    },
    "saltos": {
        "id": "saltos",
        "nome": "Saltos",
        "descricao": "Sequencia de saltos para explosao e condicionamento.",
        "execução": "salte e flexione os joelhos ao tocar o chão para absorver o impacto",
        "média_caloria_gasta": 120,
        "genero": "pernas",
    },
    "stiff": {
        "id": "stiff",
        "nome": "Stiff",
        "descricao": "Movimento para posterior de coxa e gluteos.",
        "execução" : "Incline o tronco para frente, levando o peso em direção ao chão. Mantenha a coluna reta e o abdômen contraído. O quadril deve ser projetado para trás, como se fosse sentar",
        "média_caloria_gasta": 70,
        "genero": "pernas",
    },
    "supino": {
        "id": "supino",
        "nome": "Supino",
        "descricao": "Exercicio de empurrar adaptavel para treino em casa.",
        "execução": "Inspire e desça a barra, pode ser utilizado um cabo de vassoura, lentamente até a altura do peito",
        "média_caloria_gasta": 60,
        "genero": "peito",


    },
    "triceps": {
        "id": "triceps",
        "nome": "Triceps",
        "descricao": "Exercicio para fortalecer a parte de tras dos bracos.",
        "execução": "Sente-se ou fique em pé, segurando o halter ou barra adaptável com ambas as mãos. Eleve o peso acima da cabeça, braços estendidos. Cotovelos próximos à cabeça, sem abrir lateralmente.",
        "média_caloria_gasta": 50,
        "genero": "bracos",
    },
    "yoga": {
        "id": "yoga",
        "nome": "Yoga",
        "descricao": "Sequencia de mobilidade, respiracao e alongamento.",
        "execução" : "A execução de yoga não é um único movimento, mas sim a prática de posturas (ásanas), respiração (pranayama) e concentração. O objetivo é alinhar corpo e mente, promovendo força, flexibilidade e calma interior. Sugerimos a pratica com algum video do youtube",
        "média_caloria_gasta": 120,
        "genero": "mente_corpo",
    },
}


# Monta um retorno padrao para erros e evita respostas quebradas.
def retorno_erro(mensagem, status_code):
    return jsonify({"retorno de erros": mensagem}), status_code


# Monta um retorno padrao para sucesso com dados opcionais.
def retorno_sucesso(mensagem, dados=None, status_code=200):
    resposta = {"mensagem": mensagem}

    if dados is not None:
        resposta["dados"] = dados

    return jsonify(resposta), status_code


# Corrige pequenas divergencias de escrita dos ids definidos no enunciado.
def normalizar_id(treino_id):
    if treino_id == "corrrida_1_hora":
        return "corrida_1_hora"

    return treino_id


# Le o corpo JSON de forma segura para a API nao travar com entrada invalida.
def pegar_json():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return None

    return dados


# Normaliza o genero para facilitar a busca por parte do corpo.
def normalizar_genero(genero):
    return genero.strip().lower().replace(" ", "_").replace("-", "_")


# Agrupa os treinos pelo genero definido como parte do corpo trabalhada.
def agrupar_treinos_por_genero():
    generos = {}

    for treino in treinos.values():
        genero = treino.get("genero", "geral")
        generos.setdefault(genero, []).append(treino)

    return generos


# HTML do frontend mantido no app.py para seguir a regra de arquivo unico do projeto.
FRONTEND_HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Treino - Exercicios</title>
    <style>
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100vh;
            color: #102018;
            font-family: Arial, Helvetica, sans-serif;
            background: linear-gradient(135deg, #071f18, #163b63);
        }
        header {
            padding: 34px 18px;
            color: white;
            text-align: center;
            background: radial-gradient(circle at top left, rgba(56, 217, 121, 0.35), transparent 34%);
        }
        header h1 {
            margin: 0;
            font-size: clamp(2.4rem, 8vw, 5rem);
        }
        header p {
            max-width: 760px;
            margin: 12px auto 0;
            line-height: 1.6;
        }
        main {
            width: min(1180px, calc(100% - 28px));
            margin: 0 auto;
            padding: 24px 0 46px;
        }
        .painel {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            margin-bottom: 18px;
        }
        .cartao {
            border: 1px solid rgba(255, 255, 255, 0.35);
            border-radius: 22px;
            background: rgba(255, 255, 255, 0.92);
            box-shadow: 0 18px 42px rgba(0, 0, 0, 0.22);
        }
        .info {
            padding: 18px;
        }
        .info strong {
            display: block;
            color: #0b6b3b;
            font-size: 2rem;
        }
        .link-frontend {
            display: block;
            color: #102018;
            font-weight: 800;
            word-break: break-all;
        }
        .mensagem {
            display: none;
            margin-bottom: 18px;
            padding: 14px 16px;
            border-radius: 16px;
            font-weight: 700;
        }
        .mensagem.visivel { display: block; }
        .mensagem.erro { color: #9f1239; background: #ffe4e6; }
        .mensagem.sucesso { color: #065f46; background: #d1fae5; }
        .layout {
            display: grid;
            grid-template-columns: 340px 1fr;
            gap: 18px;
        }
        form, .lista {
            padding: 20px;
        }
        h2 { margin: 0 0 16px; color: #14213d; }
        label {
            display: block;
            margin-bottom: 12px;
            font-weight: 700;
        }
        input, textarea {
            width: 100%;
            margin-top: 6px;
            border: 2px solid #d9eadf;
            border-radius: 12px;
            padding: 11px;
            font: inherit;
        }
        textarea { min-height: 82px; resize: vertical; }
        button {
            border: 0;
            border-radius: 999px;
            padding: 10px 14px;
            color: white;
            background: #0b6b3b;
            font-weight: 800;
            cursor: pointer;
        }
        button.perigo { background: #b91c1c; }
        button.secundario { color: #14213d; background: #dff8e9; }
        .botoes { display: flex; flex-wrap: wrap; gap: 8px; }
        .grade {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(245px, 1fr));
            gap: 14px;
        }
        .exercicio {
            padding: 16px;
        }
        .exercicio h3 {
            margin: 0 0 8px;
            color: #0b6b3b;
        }
        .exercicio p { margin: 8px 0; line-height: 1.45; }
        .tag {
            display: inline-block;
            margin: 4px 6px 4px 0;
            border-radius: 999px;
            padding: 5px 9px;
            color: #14213d;
            background: #dff8e9;
            font-size: 0.85rem;
            font-weight: 800;
        }
        @media (max-width: 850px) {
            .painel, .layout { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <header>
        <h1>Treino</h1>
        <p>Lista gratuita de exercicios com peso do corpo para fazer em casa, na rua ou onde voce preferir se movimentar.</p>
    </header>

    <main>
        <section class="painel">
            <div class="cartao info">
                <span>Exercicios cadastrados</span>
                <strong id="totalTreinos">0</strong>
            </div>
            <div class="cartao info">
                <span>Frontend</span>
                <a class="link-frontend" href="{{ link_frontend }}">{{ link_frontend }}</a>
            </div>
            <div class="cartao info">
                <span>API</span>
                <a class="link-frontend" href="/treino">{{ link_api }}/treino</a>
            </div>
        </section>

        <div id="mensagem" class="mensagem" role="alert"></div>

        <section class="layout">
            <form id="formCadastro" class="cartao">
                <h2>Novo exercicio</h2>
                <label>ID
                    <input name="id" placeholder="ex: abdominal" required>
                </label>
                <label>Nome
                    <input name="nome" placeholder="Nome do exercicio" required>
                </label>
                <label>Descricao
                    <textarea name="descricao" placeholder="Objetivo do treino" required></textarea>
                </label>
                <label>Execucao
                    <textarea name="execução" placeholder="Como executar" required></textarea>
                </label>
                <label>Genero
                    <input name="genero" placeholder="ex: abdomen">
                </label>
                <div class="botoes">
                    <button type="submit">Cadastrar</button>
                    <button type="reset" class="secundario">Limpar</button>
                </div>
            </form>

            <section class="cartao lista">
                <h2>Todos os exercicios</h2>
                <div id="gradeTreinos" class="grade"></div>
            </section>
        </section>
    </main>

    <script>
        const API_TREINO = "/treino";
        const mensagem = document.getElementById("mensagem");
        const totalTreinos = document.getElementById("totalTreinos");
        const gradeTreinos = document.getElementById("gradeTreinos");
        const formCadastro = document.getElementById("formCadastro");

        function mostrarMensagem(texto, tipo = "sucesso") {
            mensagem.textContent = texto || "retorno de erros";
            mensagem.className = `mensagem visivel ${tipo}`;
        }

        function textoErro(dados, resposta) {
            if (dados && dados["retorno de erros"]) return dados["retorno de erros"];
            if (dados && dados.mensagem) return dados.mensagem;
            return `retorno de erros: status ${resposta.status}`;
        }

        async function chamarApi(url, opcoes = {}) {
            const resposta = await fetch(url, opcoes);
            const dados = await resposta.json().catch(() => null);

            if (!resposta.ok) {
                throw new Error(textoErro(dados, resposta));
            }

            return dados;
        }

        function renderizarTreinos(treinos) {
            totalTreinos.textContent = treinos.length;
            gradeTreinos.innerHTML = "";

            if (treinos.length === 0) {
                gradeTreinos.innerHTML = '<p>Nenhum exercicio cadastrado.</p>';
                return;
            }

            treinos.forEach((treino) => {
                const card = document.createElement("article");
                card.className = "cartao exercicio";
                card.innerHTML = `
                    <h3>${treino.nome || treino.id}</h3>
                    <span class="tag">${treino.id}</span>
                    <span class="tag">${treino.genero || "geral"}</span>
                    <p><strong>Descricao:</strong> ${treino.descricao || ""}</p>
                    <p><strong>Execucao:</strong> ${treino["execução"] || ""}</p>
                    <p><strong>Calorias:</strong> ${treino["média_caloria_gasta"] ?? 0}</p>
                    <div class="botoes">
                        <button class="perigo" type="button" data-id="${treino.id}">Excluir</button>
                    </div>
                `;
                gradeTreinos.appendChild(card);
            });
        }

        async function listarTreinos() {
            try {
                const resposta = await chamarApi(API_TREINO);
                renderizarTreinos(Array.isArray(resposta.dados) ? resposta.dados : []);
            } catch (erro) {
                renderizarTreinos([]);
                mostrarMensagem(erro.message || "retorno de erros", "erro");
            }
        }

        formCadastro.addEventListener("submit", async (evento) => {
            evento.preventDefault();
            const dados = Object.fromEntries(new FormData(formCadastro).entries());
            dados.id = dados.id.trim();
            dados.nome = dados.nome.trim();
            dados.descricao = dados.descricao.trim();
            dados["execução"] = dados["execução"].trim();
            dados.genero = dados.genero.trim() || "geral";

            try {
                const resposta = await chamarApi(API_TREINO, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(dados),
                });
                formCadastro.reset();
                mostrarMensagem(resposta.mensagem || "Cadastrado com sucesso");
                await listarTreinos();
            } catch (erro) {
                mostrarMensagem(erro.message || "retorno de erros", "erro");
            }
        });

        gradeTreinos.addEventListener("click", async (evento) => {
            const botao = evento.target.closest("button[data-id]");
            if (!botao || !confirm(`Excluir o exercicio "${botao.dataset.id}"?`)) return;

            try {
                const resposta = await chamarApi(`${API_TREINO}/${encodeURIComponent(botao.dataset.id)}`, {
                    method: "DELETE",
                });
                mostrarMensagem(resposta.mensagem || "Show ! deu certo");
                await listarTreinos();
            } catch (erro) {
                mostrarMensagem(erro.message || "retorno de erros", "erro");
            }
        });

        listarTreinos();
    </script>
</body>
</html>
"""


# Rota inicial do frontend com a chamada definida como Treino.
@app.get("/")
def inicio():
    return render_template_string(
        FRONTEND_HTML,
        link_frontend=LINK_FRONTEND,
        link_api=LINK_API,
    )


# Lista todos os treinos cadastrados.
@app.get("/treino")
def listar_treinos():
    return retorno_sucesso("Show ! deu certo", list(treinos.values()))


# Lista todos os generos separados por parte do corpo.
@app.get("/treino/generos")
def listar_generos():
    return retorno_sucesso("Show ! deu certo", agrupar_treinos_por_genero())


# Busca treinos pelo genero, usando a parte do corpo informada na URL.
@app.get("/treino/generos/<genero>")
def buscar_treinos_por_genero(genero):
    genero = normalizar_genero(genero)
    treinos_filtrados = [
        treino for treino in treinos.values() if treino.get("genero") == genero
    ]

    if not treinos_filtrados:
        return retorno_erro("Ops ! exercicio não encontrado", 404)

    return retorno_sucesso("Show ! deu certo", treinos_filtrados)


# Busca um treino pelo id informado na URL.
@app.get("/treino/<id>")
def buscar_treino(id):
    id = normalizar_id(id)
    treino = treinos.get(id)

    if treino is None:
        return retorno_erro("Ops ! exercicio não encontrado", 404)

    return retorno_sucesso("Show ! deu certo", treino)


# Cadastra um novo treino recebido pelo corpo da requisicao.
@app.post("/treino")
def cadastrar_treino():
    dados = pegar_json()

    if dados is None:
        return retorno_erro("Envie um JSON valido", 400)

    treino_id = dados.get("id")

    if not treino_id:
        return retorno_erro("Informe o id do exercicio", 400)

    if treino_id in treinos:
        return retorno_erro("Exercicio ja cadastrado", 409)

    dados["id"] = treino_id
    # Mantem o novo campo em todos os treinos cadastrados pela API.
    dados.setdefault("média_caloria_gasta", 0)
    # Quando o usuario nao informar a parte do corpo, salva como geral.
    dados.setdefault("genero", "geral")
    dados["genero"] = normalizar_genero(str(dados["genero"]))
    treinos[treino_id] = dados

    return retorno_sucesso("Cadastrado com sucesso", dados, 201)


# Atualiza um treino existente pelo id informado na URL.
@app.put("/treino/<id>")
def atualizar_treino(id):
    id = normalizar_id(id)

    if id not in treinos:
        return retorno_erro("Ops ! exercicio não encontrado", 404)

    dados = pegar_json()

    if dados is None:
        return retorno_erro("Envie um JSON valido", 400)

    dados["id"] = id

    if "genero" in dados:
        dados["genero"] = normalizar_genero(str(dados["genero"]))

    treinos[id].update(dados)

    return retorno_sucesso("Show ! deu certo", treinos[id])


# Remove um treino existente pelo id informado na URL.
@app.delete("/treino/<id>")
def remover_treino(id):
    id = normalizar_id(id)
    treino = treinos.pop(id, None)

    if treino is None:
        return retorno_erro("Ops ! exercicio não encontrado", 404)

    return retorno_sucesso("Show ! deu certo", treino)


# Retorna erro amigavel quando a rota nao existe.
@app.errorhandler(404)
def rota_nao_encontrada(erro):
    return retorno_erro("Rota nao encontrada", 404)


# Retorna erro amigavel quando o metodo HTTP nao e permitido.
@app.errorhandler(405)
def metodo_nao_permitido(erro):
    return retorno_erro("Metodo nao permitido", 405)


# Captura erros inesperados para o sistema nunca travar sem resposta JSON.
@app.errorhandler(Exception)
def erro_inesperado(erro):
    return retorno_erro("Erro inesperado no servidor", 500)


# Inicia o servidor Flask somente quando o arquivo for executado diretamente.
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORTA, debug=False)
