# Integração Python + Supabase + Z-API

Projeto desenvolvido em Python para consultar contatos armazenados no Supabase e enviar mensagens personalizadas via WhatsApp utilizando a Z-API.

O objetivo é demonstrar uma integração simples entre banco de dados e API de mensageria, aplicando boas práticas como organização em classes, uso de variáveis de ambiente, reutilização de conexões HTTP e tratamento de exceções.
## Tecnologias

* Python 3
* Supabase
* Z-API
* Requests
* python-dotenv

## Estrutura do projeto

```text
.
├── database/
│   └── schema.sql
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── main.py
└── requirements.txt
```

## Setup da tabela

Execute o arquivo `database/schema.sql` no SQL Editor do Supabase para criar a tabela utilizada pelo projeto.

Após criar a tabela, insira até **3 contatos** para teste.

Estrutura da tabela:

| Coluna | Tipo               |
| ------ | ------------------ |
| id     | integer (identity) |
| nome   | text               |
| numero | numeric            |

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto utilizando o `.env.example` como modelo.

```env
API_URL=
API_KEY=
INSTANCE_API=
SAFETY_TOKEN=
```

## Instalação

Clone o repositório:

```bash
git clone https://github.com/dmrodrigues-dev/supabase-zapi-automation.git
cd supabase-zapi-automation
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

O script consulta até **3 registros** da tabela `Contatos` e envia uma mensagem personalizada para cada número utilizando a Z-API.

## Boas práticas adotadas

* Separação de responsabilidades em classes (`SupabaseCliente` e `ZapiCliente`).
* Uso de variáveis de ambiente para armazenamento de credenciais.
* Reutilização de conexões HTTP com `requests.Session()`.
* Definição de timeout nas requisições.
* Tratamento de exceções para falhas de comunicação com a API.
* Encerramento explícito da sessão HTTP ao final da execução.
