# Desafio Técnico - API de Ordens de Serviço

## Objetivo

Desenvolver uma **API RESTful** para gerenciar **Ordens de Serviço (OS)** de uma oficina.

O sistema deve permitir **criar, listar, atualizar, deletar e alterar o status** de uma ordem.

O foco é avaliar:
- Estruturação de um CRUD completo  
- Boas práticas de API REST  
- Validações simples de regras de negócio  
- Retornos claros em formato JSON  

---

## Entidade: `OrdemServico`

Cada ordem de serviço representa um atendimento feito a um cliente.

### Campos obrigatórios

| Campo | Tipo | Descrição |
|-------|------|------------|
| `id` | number (auto) | Identificador único da OS |
| `cliente` | string | Nome do cliente |
| `descricao` | string | Descrição do serviço a ser realizado |
| `valor` | number | Valor total do serviço |
| `status` | string | Pode ser `"aberta"`, `"em_andamento"` ou `"finalizada"` |

---

## Endpoints obrigatórios

### 1. `POST /ordens`
Cria uma nova ordem de serviço.

**Regras:**
- O campo `status` deve ser `"aberta"` por padrão.
- Todos os campos (exceto `id`) são obrigatórios no cadastro.

**Exemplo de corpo:**
```json
{
  "cliente": "João Silva",
  "descricao": "Troca de óleo e filtro",
  "valor": 150.0
}
```

**Resposta esperada (201):**
```json
{
  "id": 1,
  "cliente": "João Silva",
  "descricao": "Troca de óleo e filtro",
  "valor": 150.0,
  "status": "aberta"
}
```

---

### 2. `GET /ordens`
Lista todas as ordens de serviço.

**Resposta (200):**
```json
[
  {
    "id": 1,
    "cliente": "João Silva",
    "descricao": "Troca de óleo e filtro",
    "valor": 150.0,
    "status": "aberta"
  },
  {
    "id": 2,
    "cliente": "Maria Oliveira",
    "descricao": "Revisão geral",
    "valor": 300.0,
    "status": "em_andamento"
  }
]
```

---

### 3. `GET /ordens/:id`
Retorna uma ordem específica pelo ID.

**Resposta (200):**
```json
{
  "id": 1,
  "cliente": "João Silva",
  "descricao": "Troca de óleo e filtro",
  "valor": 150.0,
  "status": "aberta"
}
```

**Se não existir:**
```json
{ "erro": "Ordem de serviço não encontrada" }
```

---

### 4. `PUT /ordens/:id`
Atualiza **dados** de uma ordem de serviço (exceto o `id`).

**Regras:**
- Não é permitido alterar uma OS com `status = "finalizada"`.

**Exemplo de corpo:**
```json
{
  "cliente": "João S. Silva",
  "descricao": "Troca de óleo, filtro e alinhamento",
  "valor": 180.0,
  "status": "em_andamento"
}
```

**Resposta (200):**
```json
{
  "mensagem": "Ordem de serviço atualizada com sucesso"
}
```

**Erro se finalizada:**
```json
{ "erro": "Não é permitido alterar uma ordem finalizada" }
```

---

### 5. `DELETE /ordens/:id`
Remove uma ordem de serviço.

**Regras:**
- Não é permitido excluir uma ordem com `status = "finalizada"`.

**Resposta (200):**
```json
{ "mensagem": "Ordem removida com sucesso" }
```

**Erro (403):**
```json
{ "erro": "Não é permitido excluir uma ordem finalizada" }
```

---

### 6. `PUT /ordens/:id/status`
Atualiza **somente o status** de uma OS.

**Corpo esperado:**
```json
{ "status": "em_andamento" }
```

**Regras:**
- Os status válidos são apenas: `"aberta"`, `"em_andamento"` e `"finalizada"`.
- Deve validar se o valor enviado é um desses três.

**Resposta (200):**
```json
{ "mensagem": "Status atualizado com sucesso" }
```

**Erro (400):**
```json
{ "erro": "Status inválido" }
```

---



