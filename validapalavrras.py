import csv

def carregar_lista(caminho_arquivo):
    with open(caminho_arquivo, mode='r', encoding='cp1252') as f:
        reader = csv.reader(f, delimiter=';')
        try:
            return {linha[0].strip().lower() for linha in reader if linha}
        except UnicodeDecodeError:
            # Caso o arquivo seja salvo em outro formato por acidente
            print("Erro de codificação detectado. Tente salvar o CSV como UTF-8.")
            return set()

def analisar_texto(texto_usuario, lista_pejorativa):
    palavras_texto = texto_usuario.lower().split()
    
    # Filtra apenas o que existe na lista negra
    encontradas = [p for p in palavras_texto if p in lista_pejorativa]
    
    return encontradas

def executar():
    # 1. Carregar os dados
    try:
        lista_negra = carregar_lista('palavras_proibidas.csv')
    except FileNotFoundError:
        print("Erro: Arquivo 'palavras.csv' não encontrado.")
        return

    # 2. Receber input
    texto = input("Digite o texto para análise: ")

    # 3. Analisar
    resultado = analisar_texto(texto, lista_negra)

    # 4. Output
    print("\n--- Resultado da Análise ---")
    if resultado:
        print(f"Palavras detectadas: {', '.join(set(resultado))}")
        print(f"Total de ocorrências: {len(resultado)}")
    else:
        print("Nenhuma palavra pejorativa encontrada.")

if __name__ == "__main__":
    executar()
