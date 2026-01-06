import { registry } from "@web/core/registry";

registry.category("user_menuitems").add("change_password", {
    type: "item",
    description: "Change Password",
    sequence: 50,
    callback: async (env) => {
        const action = await env.services.orm.call(
            "res.users",
            "action_change_password_wizard",
            [[env.services.user.userId]]
        );
        env.services.action.doAction(action);
    },
});