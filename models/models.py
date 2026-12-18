# -*- coding: utf-8 -*-

from odoo import models, fields, api


# class modulo-gimnasio(models.Model):
#     _name = 'modulo-gimnasio.modulo-gimnasio'
#     _description = 'modulo-gimnasio.modulo-gimnasio'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

class GimnasioSocio(models.Model):
    _name = 'gimnasio.socio'
    _description = 'Socio del gimnasio'

    _sql_constraints = [
        ("dni_unico", "UNIQUE(dni)", "El campo de DNI tiene que ser único"),
    ]
    partner_id = fields.Many2one(
        "res.partner",
        string="Contacto",
        required=True,
        ondelete="restrict",
    )
    dni = fields.Char(string="DNI", required=True)
    estado = fields.Selection(
        selection=[
            ('activo', 'Activo'),
            ('inactivo', 'Inactivo'),
        ], 
        string = "Estado",
        default= "activo",
        required = True
    )
    fecha_alta = fields.Date(string="Fecha de alta", required=True)


class GimnasioEntrenador(models.Model):
    _name = 'gimnasio.entrenador'
    _description = 'Entrenador del gimnasio'

    _sql_constraints = [
        ("dni_unico", "UNIQUE(dni)", "El campo de DNI tiene que ser único"),
    ]
    partner_id = fields.Many2one(
        "res.partner",
        string="Contacto",
        required=True,
        ondelete="restrict",
    )
    dni = fields.Char(string="DNI", required=True)

    currency_id = fields.Many2one(
    "res.currency",
    default=lambda self: self.env.company.currency_id,
    )
    precio = fields.Monetary(string = "Precio por sesión", currency_field="currency_id", required= True)
    fecha_alta = fields.Date(string="Fecha de alta", required=True)