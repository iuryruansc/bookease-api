# bookease-api

API REST para gerenciamento de agendamentos de serviços, com controle de disponibilidade por profissional, validação de conflitos de horário e notificações por e-mail.

[![CI](https://github.com/iuryruansc/bookease-api/actions/workflows/ci.yml/badge.svg)](https://github.com/iuryruansc/bookease-api/actions/workflows/ci.yml)

## Demo

Documentação interativa (Swagger UI) em produção:

**https://bookease-api.up.railway.app/api/docs/**

Health check: https://bookease-api.up.railway.app/

---

## Funcionalidades

- Cadastro de usuários com papéis: cliente, profissional e admin
- Autenticação com JWT (access + refresh token)
- CRUD de serviços e profissionais
- Disponibilidade semanal por profissional com geração de slots livres
- Agendamentos com validação de conflito de horário
- Transição de status com regras de negócio (pendente → confirmado → concluído / cancelado)
- Histórico de alterações de status por agendamento
- Notificação por e-mail em eventos do agendamento
- Relatórios de ocupação e receita por período (admin)
- Documentação interativa via Swagger/OpenAPI

---

## Stack

- Python 3.12
- Django 5
- Django REST Framework
- SimpleJWT
- PostgreSQL
- drf-spectacular (Swagger)
- pytest + factory_boy
- Docker / Docker Compose
- Deploy: Railway

---

## Como executar localmente

### Pré-requisitos

- Python 3.12+
- PostgreSQL rodando localmente (ou via Docker)

### 1. Clone e configure o ambiente

```bash
git clone https://github.com/iuryruansc/bookease-api.git
cd bookease-api

python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
# edite o .env com suas configurações locais
```

### 3. Aplique as migrations e inicie

```bash
python manage.py migrate
python manage.py runserver
```

Swagger local: http://127.0.0.1:8000/api/docs/

### Opção Docker

```bash
cp .env.example .env
docker compose up --build
```

---

## Variáveis de ambiente

| Variável | Descrição |
|---|---|
| `SECRET_KEY` | Chave secreta do Django |
| `DEBUG` | `True` em desenvolvimento, `False` em produção |
| `ALLOWED_HOSTS` | Hosts permitidos separados por vírgula |
| `DATABASE_URL` | URL de conexão com o PostgreSQL |
| `EMAIL_BACKEND` | Backend de e-mail (`console` em dev, SMTP em prod) |
| `EMAIL_HOST` | Servidor SMTP (produção) |
| `EMAIL_PORT` | Porta SMTP |
| `EMAIL_HOST_USER` | Usuário SMTP |
| `EMAIL_HOST_PASSWORD` | Senha SMTP |
| `DEFAULT_FROM_EMAIL` | E-mail remetente padrão |

---

## Testes

```bash
pytest
```

A suite cobre autenticação, serviços, profissionais, agendamentos, validação de conflito, transições de status e geração de slots.

**CI:** cada push em `main` executa `pytest` via GitHub Actions.

---

## Endpoints principais

### Autenticação

```
POST /api/auth/register/        — cadastro
POST /api/auth/login/           — retorna access + refresh token
POST /api/auth/token/refresh/   — renova access token
GET  /api/auth/me/              — dados do usuário autenticado
```

### Serviços

```
GET    /api/servicos/
POST   /api/servicos/           — admin
GET    /api/servicos/{id}/
PUT    /api/servicos/{id}/      — admin
DELETE /api/servicos/{id}/      — admin
```

### Profissionais

```
GET /api/profissionais/
GET /api/profissionais/{id}/
GET /api/profissionais/{id}/disponibilidade/?data=YYYY-MM-DD&servico_id={id}
GET /api/profissionais/{id}/agenda/
```

### Agendamentos

```
GET    /api/agendamentos/
POST   /api/agendamentos/
GET    /api/agendamentos/{id}/
PATCH  /api/agendamentos/{id}/status/
DELETE /api/agendamentos/{id}/
GET    /api/agendamentos/{id}/historico/
```

### Relatórios (admin)

```
GET /api/relatorios/ocupacao/?profissional_id={id}&data_inicio=YYYY-MM-DD&data_fim=YYYY-MM-DD
GET /api/relatorios/receita/?data_inicio=YYYY-MM-DD&data_fim=YYYY-MM-DD
```

---

## Exemplos de uso

### 1. Registro e login

```bash
# Registro
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "email": "joao@example.com",
    "first_name": "João",
    "last_name": "Silva",
    "papel": "cliente",
    "password": "senha@123",
    "password2": "senha@123"
  }'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "joao", "password": "senha@123"}'
```

### 2. Consultar slots disponíveis

```bash
curl http://localhost:8000/api/profissionais/1/disponibilidade/?data=2025-06-10&servico_id=1 \
  -H "Authorization: Bearer <token>"

# Resposta
{
  "data": "2025-06-10",
  "slots": ["09:00", "09:30", "10:30", "11:00", "14:00", "14:30"]
}
```

### 3. Criar agendamento

```bash
curl -X POST http://localhost:8000/api/agendamentos/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "profissional": 1,
    "servico": 1,
    "data_hora_inicio": "2025-06-10T09:00:00-03:00",
    "observacoes": "Primeira vez"
  }'
```

### 4. Atualizar status

```bash
curl -X PATCH http://localhost:8000/api/agendamentos/1/status/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"status": "confirmado"}'
```

---

## Arquitetura

### Camadas

```
Request → Routes (ViewSet) → Serializer → Service → Repository (ORM) → PostgreSQL
```

- **ViewSets:** entrada HTTP, autenticação e permissões
- **Serializers:** validação de dados e contratos de entrada/saída
- **Services:** regras de negócio (conflito, disponibilidade, transições)
- **Models:** mapeamento ORM e signals para histórico automático

### Estrutura de pastas

```
bookease-api/
  core/
    settings/
      base.py
      development.py
      production.py
    urls.py
  apps/
    usuarios/
    servicos/
    profissionais/
    agendamentos/
  tests/
    conftest.py
    factories.py
    test_auth.py
    test_agendamentos.py
    test_disponibilidade.py
  .env.example
  requirements.txt
  Dockerfile
  docker-compose.yml
```

---

## Decisões técnicas

- **Django + DRF** — framework batteries-included com ecossistema maduro para APIs REST
- **SimpleJWT** — autenticação stateless com access e refresh token
- **Django Signals** — histórico de status registrado via `pre_save` signal, mantendo a responsabilidade separada do model
- **Services layer** — regras de negócio isoladas das views, facilitando testes unitários
- **pytest + factory_boy** — testes sem fixtures manuais, factories reutilizáveis por domínio
- **PostgreSQL** em desenvolvimento e produção; sem exceção para ambiente de testes (garante paridade)
- **Railway** — deploy via Dockerfile com migrations automáticas no startup
