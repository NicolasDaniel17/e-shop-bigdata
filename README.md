# E-Shop Brasil - Big Data Project

## Introdução
Este projeto tem como objetivo simular a gestão de dados de uma plataforma de e-commerce fictícia chamada **E-Shop Brasil**, abordando desafios reais relacionados a Big Data, bancos de dados NoSQL e visualização de informações.

A aplicação permite o gerenciamento de clientes e pedidos, utilizando uma arquitetura moderna baseada em **Docker**, **MongoDB** e **Streamlit**, proporcionando uma interface interativa para manipulação de dados em tempo real.

---

## Objetivo
Demonstrar, na prática, a aplicação de tecnologias de banco de dados e Big Data para:
- Gerenciamento eficiente de dados
- Simulação de operações de e-commerce
- Visualização e manipulação de informações
- Uso de banco NoSQL (MongoDB)

---

## Tecnologias utilizadas
- 🐍 Python 3
- 🍃 MongoDB (Banco de dados NoSQL)
- 🐳 Docker (Containerização)
- 📊 Streamlit (Interface web interativa)
- 📦 Pandas (Manipulação de dados)

---

## Conceitos aplicados
- Banco de dados NoSQL
- Arquitetura baseada em containers
- Manipulação de dados com Python
- Interface web interativa
- Simulação de ambiente Big Data

---

## Estrutura do projeto

e-shop-bigdata/
│
├── app.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── README.md
└── exemplos/

---

## Funcionalidades

### Clientes
- Cadastro de novos clientes
- Visualização da lista de clientes

### Pedidos
- Registro de pedidos
- Associação com clientes
- Visualização de pedidos cadastrados

### Dados
- Manipulação em tempo real
- Exibição em formato de tabela

---

## Como executar o projeto

### Pré-requisitos
- Docker instalado
- Docker Desktop em execução

---

### Executando com Docker (recomendado)

```bash
docker-compose up --build

Após a execução, acesse no navegador: http://localhost:8501
```

---

## Autor

Nicolas Daniel Oliveira Carrara

Projeto acadêmico desenvolvido para a disciplina de Advanced Databases and Big Data.