# Vamos gerar o PDF usando a biblioteca fpdf.
# Caso não esteja instalada, você pode instalá-la com: pip install fpdf

from fpdf import FPDF

# Criação de uma classe customizada para o PDF
class PDF(FPDF):
    def header(self):
        # Cabeçalho com o título centralizado
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Planner Capilar 2C/3A', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        # Rodapé com número da página
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

# Instancia o objeto PDF e configura página
pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_font('Arial', '', 12)

# Conteúdo do planner capilar
conteudo = """\
PLANNER CAPILAR – 4 SEMANAS (HNC)
Para cabelos entre ondulado e cacheado (2C a 3A)
Produtos acessíveis, veganos e equilibrados
Frequência: 2 tratamentos por semana + finalização leve e day after com borrifador

LEGENDAS:
H  = Hidratação: repõe água, dá brilho e leveza
N  = Nutrição: combate o frizz, define, evita ressecamento
R  = Reconstrução: fortalece fios, ajuda no crescimento
DF = Day After: borrifador com água + leave-in leve
FIN= Finalização: pós-lavagem com creme/gel leve para modelar

SEMANA 1
-----------
Segunda-feira: Hidratação
   Produto: Skala Babosa (deixar agir por 15-20 minutos)
Quinta-feira: Nutrição
   Produto: Skala Argan ou Mais Cachos
Day After (quando necessário):
   Produto: Borrifador com Yamasterol ou Salon Line diluído

SEMANA 2
-----------
Terça-feira: Hidratação
   Produto: Skala Babosa (pode adicionar um pouquinho de mel, se desejar)
Sexta-feira: Reconstrução
   Produto: Máscara + gelatina incolor (1x ao mês)
Day After (quando necessário):
   Produto: Borrifador com Yamasterol ou Salon Line leve

SEMANA 3
-----------
Segunda-feira: Nutrição
   Produto: Skala Mais Cachos + uma pequena quantidade de óleo vegetal
Quinta-feira: Hidratação
   Produto: Skala Babosa (pode ser combinada com pantenol)
Day After (quando necessário):
   Produto: Borrifador com um pouco de leave-in leve

SEMANA 4
-----------
Terça-feira: Hidratação
   Produto: Skala Babosa
Sexta-feira: Nutrição
   Produto: Skala Argan + algumas gotas de óleo de rícino nas pontas
Day After (quando necessário):
   Produto: Misturinha com água + leave-in leve no spray

FINALIZAÇÃO PADRÃO (após cada lavagem)
----------------------------------------
1. Remova o excesso de água com uma toalha de algodão ou camiseta.
2. Aplique uma pequena quantidade de leave-in (ex.: Salon Line #Tô de Cacho Leve ou Yamasterol).
3. Faça fitagem leve ou amasse os fios para formar os cachos/ondas.
4. Se desejar, utilize um difusor em temperatura morna ou fria.
5. Finalize aplicando 2 a 3 gotas de óleo nas pontas para controle de frizz.

DICAS PARA CRESCIMENTO SAUDÁVEL
--------------------------------
- Utilize touca ou fronha de cetim ao dormir.
- Evite pentear o cabelo seco.
- Massageie o couro cabeludo por cerca de 2 minutos durante o banho para estimular a circulação.
- Realize cortes de manutenção a cada 3 a 4 meses para evitar pontas duplas.
"""

# Adiciona o conteúdo ao PDF
pdf.multi_cell(0, 10, conteudo)

# Salva o arquivo PDF
pdf_file = "/mnt/data/Planner_Capilar_2C_3A.pdf"
pdf.output(pdf_file)
print(f"PDF gerado com sucesso: {pdf_file}")
