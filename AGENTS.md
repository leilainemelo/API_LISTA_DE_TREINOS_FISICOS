Esse projeto é uma lista de exercicios para os usuarios que não tem uma rotina aplicada de treinos ,mas gostaria de movimentar o corpo e não sabe por onde começar, os treinos são feitos com o peso do corpo e gratuito, possibilitanto que seja feito em casa ou na rua.

A chamada inicial sera "Treino"

A listas do Treino (id) :

agachamento
agachamento_com_salto
agachamento_sumo
avanço
burpee
corda_1000_saltos
corda_15_minutos
correr_10km
correr_5km
correr_caminhar
corrida_1_hora
corrida_30_minutos
flexão
meditar
polichinelo
prancha
saltos
stiff
supino
triceps
yoga


*Regras código* : 
O código deve ser comentado em portugues 
Tudo em um arquivo só app.py
Python com flask
O sistema nunca pode travar, aponte os erros sempre com uma mensagem "*retorno de erros*"


*Rotas projeto* :

Treino 
id: agachamento, agachamento_com_salto, agachamento_sumo , avanço , burpee , corda_1000_saltos , corda_15_minutos , correr_10km , correr_5km , correr_caminhar , corrrida_1_hora , corrida_30_minutos , flexão , meditar , polichinelo , prancha , saltos , stiff , supino , triceps , yoga



GET    /treino → lista todos 

GET    /treino/<id>   → busca um 

POST   /treino       → cadastra

PUT    /treino/<id>   → atualiza

DELETE /treino/<id>   → remove


*Retorno de erros* :

Use sempre o código de resposta certo:
   - deu certo ............ Show ! deu certo
   - cadastrou ............ Cadastrado com sucesso
   - não existe ........... Ops ! exercicio não encontrado


  
