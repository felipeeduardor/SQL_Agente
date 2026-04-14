# 🌐 Guia Detalhado: Neon Database

## 📋 Passo a Passo com Screenshots

### 1️⃣ Criar Conta
1. Acesse [console.neon.tech](https://console.neon.tech)
2. Clique em "Sign Up"
   - Pode usar GitHub para login rápido
   - Ou criar conta com email
3. Confirme seu email se necessário

### 2️⃣ Criar Projeto
1. No Dashboard inicial:
   - Clique no botão verde "New Project"
   - Nome sugerido: "sql_agent_ai"
   - Região: escolha a mais próxima
   - Plano: Free Tier (suficiente)

2. Após criar:
   - Guarde o usuário e senha gerados
   - Você verá o painel do projeto

### 3️⃣ String de Conexão
1. No menu lateral:
   - Clique em "Connection Details"
   - Procure "Connection String"

2. A string terá este formato:
   ```
   postgres://[user]:[password]@[host]/[dbname]
   ```

3. No seu arquivo `.env`:
   ```env
   NEON_DATABASE_URL=sua_string_de_conexao
   ```

### 4️⃣ SQL Editor
1. No menu lateral:
   - Clique em "SQL Editor"
   - Interface web para executar queries

2. Criar tabelas:
   ```sql
   -- Cole aqui o conteúdo de sql/create_tables.sql
   CREATE TABLE prd (...)
   ```

3. Inserir dados:
   ```sql
   -- Cole aqui o conteúdo de sql/sample_data.sql
   INSERT INTO prd (...)
   ```

### 5️⃣ Verificação
```sql
-- Teste as tabelas
SELECT * FROM prd;
SELECT * FROM sdo_prd;

-- Teste a soma
SELECT SUM(saldo_prd) FROM sdo_prd;
```

## 🔍 Detalhes Importantes

### Plano Gratuito Inclui
- 1 projeto
- Banco PostgreSQL 15+
- 3 GB de armazenamento
- Conexões SSL seguras
- Backups automáticos

### Características do Neon
1. **Serverless**
   - Banco "dorme" quando não usado
   - Economia de recursos
   - Primeiro acesso pode ser mais lento

2. **Segurança**
   - SSL por padrão
   - Senhas fortes geradas
   - IPs podem ser restritos

3. **Branching**
   - Clone do banco para testes
   - Ótimo para desenvolvimento

## ❗ Solução de Problemas

### 1. Conexão Falha
```
Error: could not connect to server
```
**Soluções:**
- Verifique a string de conexão
- Confirme usuário/senha
- Teste com `psql` se disponível

### 2. Timeout
```
Error: connection timed out
```
**Soluções:**
- Normal no primeiro acesso
- Aguarde ~30 segundos
- Tente novamente

### 3. Permissões
```
Error: permission denied
```
**Soluções:**
- Use o usuário owner
- Verifique os privilégios
- Recrie o usuário se necessário

## 📚 Recursos Adicionais

- [Documentação Neon](https://neon.tech/docs)
- [Guia PostgreSQL](https://www.postgresql.org/docs/current/index.html)
- [Projeto SQL_Agent_AI](../README.md)

## 🆘 Suporte

Se encontrar problemas:
1. Consulte este guia
2. Verifique os logs
3. Pergunte no Discord/Issues
4. Documente a solução!
