from domain.usuario import Usuario

class CadastroService:
    def __init__(self, repo):
        self.repo = repo

    def cadastrar(self, nome: str, email: str, senha: str) -> tuple[bool, str]:
        try:
            usuario = Usuario(
                id=email.strip().lower(),
                nome=nome,
                email=email,
                senha_hash=senha,
            )
        except ValueError as exc:
            return False, str(exc)

        if not usuario.validar_senha_minima(senha):
            return False, "Senha muito curta. Use ao menos 6 caracteres."

        if self.repo.obter_por_email(email) is not None:
            return False, "Email ja cadastrado."

        self.repo.salvar(usuario)
        return True, "Cadastro realizado com sucesso."
