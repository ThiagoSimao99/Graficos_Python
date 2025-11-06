try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidade = [50, 75, 30, 60]

plt.bar(produtos, quantidade, color=['skyblue', 'lightcoral', 'lightgreen', 'gold'])

plt.title("Estoque Atual por Categoria de Produto")
plt.xlabel("Categorias de Produto")
plt.ylabel("Quantidade em Estoque")

plt.xticks(rotation=45, ha='right')

plt.tight_layout()

plt.show()