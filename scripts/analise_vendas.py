import pandas as pd

# 1. Carrega a tabela de vendas
df = pd.read_csv("data/sales_data.csv")

# 2. Extrai o ano-mes (ex: 2026-01) a partir da coluna date
df["year_month"] = pd.to_datetime(df["date"]).dt.to_period("M").astype(str)

# 3. Cria as metricas financeiras por linha
df["revenue"] = df["quantity"] * df["unit_price"]
df["total_cost"] = df["quantity"] * df["unit_cost"]
df["profit"] = df["revenue"] - df["total_cost"]
df["margin_pct"] = (df["profit"] / df["revenue"]) * 100

# 4. Resumo por tipo de servico
resumo_servico = (
    df.groupby("service", as_index=False)
    .agg(
        total_quantity=("quantity", "sum"),
        total_revenue=("revenue", "sum"),
        total_cost=("total_cost", "sum"),
        total_profit=("profit", "sum"),
    )
)
resumo_servico["margin_pct"] = (
    resumo_servico["total_profit"] / resumo_servico["total_revenue"]
) * 100

# 5. Resumo por mes
resumo_mes = (
    df.groupby("year_month", as_index=False)
    .agg(
        total_quantity=("quantity", "sum"),
        total_revenue=("revenue", "sum"),
        total_profit=("profit", "sum"),
    )
)

print("=== RESUMO POR SERVICO ===")
print(resumo_servico.round(2).to_string(index=False))

print("\n=== RESUMO POR MES ===")
print(resumo_mes.round(2).to_string(index=False))
