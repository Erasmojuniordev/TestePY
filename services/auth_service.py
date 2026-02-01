class AuthService:
    def __init__(self, repo):
        self.repo = repo

    def login(self, email: str, senha: str) -> tuple[bool, str]:
        usuario = self.repo.obter_por_email(email)
        if usuario is None:
            return False, "Email nao encontrado."

        if not usuario.checar_senha(senha):
            return False, "Senha invalida."

        return True, f"Bem-vindo, {usuario.get_nome()}!"
