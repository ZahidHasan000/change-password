# change-password
Odoo Custom Change Password Module
Description

This module adds a custom "Change Password" functionality for users in Odoo. It allows a user to securely change their password via a wizard from the user form view. After changing the password, the user is automatically logged out, ensuring security.

Features

Secure password change wizard.

Current password validation before update.

Password confirmation check to prevent mismatch.

Works only for the logged-in user.

Automatic logout after password change.

Custom button added in the user form view.

Compatible with Odoo 17.

Models & Structure
1. custom.change.password.wizard (Transient Model)

Purpose: Handle the change password form.

Fields:

user_id: Many2one link to res.users (default current user)

current_password: Char, required

new_password: Char, required

confirm_password: Char, required

Constraints: new_password and confirm_password must match.

Methods:

_check_match: Raises ValidationError if passwords do not match.

action_change_password: Validates current password, updates password, and logs user out.

2. Extension of res.users

Method: action_change_password_wizard

Opens the wizard form for the current user.

Prevents changing other users' passwords.

Views
1. User Form Extension

Button Custom Change Password added in the header of the user form.

Calls action_change_password_wizard.

2. Wizard Form

Fields: Current Password, New Password, Confirm Password

Footer Buttons:

Change Password: Calls action_change_password

Cancel: Closes the wizard

Warning: Logs out user immediately after password change.

JavaScript Integration

Optional integration for user menu item (front-end web interface) to open the wizard via menu:


Process of the Code

User clicks "Custom Change Password" button in their user form.

Wizard opens with:

Current password field

New password field

Confirm password field

User enters passwords:

new_password and confirm_password must match.

current_password is validated against the existing credentials.

Password is updated using user_id.write({'password': new_password}).

User is logged out using ir.actions.act_url to /web/session/logout.

If validation fails at any step, an error message is shown:

Password mismatch → ValidationError

Incorrect current password → ValidationError

Attempt to change another user’s password → UserError