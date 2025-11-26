import psycopg2

def get_conexao():
    conn = psycopg2.connect(
        dbname = 'postgres',
        user = 'postgres.pwdvfcoqbtdxksqzpayv',
        password = '6252Gu!s345',
        host = 'aws-1-us-east-1.pooler.supabase.com',
        port = '6543'
    )
    return conn