from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.employee_service import EmployeeService

employees_bp = Blueprint("employees", __name__, url_prefix="/api/v1/employees")

service = EmployeeService()


@employees_bp.route("", methods=["GET"])
@jwt_required()
def get_all_employees():
    employees = service.get_all()
    return jsonify([emp.__dict__ for emp in employees]), 200


@employees_bp.route("/<emp_id>", methods=["GET"])
@jwt_required()
def get_employee(emp_id):
    employee = service.get_by_id(emp_id)
    if not employee:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify(employee.__dict__), 200


@employees_bp.route("", methods=["POST"])
@jwt_required()
def create_employee():
    data = request.get_json()
    employee = service.create(data)
    return jsonify(employee.__dict__), 201


@employees_bp.route("/<emp_id>", methods=["PUT"])
@jwt_required()
def update_employee(emp_id):
    data = request.get_json()
    updated = service.update(emp_id, data)
    if not updated:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify(updated.__dict__), 200


@employees_bp.route("/<emp_id>", methods=["DELETE"])
@jwt_required()
def delete_employee(emp_id):
    deleted = service.delete(emp_id)
    if not deleted:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify({"message": "Employee deleted"}), 200