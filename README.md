<img src="./header.svg" width="100%" alt="Erick Lucas · Backend developer · Java + Spring Boot">

<p align="center">
  <a href="./README.pt-br.md">Ler em português</a> · <a href="https://www.linkedin.com/in/erick-lucas-019018331/">LinkedIn</a> · <a href="mailto:erickdeveloperx10@gmail.com">Email</a> · <a href="https://instagram.com/eu_erickkl">Instagram</a>
</p>

## Hi, I’m Erick!

I study **Systems Analysis and Development** and build APIs with **Java and Spring Boot**. I like figuring out what happens when two requests arrive at the same time. In EventHub, for example, how do you make sure a single ticket only gets one person through the gate?

<p align="center">
  <a href="#featured-projects">Projects</a> · <a href="#from-postal-code-to-customer-record">API example</a> · <a href="#tech-stack">Stack</a>
</p>

<img src="./terminal.svg" width="100%" alt="Illustrative terminal showing Maven tests and Spring Boot ready">

## Featured projects

| Project | How it works |
| --- | --- |
| [**EventHub**](https://github.com/Erickx00/EventHub) | Each QR scan checks and updates the ticket in one atomic operation. A PostgreSQL `UNIQUE (ticket_id)` constraint also prevents a second check-in. |
| [**Spring AI**](https://github.com/Erickx00/spring-AI) | Transcribes voice commands to record or look up financial transactions. Voice and REST requests share the same business rules. |
| [**Cliente API**](https://github.com/Erickx00/cliente-api-viacep) | Looks up Brazilian addresses by postal code through ViaCEP and reuses addresses already on file. |

## From postal code to customer record

Cliente API only needs a name and a Brazilian postal code (CEP). Here’s what happens when the code is valid and the address is new.

<img src="./flow.svg" width="100%" alt="POST /clientes looks up the address via ViaCEP, saves the record in H2 and returns 201 Created">

```http
POST /clientes
Content-Type: application/json

{"nome": "Maria Silva", "endereco": {"cep": "01001-000"}}
```

### 🐈 What does the API return?

The cat walked across the keyboard and submitted `123` as the postal code. Pick a status code to check your answer.

<details>
<summary><code>201 Created</code></summary>

The API only creates a customer after validating the address. Try the postal code from the example above.

</details>

<details>
<summary><code>400 Bad Request</code></summary>

**Correct!** The code is five digits short. The API rejects the format before contacting ViaCEP.

</details>

<details>
<summary><code>404 Not Found</code></summary>

That would mean ViaCEP couldn't find a correctly formatted code. Here the format itself is invalid.

</details>

## Tech stack

- **Back-end** · Java, Spring Boot, Spring AI, OpenFeign, JPA
- **Databases** · PostgreSQL, MongoDB, Redis, H2
- **Front-end** · HTML, CSS, JavaScript, TypeScript
- **Tools** · Git, GitHub, Docker, Postman, IntelliJ IDEA, VS Code

## Languages in my projects

<p align="center">
  <a href="./languages.svg"><img src="./languages.svg" width="680" alt="Language breakdown. Java leads, followed by TypeScript."></a>
</p>

Share of code bytes by language across my public repositories, excluding forks.

<details>
<summary><strong>My GitHub activity</strong></summary>

<img src="./profile-summary-card-output/github_dark/0-profile-details.svg" width="100%" alt="Contribution history">
<img src="./profile-summary-card-output/github_dark/3-stats.svg" width="49%" alt="GitHub stats">
<img src="./profile-summary-card-output/github_dark/2-most-commit-language.svg" width="49%" alt="Languages by commit count">

</details>

<details>
<summary><strong>🐍 Release the snake on my contribution graph</strong></summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Erickx00/Erickx00/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Erickx00/Erickx00/output/snake.svg" width="100%" alt="Snake moving through my contributions">
</picture>

</details>
