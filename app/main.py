import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk
from datetime import datetime

from database import create_table, get_connection
from pdf_generator import gerar_pdf


class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)
        self.set_title("Contrato Fácil")
        self.set_default_size(500, 500)

        create_table()

        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        box.set_margin_top(20)
        box.set_margin_bottom(20)
        box.set_margin_start(20)
        box.set_margin_end(20)

        self.entry_contratante = Gtk.Entry(placeholder_text="Nome do Contratante")
        self.entry_contratado = Gtk.Entry(placeholder_text="Nome do Contratado")
        self.entry_cpf = Gtk.Entry(placeholder_text="CPF ou CNPJ")
        self.entry_valor = Gtk.Entry(placeholder_text="Valor")
        self.entry_descricao = Gtk.Entry(placeholder_text="Descrição do Serviço")

        botao = Gtk.Button(label="Salvar e Gerar PDF")
        botao.connect("clicked", self.on_salvar_clicked)

        box.append(self.entry_contratante)
        box.append(self.entry_contratado)
        box.append(self.entry_cpf)
        box.append(self.entry_valor)
        box.append(self.entry_descricao)
        box.append(botao)

        self.set_child(box)

    def on_salvar_clicked(self, button):
        dados = {
            "contratante": self.entry_contratante.get_text(),
            "contratado": self.entry_contratado.get_text(),
            "cpf_cnpj": self.entry_cpf.get_text(),
            "valor": self.entry_valor.get_text(),
            "descricao": self.entry_descricao.get_text(),
        }

        # Validação simples
        if not all(dados.values()):
            dialog = Gtk.AlertDialog(message="Preencha todos os campos!")
            dialog.show(self)
            return

        # Salvar no Banco de Dados

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO contratos
            (contratante, contratado, cpf_cnpj, valor, descricao, data_criacao)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            dados["contratante"],
            dados["contratado"],
            dados["cpf_cnpj"],
            dados["valor"],
            dados["descricao"],
            datetime.now().isoformat()
        ))
        conn.commit()
        conn.close()

        # Gerar o PDF
        gerar_pdf("contrato_gerado.pdf", dados)

        # Mostrar mensagem de sucesso

        dialog = Gtk.AlertDialog(message="Contrato salvo e PDF gerado com sucesso!")
        dialog.show(self)

        # Limpar campos
        self.entry_contratante.set_text("")
        self.entry_contratado.set_text("")
        self.entry_cpf.set_text("")
        self.entry_valor.set_text("")
        self.entry_descricao.set_text("")

class App(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.everton.contratofacil")

    def do_activate(self):
        win = MainWindow(self)
        win.present()


app = App()
app.run()
