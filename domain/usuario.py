class Usuario:
    def __init__(self, id: str, nome: str, email: str, senha_hash: str):
        self._id = id
        self._nome = nome
        self._email = email
        self._senha_hash = senha_hash
        self.validar()

    def get_nome(self) -> str:
        return self._nome

    def get_email(self) -> str:
        return self._email

    def validar(self) -> None:
        if not self._nome or not self._nome.strip():
            raise ValueError("Nome obrigatorio.")
        if "@" not in self._email:
            raise ValueError("Email invalido.")

    def validar_senha_minima(self, senha_plana: str) -> bool:
        return bool(senha_plana) and len(senha_plana) >= 6

    def checar_senha(self, senha_plana: str) -> bool:
        return senha_plana == self._senha_hash
