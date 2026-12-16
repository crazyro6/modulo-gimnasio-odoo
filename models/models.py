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
    name = fields.Char(string = "Nombre", required = True)
    surname = fields.Char(string="Apellido", required=True)
    dni = fields.Char(string="DNI", required=True)
    email = fields.Char(string="Email", required=True)
    phone = fields.Char(string="Teléfono", required=True)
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

