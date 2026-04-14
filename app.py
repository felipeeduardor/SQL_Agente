import streamlit as st
import os
from dotenv import load_dotenv
import psycopg2
import psycopg2.extras
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
import traceback
import json
from decimal import Decimal
import locale

# Configurar locale para português do Brasil
try:
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
    except:
        pass

# Carregar variáveis de ambiente
load_dotenv()

# Configurar credenciais
NEON_DATABASE_URL = os.getenv("NEON_DATABASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

st.title("💡 Assistente de Banco de Dados")
st.write("Faça perguntas em linguagem natural sobre seus dados!")

# Configuração do modelo
st.sidebar.header("⚙️ Configurações")
modelo = st.sidebar.selectbox(
    "🤖 Escolha o modelo:",
    ["GPT-4", "Claude 3.5"],
    help="Selecione qual modelo de IA você quer usar para as consultas"
)

try:
    # Configurar conexão com o banco
    st.info("Conectando ao banco de dados...")
    conn = psycopg2.connect(NEON_DATABASE_URL)
    
    # Configurar o modelo de linguagem baseado na escolha
    if modelo == "GPT-4":
        if not OPENAI_API_KEY:
            st.error("❌ OPENAI_API_KEY não encontrada no arquivo .env")
            st.stop()
        llm = ChatOpenAI(temperature=0, model="gpt-4", openai_api_key=OPENAI_API_KEY)
    else:  # Claude 3.5
        if not ANTHROPIC_API_KEY:
            st.error("❌ ANTHROPIC_API_KEY não encontrada no arquivo .env")
            st.stop()
        llm = ChatAnthropic(temperature=0, model="claude-3-sonnet-20240229", anthropic_api_key=ANTHROPIC_API_KEY)
    
    def format_value(value):
        """Formata valores numéricos no padrão brasileiro"""
        if isinstance(value, (int, float, Decimal)):
            try:
                # Se for valor monetário (tem 2 casas decimais)
                if isinstance(value, (float, Decimal)) and str(value).split('.')[-1] in ['0', '00']:
                    return locale.currency(float(value), grouping=True, symbol=False)
                # Se for número com decimais
                elif isinstance(value, (float, Decimal)):
                    return locale.format_string('%.2f', float(value), grouping=True)
                # Se for número inteiro
                else:
                    return locale.format_string('%d', value, grouping=True)
            except:
                return value
        if isinstance(value, str):
            # Remove caracteres não numéricos exceto ponto e vírgula
            clean_value = ''.join(c for c in value if c.isdigit() or c in '.,')
            # Substitui vírgula por ponto
            clean_value = clean_value.replace(',', '.')
            try:
                num_value = float(clean_value)
                return format_value(num_value)
            except ValueError:
                return value
        return value

    def get_database_info():
        """Obtém informações completas sobre o banco de dados"""
        with conn.cursor() as cur:
            # Listar apenas as tabelas que nos interessam
            cur.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
                AND table_name IN ('prd', 'sdo_prd')
            """)
            tables = cur.fetchall()
            
            # Coletar informações detalhadas de cada tabela
            info = {}
            for table in tables:
                table_name = table[0]
                
                # Estrutura da tabela
                cur.execute(f"""
                    SELECT column_name, data_type, is_nullable
                    FROM information_schema.columns 
                    WHERE table_name = '{table_name}'
                    ORDER BY ordinal_position
                """)
                columns = cur.fetchall()
                
                # Amostra de dados
                cur.execute(f"SELECT * FROM {table_name} LIMIT 3")
                sample_data = cur.fetchall()
                
                # Contagem de registros
                cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cur.fetchone()[0]
                
                info[table_name] = {
                    "columns": [
                        {
                            "name": col[0],
                            "type": col[1],
                            "nullable": col[2]
                        } for col in columns
                    ],
                    "sample_data": [[format_value(val) for val in row] if row else [] for row in sample_data],
                    "total_records": format_value(count)
                }
            
            return info

    def process_question(question, db_info):
        """Processa a pergunta do usuário usando o LLM"""
        prompt = f"""Você é um assistente especializado em bancos de dados PostgreSQL.
        
        Aqui estão as informações sobre o banco de dados:
        {json.dumps(db_info, indent=2)}
        
        REGRAS IMPORTANTES:
        1. SEMPRE use JOIN entre as tabelas prd e sdo_prd quando precisar relacionar produtos e saldos
        2. Use CAST para converter valores numéricos quando necessário
        3. Para agregações (soma, média, etc), use GROUP BY quando necessário
        4. Formate números grandes com CAST para evitar notação científica
        5. Ordene resultados de forma apropriada (ORDER BY)
        
        EXEMPLOS DE QUERIES:
        1. Produto com maior saldo:
           SQL: SELECT p.num_prd, p.prd, s.saldo_prd 
           FROM prd p 
           JOIN sdo_prd s ON p.num_prd = s.num_prd 
           ORDER BY s.saldo_prd DESC 
           LIMIT 1;

        2. Soma total de saldos:
           SQL: SELECT CAST(SUM(CAST(s.saldo_prd AS FLOAT)) AS FLOAT) as total 
           FROM sdo_prd s;

        3. Saldo por produto:
           SQL: SELECT p.num_prd, p.prd, s.saldo_prd 
           FROM prd p 
           JOIN sdo_prd s ON p.num_prd = s.num_prd 
           ORDER BY p.num_prd;

        Pergunta do usuário: {question}
        
        Se a pergunta exigir consulta ao banco de dados:
        1. Responda começando com "SQL:" seguido da consulta em uma única linha
        2. Nas linhas seguintes explique o resultado em português claro
        
        Se não exigir consulta:
        1. Responda diretamente explicando o que foi perguntado
        """
        
        response = llm.invoke(prompt)
        return response.content.strip()
    
    st.success(f"Assistente pronto para responder suas perguntas usando {modelo}!")
    
    # Coletar informações do banco
    db_info = get_database_info()
    
    # Mostrar tabelas disponíveis
    with st.expander("📊 Informações do Banco de Dados"):
        st.json(db_info)
    
    # Interface para perguntas
    pergunta = st.text_input("💭 Faça sua pergunta:", 
                            placeholder="Ex: Quais tabelas existem e o que elas contêm?")
    
    if st.button("🔍 Perguntar"):
        if pergunta:
            try:
                st.info("🤔 Pensando...")
                resposta = process_question(pergunta, db_info)
                
                # Se a resposta inclui uma consulta SQL
                if resposta.startswith("SQL:"):
                    sql = resposta[4:].split("\n")[0].strip()
                    explanation = "\n".join(resposta.split("\n")[1:])
                    
                    st.subheader("🔍 Consulta SQL:")
                    st.code(sql, language="sql")
                    
                    # Executar SQL
                    with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                        # Se for uma query de soma e não tiver CAST, adiciona
                        if "cast(" not in sql.lower():
                            # Não modificar COUNT(*)
                            if "count(*)" not in sql.lower():
                                # Substitui SUM(coluna) por SUM(CAST(coluna AS FLOAT))
                                if "sum(" in sql.lower():
                                    # Encontra a posição do SUM(
                                    pos = sql.lower().find("sum(")
                                    # Encontra o parêntese de fechamento correspondente
                                    open_count = 1
                                    close_pos = pos + 4  # Posição após "SUM("
                                    while open_count > 0 and close_pos < len(sql):
                                        if sql[close_pos] == '(':
                                            open_count += 1
                                        elif sql[close_pos] == ')':
                                            open_count -= 1
                                        close_pos += 1
                                    
                                    if open_count == 0:
                                        # Extrai o conteúdo dentro do SUM()
                                        content = sql[pos+4:close_pos-1]
                                        # Adiciona CAST apenas na coluna, não na subquery inteira
                                        if '(' not in content and ')' not in content:
                                            sql = sql[:pos] + f"SUM(CAST({content} AS FLOAT))" + sql[close_pos:]
                        
                        cur.execute(sql)
                        results = cur.fetchall()
                        if results:
                            st.subheader("📊 Resultados:")
                            # Formatar valores numéricos nos resultados
                            formatted_results = []
                            for row in results:
                                formatted_row = {k: format_value(v) for k, v in dict(row).items()}
                                formatted_results.append(formatted_row)
                            st.table(formatted_results)
                    
                    st.subheader("✨ Explicação:")
                    st.write(explanation)
                else:
                    st.write(resposta)
                    
            except Exception as e:
                st.error("❌ Erro ao processar sua pergunta:")
                st.error(str(e))
                st.code(traceback.format_exc())
        else:
            st.warning("⚠️ Por favor, digite uma pergunta!")

except Exception as e:
    st.error("❌ Erro ao inicializar o assistente:")
    st.error(str(e))
    st.code(traceback.format_exc())