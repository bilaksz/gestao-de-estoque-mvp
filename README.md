#  MVP - Sistema de Gestão de Estoque e Catálogo (Almoxarifado)

Uma aplicação web leve e responsiva desenvolvida para otimizar a rotina de consulta, controle de saldo e apoio à cotação de compras em ambientes logísticos e de almoxarifado. 

O projeto nasceu como um experimento prático de **IA guiada por humano**, aplicando o conceito de passatempo produtivo para resolver um gargalo real de operação operacional: transformar uma base de dados pesada de catálogo em uma interface fluida, rápida e sem dependência de instalações complexas na máquina do usuário final.

---

##  O Problema & A Solução

Em rotinas operacionais com catálogos extensos (+5.800 itens), planilhas tradicionais tendem a sofrer com lentidão e travamentos, além de dificultar a edição rápida no dia a dia do almoxarifado. 

Este MVP foi modelado para rodar localmente no próprio ambiente corporativo, oferecendo:
* **Busca instantânea sem lentidão:** Filtros rápidos para localizar peças por código, descrição ou saldo.
* **Fluidez na operação:** Redução de cliques e edição de dados em tempo real.
* **Segurança e simplicidade:** Banco de dados local embutido, sem necessidade de privilégios administrativos de TI ou servidores externos.

---

##  Funcionalidades (Sprint 1 - Atual)

*  **Consulta de Catálogo em Tempo Real:** Busca otimizada com paginação para navegar fluidamente por milhares de registros logísticos.
*  **Edição In-Line:** Atualização rápida de quantidades e valores diretamente na tabela da interface, persistindo os dados no SQLite de forma instantânea e sem recarregar a página (*no-reload*).
*  **Apoio ao Fluxo de Compras:** Identificação visual e filtro de itens críticos ou com saldo zerado, facilitando o cruzamento de dados na hora de montar planilhas de cotação e emitir pedidos de compra para fornecedores.

---

##  Stack Tecnológica

O projeto foi construído priorizando leveza, velocidade de execução e zero complexidade de infraestrutura:
* **Backend:** Python 3 + Flask (microframework web).
* **Banco de Dados:** SQLite (banco relacional sem servidor, embutido na aplicação).
* **Frontend:** HTML5, CSS3 e Bootstrap 5 (interface responsiva e limpa).
* **Automação de Execução:** Script `.bat` nativo para inicialização do servidor local em um clique.

---

##  Como Executar o Projeto Localmente

Como o sistema foi idealizado para ser "plug-and-play" no terminal do usuário, rodar a aplicação é extremamente simples:

1. **Clone ou baixe este repositório:**
   ```bash
   git clone [https://github.com/bilaksz/gestao-de-estoque-mvp.git](https://github.com/bilaksz/gestao-de-estoque-mvp.git)
