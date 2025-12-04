#-*-coding: utf-8 -*-
import wx
import sqlite3



class Main(wx.Frame):
    def __init__(self, parent, title):
        super(Main, self).__init__(parent, title=title, size=(600, 350))

        panel = wx.Panel(self)

        # Layout de dados de entrada do paciente
        wx.StaticText(panel, label="Nome do Paciente:", pos=(20, 20))
        self.txt_nome = wx.TextCtrl(panel, pos=(150, 20), size=(400, 25))

        wx.StaticText(panel, label="Endereco Completo:", pos=(20, 60))
        self.txt_endereco = wx.TextCtrl(panel, pos=(150, 60), size=(400, 25))

        wx.StaticText(panel, label="Altura (cm):", pos=(20, 100))
        self.txt_altura = wx.TextCtrl(panel, pos=(150, 100), size=(100, 25))

        wx.StaticText(panel, label="Peso (Kg):", pos=(20, 140))
        self.txt_peso = wx.TextCtrl(panel, pos=(150, 140), size=(100, 25))

        # Campo de resultado (area de texto maior)
        self.txt_resultado = wx.TextCtrl(panel, pos=(280, 100), size=(270, 90),
                                         style=wx.TE_MULTILINE | wx.TE_READONLY)

        # layout dos botoes
        btn_calcular = wx.Button(panel, label="Calcular", pos=(120, 230), size=(100, 30))
        btn_reiniciar = wx.Button(panel, label="Reiniciar", pos=(220, 230), size=(100, 30))
        btn_sair = wx.Button(panel, label="Sair", pos=(450, 230), size=(100, 30))

        # eventos
        btn_calcular.Bind(wx.EVT_BUTTON, self.calcular_imc)
        btn_reiniciar.Bind(wx.EVT_BUTTON, self.reiniciar)
        btn_sair.Bind(wx.EVT_BUTTON, self.sair)

        self.Centre()
        self.Show(True)



    def calcular_imc(self, event):
        try:
            nome = self.txt_nome.GetValue()
            endereco = self.txt_endereco.GetValue()
            altura_cm = float(self.txt_altura.GetValue())
            peso = float(self.txt_peso.GetValue())
            altura_m = altura_cm / 100
            imc = peso / (altura_m ** 2)

            if imc < 17:
                classificacao = "Muito abaixo do peso"
            elif imc < 18.5:
                classificacao = "Abaixo do peso"
            elif imc < 25:
                classificacao = "Peso normal"
            elif imc < 30:
                classificacao = "Acima do peso"
            elif imc < 35:
                classificacao = "Obesidade grau I"
            elif imc < 40:
                classificacao = "Obesidade grau II(severa)"
            else:
                classificacao = "Obesidade grau III (morbida)"

            resultado = "Nome: {} \nEndereco: {} \nAltura: {} cm\nPeso: {:.2f}kg\nIMC: {:.2f}\nClassificacao: {}\n".format(nome,endereco,altura_cm,peso,imc,classificacao)
            self.txt_resultado.SetValue(resultado)

            # Inserir no banco corretamente
            cur.execute("INSERT INTO IMC_TABLE (nome, calculo_IMC) VALUES (?, ?)",(nome, imc)            )
            con.commit()

            print("Registro salvo com sucesso!")

        except ValueError:
            wx.MessageBox("Por favor, insira valores numericos validos para altura e peso. E nao use acentos",
                          "Erro", wx.OK | wx.ICON_ERROR)

    def reiniciar(self, event):
        self.txt_nome.SetValue("")
        self.txt_endereco.SetValue("")
        self.txt_altura.SetValue("")
        self.txt_peso.SetValue("")
        self.txt_resultado.SetValue("")

    def sair(self, event):
        self.Close(True)


if __name__ == "__main__":
    con = sqlite3.connect('IMC.db')
    cur = con.cursor()

    sql = 'create table if not exists IMC_TABLE' \
          '(id integer primary key,' \
          'nome varchar(100),' \
          'calculo_IMC real)'
    cur.execute(sql)
    app = wx.App()
    Main(None, title="Calculo do IMC - Indice de Massa Corporal")
    app.MainLoop()