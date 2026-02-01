from domain.usuario import Usuario


class RepoUsuariosMemoria:
    def __init__(self):
        self._usuarios_por_email: dict[str, Usuario] = {}

    def _normalizar_email(self, email: str) -> str:
        return email.strip().lower()

    def salvar(self, usuario: Usuario) -> None:
        email = self._normalizar_email(usuario.get_email())
        self._usuarios_por_email[email] = usuario

    def obter_por_email(self, email: str) -> Usuario | None:
        chave = self._normalizar_email(email)
        return self._usuarios_por_email.get(chave)

    def listar(self) -> list[Usuario]:
        return list(self._usuarios_por_email.values())


# Compatibilidade com imports existentes
RepositorioMemoria = RepoUsuariosMemoria
