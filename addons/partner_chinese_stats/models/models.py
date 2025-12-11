# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import date

class partner_chinese_stats(models.Model):
    _inherit = 'res.partner'

    f_nac = fields.Date(
        string='Fecha nacimiento'
    )

    edad = fields.Integer(
        string='Edad',
        compute='_calcular_edad',
        store=True,
        readonly=True
    )
  #
    signo_chino = fields.Char(
        string='Signo chinito',
        compute='_calcular_chinada',
        store=True,
        readonly=True
    )

    codigo_socio = fields.Char(
        string='Codigo socio'
    )

    nivel_fidelidad = fields.Char(
        string='Nivel fidelidad',
        compute='_calcular_nivel_fidelidad',
        store=True,
        readonly=True
    )

    @api.depends('f_nac')
    def _calcular_edad(self):
        for record in self:
            if record.f_nac:
                hoy = date.today()
                record.edad = hoy.year - record.f_nac.year - ((hoy.month, hoy.day) < (record.f_nac.month, record.f_nac.day))
            else:
                record.edad = 0

    @api.depends('f_nac')
    def _calcular_chinada(self):
        animales = ['Rata', 'Buey', 'Tigre', 'Conejo', 'Dragón', 'Serpiente',
                    'Caballo', 'Cabra (CR7)', 'Mono', 'Gallo', 'Perro', 'Cerdo']

        for record in self:
            if record.f_nac:
                ano = record.f_nac.year
                indice = (ano - 1900) % 12
                record.signo_chino = animales[indice]
            else:
                record.signo_chino = "Sin signo"

    @api.depends('codigo_socio')
    def _calcular_nivel_fidelidad(self):
        for record in self:
            if not record.codigo_socio:
                record.nivel_fidelidad = "Estandar"

            elif record.codigo_socio.startswith(('G','g')):
                record.nivel_fidelidad = "Oro"

            else:
                record.nivel_fidelidad = "Premium"