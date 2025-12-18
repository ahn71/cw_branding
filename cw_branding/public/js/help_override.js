frappe.ui.toolbar.clear_help_menu = function () {
    // Clear all existing help items
    frappe.ui.toolbar.help_items = [];

    // Add ONLY Keyboard Shortcuts
    frappe.ui.toolbar.add_help_item(__('Keyboard Shortcuts'), function () {
        frappe.ui.keys.show_keyboard_shortcuts();
    });
};
