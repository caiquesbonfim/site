# Caique Bonfim · Fotógrafo

Site: https://caiquesbonfim.github.io/site/

## Como editar
Pelo painel: https://app.pagescms.org (entre com a conta do GitHub e abra o repositório `site`).

- **Trabalhos (álbuns):** título, categoria, cliente, descrição, capa, fotos e ordem. Arraste os álbuns para mudar a ordem no site.
- **Textos do site:** nome, frase do topo, fotos que passam no topo, clientes, Sobre, contato e rodapé.

Cada vez que você salva, o site é publicado de novo sozinho em 1 a 2 minutos (aba Actions).

## Arquivos
- `content/albuns.json` e `content/site.json`: conteúdo editado pelo painel
- `img/`: fotos (novas fotos vão para `img/uploads`). Exporte com até 2048 px no lado maior
- `.github/build.py`: gera as versões otimizadas e as miniaturas na publicação
- `index.html`: o visual do site
