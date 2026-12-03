from flask import Blueprint
from app.auth import login_required, admin_required
from app.controllers.user_controller import UserController

user_bp = Blueprint("users", __name__)

user_bp.add_url_rule("/admin/users", view_func=login_required(admin_required(UserController.list_users)), methods=["GET"])
user_bp.add_url_rule("/admin/users/<int:user_id>/role", view_func=login_required(admin_required(UserController.toggle_role)), methods=["POST"])
user_bp.add_url_rule("/admin/users/<int:user_id>/delete", view_func=login_required(admin_required(UserController.delete_user)), methods=["POST"])
