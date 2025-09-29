import requests

def buscar_bairro(cep):
    try:
        cep = ''.join(filter(str.isdigit, cep))

        if len(cep) != 8:
            return "CEP inválido! Certifique-se de digitar somente válidosda131 8 números."

        url = f"https://viacep.com.br/ws/{cep}/json/"
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()

            if "erro" in dados:
                return " CEP não encontrado. Tente outro."

            logradouro = dados.get("logradouro", "Não informado")
            bairro = dados.get("bairro", "Não informado")
            cidade = dados.get("localidade", "Não informado")
            estado = dados.get("uf", "Não informado")

            return (f" Resultado da busca:\n"
                    f"CEP: {cep}\n"
                    f"Logradouro: {logradouro}\n"
                    f"Bairro: {bairro}\n"
                    f"Cidade: {cidade}\n"
                    f"Estado: {estado}")
        else:
            return "Erro ao buscar o CEP. Tente novamente com outro CEP."
    except Exception as e:
        return f"Erro inesperado: {str(e)}"

# Programa principal
print(" Bot de Busca por CEP ")
print("Digite um CEP para buscar informações.")
print("Digite 'sair' para encerrar.\n")

while True:
    cep_input = input("Digite o CEP: ").strip()

    if cep_input.lower() == "sair":
        print("Bot: Até mais")
        break

    resposta = buscar_bairro(cep_input)
    print("Bot:", resposta)
    print()
