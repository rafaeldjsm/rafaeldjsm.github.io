# rafaeldjsm.github.io — site pessoal

Site pessoal de Rafael Monteiro no GitHub Pages: avaliação de imóveis, painel fundamentalista, notas técnicas e curiosidades matemáticas.

## O que é

Código-fonte do site [rafaeldjsm.github.io](https://rafaeldjsm.github.io/), HTML/CSS/JS estático, sem build: o que está na branch `main` é o que o GitHub Pages serve (Deploy from a branch, `main`, raiz).

## Mapa de páginas

| Arquivo | Página |
|---|---|
| `index.html` | Início: quem é, pilares, destaques (RegLin, painel, Engenharia de Orçamento, curiosidades) |
| `ferramentas.html` | Ferramentas: RegLin web, Engenharia de Orçamento, painel fundamentalista |
| `painel-fundamentalista/index.html` | Tabela de 70 empresas do corte de abril/2026, ordenável, com busca e filtro por setor |
| `notas/index.html` | Notas técnicas |
| `notas/press-em-avaliacao.html` | Por que não uso R² PRESS em avaliação de imóveis |
| `notas/correlacao-parcial.html` | Correlação parcial sem controlar o preço |
| `notas/marcar-no-cebraspe.html` | Marcar ou deixar em branco no Cebraspe? Esperança matemática acima de 50% |
| `curiosidades-matematicas/index.html` | Curiosidades matemáticas: fractais de Julia, Mandelbrot, segmento aleatório no quadrado, Collatz |
| `curiosidades-matematicas/gerar_graficos.py`, `gerar_collatz.py` | Scripts que geram as figuras da seção |
| `leituras.html` | Leituras recomendadas |
| `sobre.html` | Sobre e contato |
| `.nojekyll` | Desliga o Jekyll: arquivos servidos como estão |

As ferramentas RegLin e Engenharia de Orçamento moram em repositórios próprios ([avaliacao-de-imoveis](https://github.com/rafaeldjsm/avaliacao-de-imoveis) e [engenharia-de-orcamento](https://github.com/rafaeldjsm/engenharia-de-orcamento)) e são servidas em `rafaeldjsm.github.io/avaliacao-de-imoveis/` e `rafaeldjsm.github.io/engenharia-de-orcamento/`.

## Como publicar

1. Edite o HTML localmente e confira links internos e imagens.
2. Commit na branch `main`. O Pages atualiza em cerca de um minuto.
3. Imagens binárias sobem pela interface web do GitHub (Add file → Upload files) ou por git; confira a pasta depois do upload.
4. Página nova entra também no menu de todas as páginas e, se for destaque, com card na página inicial — página sem caminho de navegação não é encontrada.

## Convenções

- Português brasileiro, texto sintético, fatos verificados.
- Pesquisa quantitativa sempre com aviso de sem dinheiro real e sem recomendação de investimento.
- Figuras refeitas a partir de notebooks antigos declaram o que mudou; figura nova é declarada nova.
- Sem dados pessoais, credenciais ou material de trabalho nos arquivos públicos.
