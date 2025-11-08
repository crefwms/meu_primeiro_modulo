from odoo import models, fields

class MeuModelo(models.Model):
    _name = 'meu.modelo'
    _description = 'Modelo de Teste'

    name = fields.Char('Nome', required=True)
    valor = fields.Float('Valor')