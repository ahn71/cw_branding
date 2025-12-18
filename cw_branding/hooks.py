app_name = "cw_branding"
app_title = "CW Branding"
app_publisher = "Codeware Ltd"
app_description = "Base UI branding and icons"
app_email = "nayem.codeware@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "cw_branding",
# 		"logo": "/assets/cw_branding/logo.png",
# 		"title": "CW Branding",
# 		"route": "/cw_branding",
# 		"has_permission": "cw_branding.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/cw_branding/css/cw_branding.css"
# app_include_js = "/assets/cw_branding/js/cw_branding.js"

# include js, css files in header of web template
# web_include_css = "/assets/cw_branding/css/cw_branding.css"
# web_include_js = "/assets/cw_branding/js/cw_branding.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "cw_branding/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "cw_branding/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "cw_branding.utils.jinja_methods",
# 	"filters": "cw_branding.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "cw_branding.install.before_install"
# after_install = "cw_branding.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "cw_branding.uninstall.before_uninstall"
# after_uninstall = "cw_branding.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "cw_branding.utils.before_app_install"
# after_app_install = "cw_branding.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "cw_branding.utils.before_app_uninstall"
# after_app_uninstall = "cw_branding.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "cw_branding.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"cw_branding.tasks.all"
# 	],
# 	"daily": [
# 		"cw_branding.tasks.daily"
# 	],
# 	"hourly": [
# 		"cw_branding.tasks.hourly"
# 	],
# 	"weekly": [
# 		"cw_branding.tasks.weekly"
# 	],
# 	"monthly": [
# 		"cw_branding.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "cw_branding.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "cw_branding.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "cw_branding.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["cw_branding.overrides.apps_permission.block_apps_page"]
# after_request = ["cw_branding.utils.after_request"]

# Job Events
# ----------
# before_job = ["cw_branding.utils.before_job"]
# after_job = ["cw_branding.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"cw_branding.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
website_context = {
   "splash_image": "/assets/cw_branding/images/splash_logo.png",
    "favicon": "/assets/cw_branding/images/favicon.ico",
}
app_include_js = [
    "/assets/cw_branding/js/help_override.js"
]
