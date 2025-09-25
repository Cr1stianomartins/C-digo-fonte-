from dao.produto_dao import ProdutoDAO
from service.produto_service import ProdutoService
from view.produto_view import ProdutoView

def main():
    dao = ProdutoDAO(db_path='controle_estoque.db')
    service = ProdutoService(dao)
    view = ProdutoView(service)
    view.exibir_menu()

if __name__ == '__main__':
    main()
