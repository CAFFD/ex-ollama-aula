import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:0.5b"

def agente_buscador(tema):
    url = "https://pt.wikipedia.org/w/api.php"

    parametros = {
        'action' : 'query',
        'list' : 'search',
        'srsearch' : tema,
        'format' : 'json',
        'utf8' : 1,
        'srlimit' : 5 # limite de respostas
    }

    headers = {
        'User-Agent': "AgenteAula/1.0 (marco.gusmao@unifio.edu.br)"
    } # wiki barra quem não tem headers

    resposta = requests.get(
        url,
        params=parametros,
        headers=headers,
        timeout=10
    )

    resposta.raise_for_status()

    dados = resposta.json()

    resultados = []

    for item in dados['query']['search']:
        trecho = item['snippet']

        trecho = trecho.replace(
            '<span class="searchmatch">',
            ""
        )
        trecho = trecho.replace(
            "</span>",
            ""
        )

        resultados.append({
            'titulo' : item['titulo'],
            'trecho' : trecho,
            'link' : f"https://pt.wikipedia.org/wiki/{item['title'].replace(' ', '_')}"
        })
    
    return resultados

def chamar_ollama(prompt):
    resposta = requests.post(
        OLLAMA_URL,
        json={
            'model' : MODEL,
            'prompt' : prompt,
            'stream' : False
        },
        timeout=120
    )

    resposta.raise_for_status()

    dados = resposta.json()

    return dados['response']
    
    #print(agente_buscador('Copa do Mundo de Futebol'))
teste = """
Aja como um especialista muito bacana de Ciencias da Computaria

Tarefa:
Defina vetores em estruturas de dados
"""

print(chamar_ollama(teste))