# bioinfo_intro

Bioinformaticsを学ぶためのPython実習ノートブック集です。

このリポジトリでは、バイオインフォマティクスでよく使う表データ、配列データ、変異データ、可視化などを、Jupyter Notebook上で実際に動かしながら学びます。

詳しい解説はesa上の教材ページにまとめ、ここでは「手を動かして確認する」ためのNotebookとサンプルデータを管理する想定です。

## Notebook一覧

| Notebook | 内容 |
|---|---|
| `00_python_basic.ipynb` | Pythonの基礎の基礎 |
| `01_pandas_table_data.ipynb` | pandasで表データを読み、確認し、集計する |
| `02_visualization_intro.ipynb` | 目的に合ったグラフを選び、Pythonで描く |

## ディレクトリ構成

```text
bioinfo_intro/
├── README.md
├── environment.yml
├── notebooks/
│   ├── 00_python_basic.ipynb
│   ├── 01_pandas_table_data.ipynb
│   └── 02_visualization_intro.ipynb
├── data/
│   ├── sample_variants.tsv
│   └── sample_proteins.fasta
├── results/
│   └── .gitkeep
└── scripts/
```

## 使い方

```bash
git clone https://github.com/ユーザー名/bioinfo_intro.git
cd bioinfo_intro
conda env create -f environment.yml
conda activate bioinfo_intro
jupyter lab
```

Jupyter Labが開いたら、`notebooks/` フォルダ内のNotebookを番号順に開いて実行してください。

## 学習の流れ

1. `00_python_basic.ipynb`  
   Pythonの変数、リスト、for文、if文、辞書、関数、ファイルパスを学びます。

2. `01_pandas_table_data.ipynb`  
   TSVファイルを読み込み、データの形を確認し、絞り込み・集計・保存を行います。

3. `02_visualization_intro.ipynb`  
   ヒストグラム、箱ひげ図、バイオリンプロット、散布図、棒グラフ、積み上げ棒グラフ、ヒートマップ、エラーバーを作成します。

## 方針

- 完璧なPython理解よりも、まず動かして理解することを重視します。
- 解析結果は `results/` に保存します。
- サンプルデータは小さくし、コードの意味を追いやすくしています。
- 実際の研究データを扱う前の練習台として使うことを想定しています。
