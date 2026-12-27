<img src="./header.svg" width="100%" alt="Erick Lucas · Desenvolvedor back-end · Java + Spring Boot">

<p align="center">
  <a href="./README.md">Read in English</a> · <a href="https://www.linkedin.com/in/erick-lucas-019018331/">LinkedIn</a> · <a href="mailto:erickdeveloperx10@gmail.com">Email</a> · <a href="https://instagram.com/eu_erickkl">Instagram</a>
</p>

## Oi, sou o Erick!

Estudo **Análise e Desenvolvimento de Sistemas** e desenvolvo APIs com **Java e Spring Boot**. Gosto de investigar o que acontece quando duas requisições chegam ao mesmo tempo. No EventHub, por exemplo, como garantir que o mesmo ingresso só dê direito a uma entrada?

<p align="center">
  <a href="#projetos-em-destaque">Projetos</a> · <a href="#do-cep-ao-cadastro">Exemplo de API</a> · <a href="#tecnologias">Tecnologias</a>
</p>

<img src="./terminal.svg" width="100%" alt="Exemplo animado de terminal com testes Maven e Spring Boot pronto">

## Projetos em destaque

| Projeto | Como funciona |
| --- | --- |
| [**EventHub**](https://github.com/Erickx00/EventHub) | Ao ler o QR Code, o sistema valida e atualiza o ingresso em uma única operação. A restrição `UNIQUE (ticket_id)` no PostgreSQL também impede um segundo check-in. |
| [**Spring AI**](https://github.com/Erickx00/spring-AI) | Transcreve comandos de voz para registrar ou consultar transações financeiras. A voz e a API REST usam as mesmas regras de negócio. |
| [**Cliente API**](https://github.com/Erickx00/cliente-api-viacep) | Preenche o endereço a partir do CEP com o ViaCEP e reaproveita endereços já cadastrados. |

## Do CEP ao cadastro

Na Cliente API, basta enviar o nome e o CEP. Se o endereço ainda não estiver no banco, a API consulta o ViaCEP antes de salvar o cadastro.

<img src="./flow.svg" width="100%" alt="POST /clientes consulta o ViaCEP, salva os dados no H2 e retorna 201 Created">

```http
POST /clientes
Content-Type: application/json

{"nome": "Maria Silva", "endereco": {"cep": "01001-000"}}
```

### 🐈 Qual resposta a API devolve?

O gato pisou no teclado e enviou o CEP `123`. Qual código HTTP você espera? Abra uma opção para conferir.

<details>
<summary><code>201 Created</code></summary>

O cadastro só é criado depois que o endereço é validado. Tente de novo com o CEP do exemplo acima.

</details>

<details>
<summary><code>400 Bad Request</code></summary>

**Acertou!** Faltam cinco dígitos. A API rejeita o formato antes de consultar o ViaCEP.

</details>

<details>
<summary><code>404 Not Found</code></summary>

Esse seria o caso de um CEP com formato válido que o ViaCEP não encontrou. Aqui, o problema é o formato.

</details>

## Tecnologias

- **Back-end** · Java, Spring Boot, Spring AI, OpenFeign, JPA
- **Bancos de dados** · PostgreSQL, MongoDB, Redis, H2
- **Front-end** · HTML, CSS, JavaScript, TypeScript
- **Ferramentas** · Git, GitHub, Docker, Postman, IntelliJ IDEA, VS Code

## Linguagens nos meus projetos

<p align="center">
  <a href="./languages.svg"><img src="./languages.svg" width="680" alt="Gráfico circular de linguagens. Java lidera, seguido de TypeScript."></a>
</p>

Percentual de bytes de código por linguagem nos meus repositórios públicos, excluindo forks.

<details>
<summary><strong>Minha atividade no GitHub</strong></summary>

<img src="./profile-summary-card-output/github_dark/0-profile-details.svg" width="100%" alt="Histórico de contribuições">
<img src="./profile-summary-card-output/github_dark/3-stats.svg" width="49%" alt="Estatísticas do GitHub">
<img src="./profile-summary-card-output/github_dark/2-most-commit-language.svg" width="49%" alt="Linguagens por número de commits">

</details>

<details>
<summary><strong>🐍 Soltar a cobra no meu gráfico de contribuições</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Erickx00/Erickx00/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Erickx00/Erickx00/output/snake.svg" width="100%" alt="Cobra percorrendo minhas contribuições">
</picture>

</details>
