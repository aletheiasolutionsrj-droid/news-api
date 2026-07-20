[🇺🇸 English](README.md) | 🇧🇷 Português

# 🚀 News API

Uma API REST desenvolvida com FastAPI para pesquisar notícias no Google News, resolver as URLs de redirecionamento do Google para os links originais dos veículos de imprensa e, opcionalmente, extrair o conteúdo completo dos artigos.

Projetada para fluxos de automação, pipelines de IA e integrações com plataformas como n8n.

---

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)
![Pytest](https://img.shields.io/badge/Tests-Passing-success)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Sumário

- [Visão Geral](#visão-geral)
- [Por que este projeto?](#por-que-este-projeto)
- [Funcionalidades](#funcionalidades)
- [Tecnologias](#tecnologias)
- [Capturas de Tela](#capturas-de-tela)
- [Arquitetura](#arquitetura)
- [Instalação](#instalação)
- [Documentação da API](#documentação-da-api)
- [Autenticação](#autenticação)
- [Configuração](#configuração)
- [Endpoints](#endpoints)
- [Exemplo de Requisição](#exemplo-de-requisição)
- [Exemplo de Resposta](#exemplo-de-resposta)
- [Endpoint Health](#endpoint-health)
- [Endpoint Stats](#endpoint-stats)
- [Executando os Testes](#executando-os-testes)
- [Filosofia do Projeto](#filosofia-do-projeto)
- [Roadmap](#roadmap)
- [Changelog](#changelog)
- [Licença](#licença)

---

## Visão Geral

A News API é uma API REST leve desenvolvida com FastAPI para simplificar a integração com o Google News.

Em vez de lidar com URLs de redirecionamento do Google e diversas etapas para extrair informações, um único endpoint retorna notícias estruturadas em formato JSON.

A API permite:

- Pesquisar notícias por palavra-chave;
- Resolver URLs de redirecionamento do Google News;
- Extrair opcionalmente o conteúdo completo dos artigos;
- Retornar respostas padronizadas em JSON;
- Proteger endpoints por meio de API Key;
- Disponibilizar métricas e monitoramento da aplicação.

O projeto foi desenvolvido para ser stateless, leve e simples de implantar utilizando Docker.

---

## Por que este projeto?

O Google News é uma excelente fonte para descoberta de notícias, porém os links retornados apontam inicialmente para URLs de redirecionamento do Google e não para o endereço original do veículo de imprensa.

A News API resolve esse problema oferecendo um único endpoint REST capaz de pesquisar notícias, resolver os links originais e, opcionalmente, extrair o conteúdo completo dos artigos em formato JSON.

---

## Funcionalidades

- 🔍 Pesquisa de notícias no Google News
- 🔗 Resolução das URLs do Google News
- 📰 Extração opcional do conteúdo completo
- 🔐 Autenticação por API Key
- 📊 Endpoint de métricas
- ❤️ Endpoint de Health Check
- 📖 Documentação Swagger
- 📚 Documentação ReDoc
- 🐳 Suporte a Docker
- ✅ Testes automatizados com Pytest
- ⚡ Desenvolvida com FastAPI + Pydantic

---

## Tecnologias

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Pytest
- Google News

---

## Capturas de Tela

### Swagger UI

![Swagger](assets/images/swagger.png)

---

### ReDoc

![ReDoc](assets/images/redoc.png)

---

## Arquitetura

```mermaid
flowchart LR

A[Cliente / n8n]

A --> B[News API]

B --> C[Google News]

C --> D[Resolve URLs]

D --> E[Extrai Conteúdo]

E --> F[Resposta JSON]
```

A API segue uma arquitetura stateless.

Cada requisição é processada de forma independente, sem armazenamento de dados.

Persistência, cache e pós-processamento são responsabilidades da aplicação cliente (por exemplo, fluxos no n8n, bancos de dados ou pipelines de IA).

Essa abordagem torna a API leve, facilmente escalável e simples de implantar.

---

## Instalação

### Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/news-api.git

cd news-api
```

### Iniciar a API

```bash
docker compose up --build
```

A API ficará disponível em:

```text
http://localhost:8000
```

---

## Documentação da API

### Swagger UI

http://localhost:8000/docs

### ReDoc

http://localhost:8000/redoc

---

## Autenticação

Todos os endpoints protegidos exigem uma API Key.

Envie a chave utilizando o cabeçalho HTTP:

```text
X-API-Key: SUA_API_KEY
```

---

## Configuração

| Variável | Obrigatória | Descrição | Padrão |
|-----------|:-----------:|-----------|---------|
| API_KEY | ✅ | Chave de autenticação | — |
| APP_NAME | ❌ | Nome da aplicação | News API |
| APP_VERSION | ❌ | Versão da aplicação | 1.0.0 |
| APP_DESCRIPTION | ❌ | Descrição da API | Search Google News, resolve article URLs and optionally extract article content. |
| ENVIRONMENT | ❌ | Ambiente de execução | development |

---

## Endpoints

| Método | Endpoint | Descrição | Autenticação |
|---------|----------|-----------|:------------:|
| POST | `/buscar` | Pesquisa notícias | ✅ |
| GET | `/health` | Verifica a saúde da API | ❌ |
| GET | `/stats` | Exibe métricas da aplicação | ❌ |

---

## Exemplo de Requisição

(O JSON permanece igual ao README em inglês.)

---

## Exemplo de Resposta

(Resposta resumida para facilitar a leitura.)

---

## Endpoint Health

Exibe o estado atual da aplicação, tempo de atividade e métricas básicas.

---

## Endpoint Stats

Retorna estatísticas de utilização da API.

---

## Executando os Testes

```bash
pytest tests -v
```

---

## Filosofia do Projeto

A News API foi projetada para permanecer simples.

Em vez de armazenar dados, implementar cache ou manter estado da aplicação, a API possui uma única responsabilidade: recuperar, normalizar e disponibilizar notícias em formato JSON.

Persistência, cache e orquestração são responsabilidades da aplicação cliente, tornando a API leve, escalável e ideal para plataformas de automação como n8n.

---

## Roadmap

### Versão 1.0.0

- ✅ Pesquisa de notícias
- ✅ Resolução de URLs
- ✅ Extração opcional do conteúdo
- ✅ Autenticação por API Key
- ✅ Health Endpoint
- ✅ Stats Endpoint
- ✅ Swagger
- ✅ ReDoc
- ✅ Docker
- ✅ Testes automatizados

### Próximas versões

- ⬜ Redis
- ⬜ GitHub Actions
- ⬜ Prometheus
- ⬜ OpenTelemetry
- ⬜ Rate Limiting
- ⬜ Documentação multilíngue

---

## Changelog

Consulte o arquivo [CHANGELOG](CHANGELOG.md).

---

## Licença

Este projeto é distribuído sob a licença MIT.

Consulte o arquivo [LICENSE](LICENSE) para mais informações.

---

Desenvolvido com FastAPI, Python e Docker.

Projetado para automação.