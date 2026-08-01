# 🏋️‍♀️ Projeto Individual — API Fullstack com OpenCode

**Curso:** Programação em IA Generativa — SENAI  
**Aluno:** Leilaine  

---

## 💡 Descrição do Projeto

O projeto consiste em uma **API Fullstack** para gerenciamento de **treinos físicos gratuitos**, que podem ser realizados em casa ou ao ar livre, utilizando apenas o peso do corpo.  
A aplicação foi desenvolvida com **Flask**, **HTML**, **CSS** e **JavaScript puro**, e inclui um **frontend responsivo** e um **backend CRUD** completo.

---

## 🧱 Estrutura de Dados

Cada treino possui os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|------------|
| `id` | string | Identificador único do exercício |
| `nome` | string | Nome do exercício |
| `descricao` | string | Objetivo e benefícios do treino |
| `execucao` | string | Instruções de execução |
| `genero`| string | parte do corpo a ser trabalhada|

---

## 🏋️‍♂️ Lista de Treinos

- Agachamento  
- Agachamento_com_salto  
- Agachamento_sumo  
- Avanço  
- Burpee  
- Corda_1000_saltos  
- Corda_15_minutos  
- Correr_10km  
- Correr_5km  
- Correr_caminhar  
- Corrida_1_hora  
- Corrida_30_minutos  
- Flexão  
- Meditar  
- Polichinelo  
- Prancha  
- Saltos  
- Stiff  
- Supino  
- Tríceps  
- Yoga  

---

## 🔗 Rotas REST

| Método | Rota | Descrição |
|---------|------|------------|
| `GET` | `/treino` | Lista todos os treinos |
| `GET` | `/treino/<id>` | Busca um treino específico |
| `POST` | `/treino` | Cadastra um novo treino |
| `PUT` | `/treino/<id>` | Atualiza um treino existente |
| `DELETE` | `/treino/<id>` | Remove um treino |

---

## 🖥️ Frontend com OpenCode

O frontend foi criado com auxílio da IA **Cowboy**, utilizando o seguinte prompt:

> “Você é um desenvolvedor full-stack que trabalha com Flask, HTML, CSS e JavaScript puro. Sua tarefa é criar uma página web responsiva e visualmente atrativa para gerenciamento de exercícios físicos.”

### 🎯 Objetivo
Construir uma interface web completa que consuma a API Flask de **treino**, permitindo operações CRUD com uma experiência visual moderna e motivadora.

### ⚙️ Requisitos Técnicos
- HTML, CSS e JavaScript puro (sem frameworks)  
- Servido pelo Flask na rota `/`  
- Templates localizados em `/templates`  
- Funcional em `http://localhost:5000`  
- Tabela com todos os treinos e botões de **Editar** e **Excluir**  
- Tratamento de erros e mensagens visuais  

### 🎨 Design Visual
- Fundo com imagens relacionadas a exercícios físicos  
- Banner contínuo com a frase:  
  **“Saúde é o que interessa, o resto não tem pressa”**  
- Layout limpo, moderno e motivacional  

### 🧩 Funcionalidades
- Formulário para cadastrar novo exercício  
- Tabela dinâmica com listagem dos treinos  
- Botões de edição inline e exclusão com confirmação  
- Validação de campos obrigatórios  
- Feedback visual (loading, sucesso, erro)  

---

## 🚀 Integração com Flask

O frontend consome os endpoints da API Flask (`GET`, `POST`, `PUT`, `DELETE`) e exibe os dados em tempo real.  
Todos os retornos são tratados em formato **JSON**, com mensagens de sucesso ou erro exibidas diretamente na interface.

---

