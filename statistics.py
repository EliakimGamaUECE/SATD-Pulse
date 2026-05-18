import pandas as pd

arquivo = "dataset_SATD_Pulse.csv"

df = pd.read_csv(arquivo)
df.columns = df.columns.str.strip()

total_geral = len(df)

print("=" * 70)
print("ESTATÍSTICAS GERAIS")
print("=" * 70)

print(f"Total geral de dados: {total_geral}")

# ============================================================
# Quantidade e porcentagem por dataset
# ============================================================

por_dataset = df["dataset"].value_counts().reset_index()
por_dataset.columns = ["dataset", "quantidade"]
por_dataset["porcentagem_total"] = (
    por_dataset["quantidade"] / total_geral * 100
).round(2)

print("\n" + "=" * 70)
print("QUANTIDADE E PORCENTAGEM POR DATASET")
print("=" * 70)
print(por_dataset.to_string(index=False))


# ============================================================
# Quantidade e porcentagem por projeto
# ============================================================

por_projeto = df["repo_name"].value_counts().reset_index()
por_projeto.columns = ["repo_name", "quantidade"]
por_projeto["porcentagem_total"] = (
    por_projeto["quantidade"] / total_geral * 100
).round(2)

print("\n" + "=" * 70)
print("QUANTIDADE E PORCENTAGEM POR PROJETO")
print("=" * 70)
print(por_projeto.to_string(index=False))


# ============================================================
# Quantidade e porcentagem por label
# ============================================================

por_label = df["label"].value_counts().reset_index()
por_label.columns = ["label", "quantidade"]
por_label["porcentagem_total"] = (
    por_label["quantidade"] / total_geral * 100
).round(2)

print("\n" + "=" * 70)
print("QUANTIDADE E PORCENTAGEM POR LABEL")
print("=" * 70)
print(por_label.to_string(index=False))


# ============================================================
# Labels por projeto
# porcentagem_total: em relação ao dataset inteiro
# porcentagem_dentro_projeto: em relação ao total daquele projeto
# ============================================================

labels_por_projeto = (
    df.groupby(["repo_name", "label"])
    .size()
    .reset_index(name="quantidade")
)

labels_por_projeto["total_projeto"] = (
    labels_por_projeto.groupby("repo_name")["quantidade"].transform("sum")
)

labels_por_projeto["porcentagem_total"] = (
    labels_por_projeto["quantidade"] / total_geral * 100
).round(2)

labels_por_projeto["porcentagem_dentro_projeto"] = (
    labels_por_projeto["quantidade"] / labels_por_projeto["total_projeto"] * 100
).round(2)

labels_por_projeto = labels_por_projeto.sort_values(
    by=["repo_name", "quantidade"],
    ascending=[True, False]
)

print("\n" + "=" * 70)
print("LABELS POR PROJETO")
print("=" * 70)
print(labels_por_projeto.to_string(index=False))


# ============================================================
# Labels por dataset
# ============================================================

labels_por_dataset = (
    df.groupby(["dataset", "label"])
    .size()
    .reset_index(name="quantidade")
)

labels_por_dataset["total_dataset"] = (
    labels_por_dataset.groupby("dataset")["quantidade"].transform("sum")
)

labels_por_dataset["porcentagem_total"] = (
    labels_por_dataset["quantidade"] / total_geral * 100
).round(2)

labels_por_dataset["porcentagem_dentro_dataset"] = (
    labels_por_dataset["quantidade"] / labels_por_dataset["total_dataset"] * 100
).round(2)

labels_por_dataset = labels_por_dataset.sort_values(
    by=["dataset", "quantidade"],
    ascending=[True, False]
)

print("\n" + "=" * 70)
print("LABELS POR DATASET")
print("=" * 70)
print(labels_por_dataset.to_string(index=False))


# ============================================================
# Dataset + projeto + label
# ============================================================

dataset_projeto_label = (
    df.groupby(["dataset", "repo_name", "label"])
    .size()
    .reset_index(name="quantidade")
)

dataset_projeto_label["total_projeto"] = (
    dataset_projeto_label.groupby("repo_name")["quantidade"].transform("sum")
)

dataset_projeto_label["total_dataset"] = (
    dataset_projeto_label.groupby("dataset")["quantidade"].transform("sum")
)

dataset_projeto_label["porcentagem_total"] = (
    dataset_projeto_label["quantidade"] / total_geral * 100
).round(2)

dataset_projeto_label["porcentagem_dentro_projeto"] = (
    dataset_projeto_label["quantidade"] / dataset_projeto_label["total_projeto"] * 100
).round(2)

dataset_projeto_label["porcentagem_dentro_dataset"] = (
    dataset_projeto_label["quantidade"] / dataset_projeto_label["total_dataset"] * 100
).round(2)

dataset_projeto_label = dataset_projeto_label.sort_values(
    by=["dataset", "repo_name", "quantidade"],
    ascending=[True, True, False]
)

print("\n" + "=" * 70)
print("DATASET + PROJETO + LABEL")
print("=" * 70)
print(dataset_projeto_label.to_string(index=False))