try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]
cores = ['#ff9999','#66b3ff','#99ff99']
explode = (0.05, 0, 0)

plt.pie(valores, 
        labels=categorias, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=cores,
        explode=explode,
        shadow=True,
        wedgeprops = {"edgecolor":"black", 'linewidth': 1, 'antialiased': True})

plt.title('Proporção do Valor Total de Estoque por Categoria')

plt.axis('equal')
plt.show()