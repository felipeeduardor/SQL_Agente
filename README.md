# 🤖 SQL_Agent_AI

# Diagrama
https://www.mermaidchart.com/raw/34f78ac0-500c-470a-b54c-57808990a352?theme=light&version=v0.1&format=svg

Um agente de IA que permite interagir com bancos de dados PostgreSQL usando linguagem natural.

## 🌟 Características

- 💬 **Queries em Linguagem Natural**: Faça perguntas em português e obtenha dados do banco
- 🤖 **Modelos de IA**: Escolha entre GPT-4 e Claude 3.5
- 📊 **Formatação BR**: Números formatados no padrão brasileiro
- 🔍 **Queries Inteligentes**: Suporte a consultas complexas e subqueries
- 📝 **Explicações Claras**: Resultados explicados em português

## 🛠️ Tecnologias

- **Frontend**: Streamlit
- **IA**: OpenAI GPT-4, Anthropic Claude 3.5
- **Banco**: Neon (PostgreSQL)
- **Principais Libs**: 
  - `psycopg2`: Conexão PostgreSQL
  - `langchain`: Integração com LLMs
  - `python-dotenv`: Variáveis de ambiente

## 📋 Pré-requisitos

- Python 3.12.6 (recomendado)
- Conta no Neon (PostgreSQL)
- Chaves de API:
  - OpenAI
  - Anthropic

## 🚀 Instalação

1. Clone o repositório:
```bash
Anexo na aula 

```

2. Crie e ative um ambiente virtual:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure o arquivo `.env`:
```env
NEON_DATABASE_URL=sua_url_do_neon
OPENAI_API_KEY=sua_chave_openai
ANTHROPIC_API_KEY=sua_chave_anthropic
```

## 🌐 Configuração do Neon Database

### 1. Criar Conta
1. Acesse [console.neon.tech](https://console.neon.tech)
2. Clique em "Sign Up" (pode usar GitHub)
3. Confirme seu email se necessário

### 2. Criar Projeto
1. No Dashboard, clique em "New Project"
2. Escolha um nome (ex: "sql_agent_ai")
3. Selecione a região mais próxima
4. Clique em "Create Project"

### 3. Obter String de Conexão
1. No projeto criado, vá em "Connection Details"
2. Em "Connection String", você verá algo como:
   ```
   postgres://[user]:[password]@[host]/[dbname]
   ```
3. Copie esta string e coloque no seu `.env` como `NEON_DATABASE_URL`

### 4. Criar Tabelas
1. No Neon Console, vá em "SQL Editor"
2. Cole o conteúdo de `sql/create_tables.sql`
3. Clique em "Run" para criar as tabelas

### 5. Inserir Dados
1. Ainda no SQL Editor
2. Cole o conteúdo de `sql/sample_data.sql`
3. Clique em "Run" para inserir os dados

### 6. Verificar Instalação
1. No SQL Editor, execute:
   ```sql
   SELECT * FROM prd;
   SELECT * FROM sdo_prd;
   ```
2. Você deve ver os dados de exemplo

### 7. Dicas Importantes
- O Neon tem um plano gratuito generoso
- A conexão é segura (SSL por padrão)
- O banco "dorme" quando não usado (economia)
- Primeiro acesso pode ser mais lento (cold start)

### 8. Problemas Comuns
1. **Erro de Conexão**:
   - Verifique se a string de conexão está correta
   - Confirme se o IP está liberado no Neon
   - Teste a conexão com `psql` se disponível

2. **Timeout**:
   - Normal no primeiro acesso (cold start)
   - Aguarde alguns segundos e tente novamente

3. **Permissões**:
   - Use o usuário owner criado com o projeto
   - Ele já tem todas as permissões necessárias

## 💻 Uso

1. Inicie a aplicação:
```bash
streamlit run app.py
```

2. Acesse no navegador:
- http://localhost:8501

3. Faça perguntas como:
- "Qual o total de saldo dos produtos?"
- "Mostre os dois maiores saldos"
- "Quantos produtos temos cadastrados?"

## 🗄️ Estrutura do Banco

### Tabela: prd
| Campo   | Tipo    | Descrição        |
|---------|---------|------------------|
| id      | SERIAL  | ID do produto    |
| num_prd | INTEGER | Número do produto|
| prd     | VARCHAR | Nome do produto  |

### Tabela: sdo_prd
| Campo     | Tipo    | Descrição         |
|-----------|---------|-------------------|
| id        | SERIAL  | ID do registro    |
| num_prd   | INTEGER | Número do produto |
| saldo_prd | DECIMAL | Saldo do produto  |
| prd       | VARCHAR | Nome do produto   |

## 🔧 Ambiente de Desenvolvimento

### Versões Exatas das Dependências
Veja o arquivo `requirements.txt` para a lista completa de dependências e suas versões específicas.

### Notas de Compatibilidade
- Testado em Python 3.12.6
- Compatível com Windows, Linux e macOS
- Requer Python 3.8+ (recomendado 3.12+)

### Problemas Comuns
1. **Erro no locale BR**: 
   - Windows: Use `Portuguese_Brazil.1252`
   - Linux: Instale `locale-gen pt_BR.UTF-8`

2. **Erro no psycopg2**:
   - Windows: Use `psycopg2-binary`
   - Linux: Instale `python3-dev` e `libpq-dev`

## 🤝 Contribuindo

1. Faça um Fork
2. Crie sua Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a Branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Distribuído sob a licença MIT. Veja `LICENSE` para mais informações.

## ✨ Agradecimentos

- OpenAI e Anthropic pelos modelos de IA
- Neon pelo banco PostgreSQL
- Streamlit pela interface incrível

---
Desenvolvido com ❤️ para simplificar interações com bancos de dados
