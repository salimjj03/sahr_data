#!/usr/bin/env python3
"""

"""

from api.v1.views import app_view, transactions, balance
from flask import request, jsonify

from modules.data_plan_type import DataPlanType
from modules.network import Network
from modules.user import User
from modules.admin import Admin
from modules.transaction import Transaction
from modules.notifications import Notification
from modules.platform import Platform
from modules.engine.db import Db
from datetime import datetime
from modules.activity_log import Activity
from modules.analysis import Analysis
from modules.api import Api
from modules.data_paln_id import DataPlanId
import uuid
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import desc, or_
import requests
import json


@app_view.route("/funding", methods=["POST"], strict_slashes=False)
@jwt_required()
def funding():
    """

    :return:
    """

    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401

    if request.method == "POST":
        data = request.get_json()
        if data is None or data == "":
            return jsonify({"status": "error", "message": "Empty Form"}), 400
        
        platform = json.dumps(Platform.get_request_info(request).get("location"))
        
        user_name = data.get("user_name")
        user = Db.db_session.query(User).filter_by(user_name=user_name).first()
        if user is None:
            return jsonify({"status": "error", "message": "Invalid user name"}), 400

        amount = data.get("amount")
        type = data.get("type")
        if type == "bundle":
            bundle_type = data.get("bundle")
            balance = user.to_dict().get(bundle_type)
            if data.get("method") == "fund":
                new_balance = balance + float(amount)
                setattr(user, data.get("bundle"), new_balance)
            else:
                new_balance = balance - float(amount)
                setattr(user, data.get("bundle"), new_balance)
        elif type == "wallet":
            balance = user.balance
            if data.get("method") == "fund":
                new_balance = balance + int(data.get("amount"))
            elif data.get("method") == "deduct":
                new_balance = balance - int(data.get("amount"))
            user.update(**{"balance": new_balance})
        # try:

        transaction = {
            "t_type": data.get("method").upper(),
            "t_disc": "MANUAL WALLET FUNDING",
            "t_date": datetime.utcnow(),
            "details": "successful",
            "user_name": user_name,
            "amount": amount if type == "wallet" else "{} GB".format(amount),
            "amount_before": balance if type == "wallet" else "{} GB".format(balance),
            "amount_after": new_balance if type == "wallet" else "{} GB".format(new_balance),
            "status": "successful",
            "ref": str(uuid.uuid4()),
            "channel": data.get("method").upper(),
            "platform": platform,
            "rtr": "Manual Funding was successful"
        }

        fund_transaction = Transaction(**transaction)
        Db.db_session.add(fund_transaction)
        Db.db_session.commit()
        return jsonify({
            "status": "success",
            "message": "{} was successful".format(data.get("method"))
        }), 201

@app_view.route("/notification", methods=["POST", "GET"], strict_slashes=False)
@app_view.route("/notification/<notification_id>", methods=["DELETE"], strict_slashes=False)
@jwt_required()
def notification(notification_id=None):
    """

    """
    
    


    user_name = get_jwt_identity()
    user = Db.db_session.query(Admin).filter_by(user_name=user_name).first()
    if user is None:
        return jsonify({"status": "error", "message": "Un authorize"})
    if request.method == "POST":
        if Admin.role_validation("admin") is False:
            return jsonify({"status": "error", "message": "not allowed"}), 401
        data = request.get_json()
        new_notification = Notification(**data)
        Db.db_session.add(new_notification)
        Db.db_session.commit()
        return jsonify({"status": "success", "message": "Notification added successfully"})


    if request.method == "GET":
        notifications = Db.db_session.query(Notification).order_by(desc(Notification.created_at))
        notifications_dict = [ n.to_dict() for n in notifications ]
        return jsonify(notifications_dict), 200

    if request.method == "DELETE":
        notification = Db.db_session.query(Notification).filter_by(id=notification_id).first()
        notification.delete()
        return jsonify({"message": "Record deleted successfully", "status": "success"})
        
        
@app_view.route("/password_reset", methods={"PUT"}, strict_slashes=False)
@jwt_required()
def password_reset():
    """

    :return:
    """

    
    if request.method == "PUT":
        data = request.get_json()
        if data is None or data == "":
            return jsonify({"status": "error", "message": "empty Form"}), 400

        user_name = get_jwt_identity()
        user = Db.db_session.query(Admin).filter_by(user_name=user_name).first()
        if data.get("password") != "" and data.get("password") is not None:
            data["password"] = user.encrypt_password(data.get("password"))
            #return jsonify({"status": "success", "message": data.get("password")})
        try:
            user.update(**data)
            return jsonify({"status": "success", "message": "Record updated successfully"}), 201
        except:
            return jsonify({"status": "error", "message": "Server error"}), 500


@app_view.route("/admin_dashboard_data", methods=["GET"], strict_slashes=False)
@jwt_required()
def admin_dashboard_data():
    """

    :return:
    """

    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401
    if request.method == "GET":
        all_user = Db.all("User")
        transactions_data = Db.all("Transaction")
        transactions_dict = [t.to_dict() for t in transactions_data]
        users = []
        commission = 0
        bundle_summary = {
            "mtn_sme_bundle": 0,
            "mtn_cg_bundle": 0,
            "airtel_cg_bundle": 0,
            "glo_cg_bundle": 0,
            "mobile_cg_bundle": 0
        }
        
        platform_data = Db.db_session.query(Platform).filter_by(platform_id=1).first()
        api_token = platform_data.to_dict().get("api_token") if platform_data is not None else None
        for u in all_user:
            users.append({"balance": u.balance, "suspended": u.suspended})
            bundle_summary["mtn_sme_bundle"] += u.mtn_sme_bundle
            bundle_summary["mtn_cg_bundle"] += u.mtn_cg_bundle
            bundle_summary["airtel_cg_bundle"] += u.airtel_cg_bundle
            bundle_summary["glo_cg_bundle"] += u.glo_cg_bundle
            bundle_summary["mobile_cg_bundle"] += u.mobile_cg_bundle
            commission += u.commission
        api_user = None
        if api_token is not None:
            url = "https://sahrvtu.com/api/v1/user_dashboard"
            headers = { 'Authorization': "Bearer {}".format(api_token)}
            try:
                res = requests.get(
                    url,
                    headers=headers
                )
                if res.status_code == 200:
                    api_user = res.json()
            except:
                pass
        result = {
            "transactions": transactions_dict,
            "users": users,
            "api_user": api_user,
            "bundle_summary": bundle_summary,
            "commission": commission
        }
        return jsonify(result)
        
        
@app_view.route("/activity_log", methods=["GET"], strict_slashes=False)
@jwt_required()
def activity():
    """

    :return:
    """

    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401

    
    activity_logs = Db.db_session.query(Activity).order_by(desc(Activity.created_at)).all()

    json_data = [t.to_dict() for t in activity_logs]
    return jsonify(json_data), 200


@app_view.route("/api", methods=["GET"], strict_slashes=False)
@jwt_required()
def api():
    """

    :return:
    """

    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401

    if request.method == "GET":
        apis = Db.db_session.query(Api).order_by(Api.created_at).all()

        json_data = [a.to_dict() for a in apis]
        return jsonify(json_data), 200


@app_view.route("/platform", methods=["GET", "POST", "PUT", "DELETE"], strict_slashes=False)
@app_view.route("/platform/<plan_id>", methods=["GET", "POST", "PUT", "DELETE"], strict_slashes=False)
@jwt_required()
def platform(plan_id=None):
    """

    :return:
    """

    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401

    if request.method == "GET":
        platforms = Db.db_session.query(
            Platform, Api.name
        ).join(
            Api, Api.api_id == Platform.api_type
        ).order_by(
            Platform.created_at
        ).all()

        ls = []
        for p, name in platforms:
            obj = p.to_dict()
            obj["api_type_name"] = name
            ls.append(obj)

        return jsonify(ls), 200

    if request.method == "PUT":
        data = request.get_json()
        if data is None or data == "":
            return jsonify({"status": "error", "message": "Empty Form"}), 400

        # api_token = data.get("api_token")
        # if api_token is None:
        #     return jsonify({"status": "error", "message": "Api token missing"}), 400

        p_id = data.get("id")
        if p_id is None:
            return jsonify({"status": "error", "message": "Id missing"}), 400

        api_url = data.get("api_url")
        if api_url is None:
            return jsonify({"status": "error", "message": "Api url missing"}), 400

        name = data.get("name")
        if name is None:
            return jsonify({"status": "error", "message": "Api name missing"}), 400

        # api_type = data.get("api_type")
        # if api_type is None:
        #     return jsonify({"status": "error", "message": "Api type missing"}), 400

        p = Db.db_session.query(Platform).filter_by(id=p_id).first()
        if p is None:
            return jsonify({"status": "error", "message": "Invalid iD"}), 400

        try:
            p.update(**{"api_url": api_url, "name": name})
            return jsonify({"status": "success", "message": "{} updated successfully".format(name)}), 200
        except:
            return jsonify({"status": "error", "message": "Server error"}), 501

    if request.method == "POST":
        data = request.get_json()
        if data is None or data == "":
            return jsonify({"status": "error", "message": "Empty Form"}), 400

        api_token = data.get("api_token")
        if api_token is None:
            return jsonify({"status": "error", "message": "Api token missing"}), 400

        api_url = data.get("api_url")
        if api_url is None:
            return jsonify({"status": "error", "message": "Api url missing"}), 400

        name = data.get("name")
        if name is None:
            return jsonify({"status": "error", "message": "Api name missing"}), 400

        api_type = data.get("api_type")
        if api_type is None:
            return jsonify({"status": "error", "message": "Api type missing"}), 400

        if Db.db_session.query(Platform).filter(
            or_(
                Platform.api_token==api_token,
                Platform.api_url==api_url
            )
        ).first() is not None:
            return jsonify({"status": "error", "message": "Api token or Api url exist"}), 400

        # try:
        networks = Db.db_session.query(Network).all()
        data_plan_types = Db.db_session.query(DataPlanType).all()
        new_platform = Platform(**data)
        new_platform.platform_id = uuid.uuid4()
        platform_id = new_platform.platform_id
        new_platform.save()
        for network in networks:
            for data_plan_type in data_plan_types:
                if data_plan_type.network_id == network.network_id:
                    new_plan_id = DataPlanId(
                        **{
                            "platform_id": platform_id,
                            "network_id": network.network_id,
                            "plan_type_id": data_plan_type.id
                        }
                    )
                    Db.db_session.add(new_plan_id)
        Db.db_session.commit()
        return jsonify({"status": "success", "message": "{} add successfully".format(name)}), 200
        # except:
        #     return jsonify({"status": "error", "message": "Server error"}), 501

    if request.method == "DELETE":
        if plan_id is None:
            return jsonify({"status": "error", "message": "provide id"}), 400

        plat = Db.db_session.query(Platform).filter_by(id=plan_id).first()
        if plat is None:
            return jsonify({"status": "error", "message": "Invalid ID"}), 400
        try:
            plat.delete()
            return jsonify({"status": "success", "message": "Platform deleted successfully"}), 200
        except:
            return jsonify({"status": "error", "message": "Server error"}), 500


@app_view.route("/analysis", methods=["GET", "PUT"], strict_slashes=False)
@jwt_required()
def analysis():
    """

    :return:
    """
    
    if Admin.role_validation("admin") is False:
        return jsonify({"status": "error", "message": "not allowed"}), 401
    
    if request.method == "PUT":
        data = request.get_json()
        if data is None or data == "":
            return jsonify({"status": "error", "message": "empty Form"}), 400

        analysis = Db.db_session.query(Analysis).filter_by(id=data.get("id")).first()
        if analysis is None:
            return jsonify({"status": "success", "message": "invalid id"}), 400
        try:
            analysis.update(**data)
            return jsonify({"status": "success", "message": "Record updated successfully"}), 201
        except:
            return jsonify({"status": "error", "message": "Server error"}), 500
    

    
    analysis = Db.db_session.query(Analysis).order_by(desc(Analysis.created_at)).all()

    json_data = [t.to_dict() for t in analysis]
    return jsonify(json_data), 200
    
    
    