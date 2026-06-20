from dotenv import load_dotenv
import os
import requests
from supabase import create_client

load_dotenv()

# Recuperar dados do .env
SB_URL = os.getenv('API_URL')
SB_KEY = os.getenv('API_KEY')
Z_API = os.getenv('INSTANCE_API')
Z_TOKEN = os.getenv('SAFETY_TOKEN')

# Validação de dados no .env
if not SB_URL or not SB_KEY or not Z_API or not Z_TOKEN:
    raise ValueError('Insira os dados no .env')

class SupabaseCliente:
    """Cliente responsável por buscar dados no Supabase"""
    def __init__(self, url, key):
        self.client = create_client(url, key)


    def select_from(self, table, columns, limit=None):
        """
        Retorna determinadas colunas de todas as linhas de uma tabela

        :param table (str): Tabela que será consultada
        :param columns (str): Colunas separadas por vírgula
        :param limit (int): Quantidade de linhas que devem ser retornadas

        :return: lista de dicionários no formato [{coluna : valor}, ...]
        """
        query = self.client.from_(table).select(columns)

        if limit is not None:
            query = query.limit(limit)

        return query.execute().data

class ZapiCliente:
    """Cliente Z-API responsável por enviar mensagem para determinado número"""
    def __init__(self, url, token):
        self.api = url
        self.session = requests.Session()
        self.headers = {
            'Client-Token': token,
            'Content-Type': 'application/json',
        }


    def post(self, numero, nome):
        """
        Envia a mensagem com o nome customizado para um número

        :param numero (int): Número de celular que será contatado
        :param nome (str): Nome que será usado para customizar a mensagem

        :return: None
        """
        payload = {
            'phone': numero,
            'message': f'Olá, {nome} tudo bem com você?'
        }

        try:
            response = self.session.post(self.api, json=payload, headers=self.headers, timeout=10)
            response.raise_for_status()
            print(f'Mensagem enviada para {nome}')

        # Se retornar HTTPError, exibe no terminal o erro e detalhes
        except requests.exceptions.HTTPError as http_err:
            print(f'Erro: {http_err}\n'
                  f'Detalhes: {response.json()}')

        # Se retornar RequestException, exibe no terminal
        except requests.exceptions.RequestException as err:
            print(f'Erro na requisição: {err}\n')

        # Se houver outro erro, exibe no terminal
        except Exception as e:
            print(e)


    def fechar_session(self):
        """
        Fecha a sessão criada ao criar o objeto
        """
        self.session.close()


if __name__ == '__main__':
    # Criar objetos
    supabase = SupabaseCliente(SB_URL, SB_KEY)
    zapi = ZapiCliente(Z_API, Z_TOKEN)

    try:
        # Receber lista de linhas do banco de dados
        contatos = supabase.select_from('Contatos', 'nome, numero', 3)

        # Verifica a existencia de linhas na tabela
        if not contatos:
            print('Nenhum contato encontrado.')

        else:
            # Para cada dicionário da lista, envie a mensagem customizada
            for contato in contatos:
                zapi.post(contato['numero'], contato['nome'])

    finally:
        # Fechar a sessão
        zapi.fechar_session()