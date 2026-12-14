# -*- coding: utf-8 -*-
# from odoo import http


# class Modulo-gimnasio(http.Controller):
#     @http.route('/modulo-gimnasio/modulo-gimnasio', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/modulo-gimnasio/modulo-gimnasio/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('modulo-gimnasio.listing', {
#             'root': '/modulo-gimnasio/modulo-gimnasio',
#             'objects': http.request.env['modulo-gimnasio.modulo-gimnasio'].search([]),
#         })

#     @http.route('/modulo-gimnasio/modulo-gimnasio/objects/<model("modulo-gimnasio.modulo-gimnasio"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('modulo-gimnasio.object', {
#             'object': obj
#         })

