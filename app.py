import justpy as jp

from infra.repo_memoria import RepositorioMemoria
from services.auth_service import AuthService
from services.cadastro_service import CadastroService


repo = RepositorioMemoria()
cadastro_service = CadastroService(repo)
auth_service = AuthService(repo)


def layout_base(titulo: str) -> tuple[jp.WebPage, jp.Div]:
    wp = jp.WebPage()
    wp.title = titulo
    container = jp.Div(classes="p-4", a=wp)
    jp.Div(text=titulo, classes="text-2xl font-bold mb-4", a=container)
    nav = jp.Div(classes="mb-6 space-x-4", a=container)
    jp.A(text="Cadastro", href="/cadastro", classes="underline text-blue-600", a=nav)
    jp.A(text="Login", href="/login", classes="underline text-blue-600", a=nav)
    return wp, container


def cadastro_page(request):
    wp, container = layout_base("Cadastro")

    form = jp.Form(a=container, classes="space-y-3")
    nome = jp.Input(a=form, placeholder="Nome", name="nome", classes="border p-2 w-64")
    email = jp.Input(a=form, placeholder="Email", name="email", classes="border p-2 w-64")
    senha = jp.Input(a=form, placeholder="Senha", name="senha", type="password", classes="border p-2 w-64")
    resultado = jp.Div(a=form, classes="mt-2")
    jp.Input(a=form, type="submit", value="Cadastrar", classes="border px-4 py-2")

    async def on_submit(self, msg):
        ok, mensagem = cadastro_service.cadastrar(nome.value or "", email.value or "", senha.value or "")
        resultado.text = mensagem
        resultado.classes = "text-green-700" if ok else "text-red-700"
        if ok:
            nome.value = ""
            email.value = ""
            senha.value = ""

    form.on("submit", on_submit)
    return wp


def login_page(request):
    wp, container = layout_base("Login")

    form = jp.Form(a=container, classes="space-y-3")
    email = jp.Input(a=form, placeholder="Email", name="email", classes="border p-2 w-64")
    senha = jp.Input(a=form, placeholder="Senha", name="senha", type="password", classes="border p-2 w-64")
    resultado = jp.Div(a=form, classes="mt-2")
    jp.Input(a=form, type="submit", value="Entrar", classes="border px-4 py-2")

    async def on_submit(self, msg):
        ok, mensagem = auth_service.login(email.value or "", senha.value or "")
        resultado.text = mensagem
        resultado.classes = "text-green-700" if ok else "text-red-700"

    form.on("submit", on_submit)
    return wp


jp.Route("/cadastro", cadastro_page)
jp.Route("/login", login_page)


def main():
    jp.justpy()


if __name__ == "__main__":
    main()
