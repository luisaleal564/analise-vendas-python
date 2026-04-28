import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

df = pd.read_csv("vendas.csv")

df["faturamento"] = df["quantidade"] * df["preco"]

total = df["faturamento"].sum()
print(f"💰 Faturamento total: R${total}")

mais_vendido = df.groupby("produto")["quantidade"].sum()
print("\n📦 Produtos mais vendidos:")
print(mais_vendido)

faturamento_produto = df.groupby("produto")["faturamento"].sum().sort_values(ascending=False)

# Cores: destaque para o maior valor
cores = ["#2ecc71" if i == 0 else "#3498db" for i in range(len(faturamento_produto))]

ax = faturamento_produto.plot(kind="bar", color=cores, edgecolor="black")

# Adicionar valores no topo das barras
for i, v in enumerate(faturamento_produto):
    ax.text(i, v + max(faturamento_produto)*0.02, f"R${v:,.0f}", ha="center", va="bottom", fontweight="bold")

plt.title("Faturamento por Produto", fontsize=14, fontweight="bold", pad=20)
plt.xlabel("Produto", fontsize=12)
plt.ylabel("Faturamento", fontsize=12)

# Formatar eixo Y como moeda
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x:,.0f}"))

# Rotacionar rótulos X para melhor legibilidade
plt.xticks(rotation=0)

# Ajustar layout para não cortar elementos
plt.tight_layout()

# Salvar ANTES de mostrar
plt.savefig("grafico_vendas.png", dpi=150, bbox_inches="tight")
print("📊 Gráfico salvo como grafico_vendas.png")

plt.show()

print("\n📊 INSIGHTS:")
produto_top = faturamento_produto.idxmax()
valor_top = faturamento_produto.max()
print(f"O produto que mais faturou foi {produto_top} com R${valor_top}")

