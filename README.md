# Papiro Concursos — site

Site estático (Vercel). A página inicial é o catálogo de concursos e é **gerada** a partir de `concursos.json`.

## Estrutura

- `index.html` — catálogo (gerado, não editar à mão)
- `concursos.json` — lista de concursos (status `aberto` aparece no catálogo; `encerrado` some)
- `gerar.py` — gera o `index.html`
- `assets/` — CSS e JS do catálogo
- `<concurso>/index.html` — página de venda de cada concurso (ex.: `/extremoz/`)
- `obrigado/` — páginas de acesso pós-compra (links configurados na Kiwify; não mudar os caminhos)
- `img/<concurso>/` — imagens de cada concurso

## Adicionar um concurso

1. Copie `extremoz/` para `<novo-id>/` e troque textos, cargos, preços e links da Kiwify.
2. Coloque as imagens em `img/<novo-id>/` (caminhos sempre começando com `/`).
3. Adicione o concurso em `concursos.json` com `"status": "aberto"`.
4. Rode `python3 gerar.py` e faça o commit.

Quando a prova passar, troque o status para `encerrado` e gere de novo.
