from flask import g, flash, redirect, url_for, request
from app.controllers.base_controller import BaseController
from app.models.user import UserModel


class UserController(BaseController):
    """Admin user management logic."""

    @classmethod
    def list_users(cls):
        users = UserModel.list_all()
        return cls.render("admin_users.html", users=users, active_nav="profile")

    @classmethod
    def toggle_role(cls, user_id: int):
        if user_id == g.current_user["id"]:
            flash("You cannot change your own active admin role.", "error")
            return redirect(url_for("users.list_users"))
        target = UserModel.find_by_id(user_id)
        if not target:
            flash("User account not found.", "error")
            return redirect(url_for("users.list_users"))
        new_role = "user" if target["role"] == "admin" else "admin"
        UserModel.update_role(user_id, new_role)
        flash(f"Updated {target['name']} role to {new_role}.", "success")
        return redirect(url_for("users.list_users"))

    @classmethod
    def delete_user(cls, user_id: int):
        if user_id == g.current_user["id"]:
            flash("Use Profile Settings to delete your own account.", "error")
            return redirect(url_for("users.list_users"))
        UserModel.delete_by_id(user_id)
        flash("User account deleted.", "info")
        return redirect(url_for("users.list_users"))
