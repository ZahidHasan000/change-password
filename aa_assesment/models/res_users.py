from odoo import models
from odoo.exceptions import AccessError

class ResUsers(models.Model):
    _inherit = 'res.users'

    def action_change_password_wizard(self):
        print("action_change_password_wizard called")
        self.ensure_one()

        if self.id != self.env.user.id:
            raise AccessError("You can only change your own password!")

        return {
            'name': 'Change Password',
            'type': 'ir.actions.act_window',
            'res_model': 'custom.change.password.wizard',
            'view_mode': 'form',
            'view_id': self.env.ref('aa_assesment.view_change_password_wizard_form').id,
            'target': 'new',
            'context': {'default_user_id': self.id},
        }