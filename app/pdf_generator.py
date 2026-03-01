from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from datetime import datetime


def gerar_pdf(caminho_arquivo, dados):
    doc = SimpleDocTemplate(caminho_arquivo)
    elements = []

    styles = getSampleStyleSheet()

    elements.append(Paragraph("CONTRATO DE PRESTAÇÃO DE SERVIÇOS", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    texto = f"""
    Contratante: {dados['contratante']}<br/>
    Contratado: {dados['contratado']}<br/>
    CPF/CNPJ: {dados['cpf_cnpj']}<br/>
    Valor: R$ {dados['valor']}<br/>
    Data: {datetime.now().strftime('%d/%m/%Y')}<br/><br/>
    Descrição do Serviço:<br/>
    {dados['descricao']}
    """

    elements.append(Paragraph(texto, styles["Normal"]))
    elements.append(Spacer(1, 0.5 * inch))

    elements.append(Paragraph("Assinatura: ____________________________", styles["Normal"]))

    doc.build(elements)
