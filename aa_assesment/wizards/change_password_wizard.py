from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class ChangePasswordWizard(models.TransientModel):
    _name = 'custom.change.password.wizard'
    _description = 'Change Password Wizard'

    user_id = fields.Many2one(
        'res.users',
        required=True,
        default=lambda self: self.env.user
    )
    current_password = fields.Char(required=True)
    new_password = fields.Char(required=True)
    confirm_password = fields.Char(required=True)

    @api.constrains('new_password', 'confirm_password')
    def _check_match(self):
        for r in self:
            if r.new_password != r.confirm_password:
                raise ValidationError("Passwords do not match")

    def action_change_password(self):
        self.ensure_one()

        if self.user_id != self.env.user:
            raise UserError("You can only change your own password")

        # Validate current password
        try:
            self.env.user._check_credentials(self.current_password, {'interactive': True})
        except Exception:
            raise ValidationError("Current password is incorrect")

        # Update password
        self.user_id.write({'password': self.new_password})

        # Redirect to logout page (safe and works in Odoo 17)
        return {
            'type': 'ir.actions.act_url',
            'url': '/web/session/logout',
            'target': 'self',
        }
