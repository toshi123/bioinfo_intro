from pathlib import Path
import numpy as np
import pandas as pd

def main():
    base = Path(__file__).resolve().parents[1]
    data_dir = base / "data"
    data_dir.mkdir(exist_ok=True)

    np.random.seed(42)
    n = 240
    genes = ["TP53", "BRCA1", "EGFR", "KRAS", "PTEN", "APC", "CFTR", "MYH7"]
    groups = np.random.choice(["disease", "non_disease"], size=n, p=[0.52, 0.48])
    gene_choices = np.random.choice(genes, size=n, p=[0.18, 0.13, 0.14, 0.13, 0.11, 0.10, 0.10, 0.11])
    variant_types = np.random.choice(["missense", "nonsense", "synonymous", "frameshift"], size=n, p=[0.62, 0.12, 0.18, 0.08])

    score = np.where(
        groups == "disease",
        np.random.normal(0.74, 0.15, size=n),
        np.random.normal(0.38, 0.18, size=n),
    )
    score = np.clip(score, 0, 1)
    conservation_score = np.clip(score + np.random.normal(0, 0.14, size=n), 0, 1)
    disease_score = np.clip(score + np.random.normal(0, 0.10, size=n), 0, 1)

    substitutions = np.random.choice(["R>H", "G>D", "A>V", "L>P", "E>K", "V>M", "S>L", "C>Y"], size=n)
    disease_categories = np.random.choice(["cancer", "neurology", "cardiology", "metabolism"], size=n)

    df = pd.DataFrame({
        "variant_id": [f"var_{i:04d}" for i in range(1, n + 1)],
        "gene": gene_choices,
        "group": groups,
        "disease_category": disease_categories,
        "variant_type": variant_types,
        "substitution": substitutions,
        "score": np.round(score, 3),
        "conservation_score": np.round(conservation_score, 3),
        "disease_score": np.round(disease_score, 3),
    })

    df.to_csv(data_dir / "sample_variants.tsv", sep="\t", index=False)
    print(f"wrote: {data_dir / 'sample_variants.tsv'}")

if __name__ == "__main__":
    main()
