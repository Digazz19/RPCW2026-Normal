# RPCW2026 - Normal

**Aluno:** Diogo Abreu - PG55936  
**UC:** Representação e Processamento de Conhecimento na Web  
**Data:** 18 de Maio de 2026

---

## Estrutura do Repositório

```
RPCW2026-Normal/
├── README.md
├── Exercicio1/
│   ├── fabula.ttl
│   └── queries.txt
└── Exercicio2/
    ├── boardgames_base.ttl
    ├── boardgames_ind.ttl
    ├── generate_individuals.py
    ├── ficheiros json
    └── sparql.txt
```

---

## Exercício 1 — Ontologia da Fábula do Corvo e da Raposa

### Descrição

Ontologia OWL baseada na fábula clássica do Corvo e da Raposa, especificada em formato Turtle.

### Ficheiros

- **`fabula.ttl`** — Ontologia completa com classes, propriedades e indivíduos
- **`queries.txt`** — 4 queries SPARQL sobre a ontologia

### Classes definidas

- `Personagem` → `Animal` → `Ave` / `Mamifero`
- `Objeto` → `Comida`
- `Localizacao`, `Caracteristica`, `Sentimento`, `Acao`

### Como testar no GraphDB

1. Criar um repositório novo no GraphDB (ex: `fabula`)
2. Importar o ficheiro `fabula.ttl`
3. Executar as queries em `queries.txt` no SPARQL editor

---

## Exercício 2 — Ontologia de Jogos de Tabuleiro

### Descrição

Ontologia OWL sobre jogos de tabuleiro modernos, construída a partir de 5 datasets JSON, com IRI `http://www.di.uminho.pt/rpcw2026/PG55936`.

### Ficheiros

- **`boardgames_base.ttl`** — Estrutura base da ontologia (classes e propriedades, sem indivíduos)
- **`boardgames_ind.ttl`** — Ontologia completa com todos os indivíduos povoados
- **`generate_individuals.py`** — Script Python que gera `boardgames_ind.ttl` a partir dos JSONs
- **`sparql.txt`** — Queries SPARQL (simples, distribuição e inferência)

### Passo 1 — Gerar a ontologia povoada

Colocar o script `generate_individuals.py` na mesma pasta que os 5 ficheiros JSON:

```
jogos.json
autores.json
editoras.json
mecanicas.json
premios.json
```

Instalar a dependência e correr o script:

```bash
pip install rdflib
python3 generate_individuals.py
```

O ficheiro `boardgames_ind.ttl` será gerado na mesma pasta.

### Passo 2 — Importar no GraphDB

1. Criar um repositório no GraphDB com o nome **`boardgames`**
2. Importar o ficheiro `boardgames_ind.ttl`

### Passo 3 — Executar as queries SPARQL

As queries estão no ficheiro `sparql.txt`, organizadas nas seguintes secções:

#### Queries Simples (S1–S5)

| Query | Descrição |
|-------|-----------|
| S1 | Jogos criados por um determinado autor (ex: "Klaus Teuber") |
| S2 | Prémios ganhos por um determinado jogo (ex: "Catan") |
| S3 | Jogos da categoria Family |
| S4 | Jogos com duração superior a 60 minutos |
| S5 | Jogos que utilizam a mecânica "Dice Rolling" |

#### Queries de Distribuição (D1–D4)

| Query | Descrição |
|-------|-----------|
| D1 | Distribuição de jogos por editora (ordenada descendentemente) |
| D2 | Distribuição de jogos por categoria |
| D3 | Jogos com mais de 3 mecânicas (id, nome e lista de mecânicas) |
| D4 | Jogos da categoria Family com autores e mecânicas (sem repetições) |

#### Inferência de Novo Conhecimento (I1a–I2b)

Executar as queries **pela ordem indicada**:

1. **I1a** — `CONSTRUCT` para pré-visualizar os triplos `isPublishedBy` (jogo → editora)
2. **I1b** — `INSERT` que acrescenta os triplos `isPublishedBy` à ontologia
3. **I2a** — `CONSTRUCT` para pré-visualizar os triplos `hasMechanic` (jogo → mecânica)
4. **I2b** — `INSERT` que acrescenta os triplos `hasMechanic` à ontologia

#### Query de verificação para testar se as novas relações ficaram corretamente guardadas na ontologia

Após os INSERTs, verificar se as novas relações foram criadas corretamente:

```sparql
PREFIX : <http://www.di.uminho.pt/rpcw2026/PG55936#>

SELECT ?jogo ?editora ?mecanica
WHERE {
    ?jogo :isPublishedBy ?editora .
    ?jogo :hasMechanic ?mecanica .
}
```

No final, exportar a ontologia atualizada depois das queries INSERT.