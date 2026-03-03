from db import db                       # DE db IMPORTAR db: importa a instância do SQLAlchemy que gerencia o banco de dados

class Produto(db.Model):                   # Define a classe Produto como um modelo do SQLAlchemy (herda de db.Model)
    __tablename__ = 'produto'              # Nome da tabela no banco de dados será "produto"

    id = db.Column(db.Integer, primary_key=True)          # Coluna "id": número inteiro, chave primária (identificador único)
    modelo = db.Column(db.String(80), nullable=False)     # Coluna "modelo": texto com limite de 80 caracteres, não pode ser nula
    marca = db.Column(db.String(80), nullable=False)      # Coluna "marca": texto com limite de 80 caracteres, não pode ser nula
    ano = db.Column(db.Integer, nullable=False)           # Coluna "ano": número inteiro, não pode ser nulo

    def json(self):                                        # Define o método json() que retorna os dados do produto como dicionário
        return {
            'id': self.id,            # Retorna o ID do produto
            'modelo': self.modelo,    # Retorna o modelo do produto
            'marca': self.marca,      # Retorna a marca do produto
            'ano': self.ano           # Retorna o ano do produto
        }