from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_campaigns(db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_lead_status_history(
    db: Session, raw_data: schemas.PostLeadStatusHistory
):
    lead_id: int = raw_data.lead_id
    changed_by_user_id: int = raw_data.changed_by_user_id
    old_status: str = raw_data.old_status
    new_status: str = raw_data.new_status
    change_reason: str = raw_data.change_reason
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "lead_id": lead_id,
        "created_at": created_at,
        "new_status": new_status,
        "old_status": old_status,
        "change_reason": change_reason,
        "changed_by_user_id": changed_by_user_id,
    }
    new_lead_status_history = models.LeadStatusHistory(**record_to_be_added)
    db.add(new_lead_status_history)
    db.commit()
    db.refresh(new_lead_status_history)
    lead_status_history_inserted_record = new_lead_status_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lead_status_history_inserted_record": lead_status_history_inserted_record
        },
    }
    return res


async def put_lead_status_history_id(
    db: Session, raw_data: schemas.PutLeadStatusHistoryId
):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    changed_by_user_id: int = raw_data.changed_by_user_id
    old_status: str = raw_data.old_status
    new_status: str = raw_data.new_status
    change_reason: str = raw_data.change_reason
    created_at: str = raw_data.created_at

    query = db.query(models.LeadStatusHistory)
    query = query.filter(and_(models.LeadStatusHistory.id == id))
    lead_status_history_edited_record = query.first()

    if lead_status_history_edited_record:
        for key, value in {
            "id": id,
            "lead_id": lead_id,
            "created_at": created_at,
            "new_status": new_status,
            "old_status": old_status,
            "change_reason": change_reason,
            "changed_by_user_id": changed_by_user_id,
        }.items():
            setattr(lead_status_history_edited_record, key, value)

        db.commit()
        db.refresh(lead_status_history_edited_record)

        lead_status_history_edited_record = (
            lead_status_history_edited_record.to_dict()
            if hasattr(lead_status_history_edited_record, "to_dict")
            else vars(lead_status_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lead_status_history_edited_record": lead_status_history_edited_record
        },
    }
    return res


async def delete_lead_status_history_id(db: Session, id: int):

    query = db.query(models.LeadStatusHistory)
    query = query.filter(and_(models.LeadStatusHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lead_status_history_deleted = record_to_delete.to_dict()
    else:
        lead_status_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_status_history_deleted": lead_status_history_deleted},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def put_campaigns_id(db: Session, raw_data: schemas.PutCampaignsId):
    id: int = raw_data.id
    created_by_user_id: int = raw_data.created_by_user_id
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    end_date: datetime.date = raw_data.end_date
    status: str = raw_data.status
    budget: float = raw_data.budget
    target_audience: str = raw_data.target_audience
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "budget": budget,
            "status": status,
            "end_date": end_date,
            "created_at": created_at,
            "start_date": start_date,
            "updated_at": updated_at,
            "description": description,
            "campaign_name": campaign_name,
            "target_audience": target_audience,
            "created_by_user_id": created_by_user_id,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()
        db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    assigned_user_id: int = raw_data.assigned_user_id
    campaign_id: int = raw_data.campaign_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    source: str = raw_data.source
    status: str = raw_data.status
    company_name: str = raw_data.company_name
    lead_score: int = raw_data.lead_score
    priority: str = raw_data.priority
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    converted_at: str = raw_data.converted_at
    is_converted: int = raw_data.is_converted
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "source": source,
        "status": status,
        "priority": priority,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "lead_score": lead_score,
        "updated_at": updated_at,
        "campaign_id": campaign_id,
        "company_name": company_name,
        "converted_at": converted_at,
        "is_converted": is_converted,
        "assigned_user_id": assigned_user_id,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def get_lead_status_history(db: Session):

    query = db.query(models.LeadStatusHistory)

    lead_status_history_all = query.all()
    lead_status_history_all = (
        [new_data.to_dict() for new_data in lead_status_history_all]
        if lead_status_history_all
        else lead_status_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_status_history_all": lead_status_history_all},
    }
    return res


async def delete_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def post_campaigns(db: Session, raw_data: schemas.PostCampaigns):
    created_by_user_id: int = raw_data.created_by_user_id
    campaign_name: str = raw_data.campaign_name
    description: str = raw_data.description
    start_date: str = raw_data.start_date
    end_date: str = raw_data.end_date
    status: str = raw_data.status
    budget: str = raw_data.budget
    target_audience: str = raw_data.target_audience
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "budget": budget,
        "status": status,
        "end_date": end_date,
        "created_at": created_at,
        "start_date": start_date,
        "updated_at": updated_at,
        "description": description,
        "campaign_name": campaign_name,
        "target_audience": target_audience,
        "created_by_user_id": created_by_user_id,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    activity_date: str = raw_data.activity_date
    notes: str = raw_data.notes
    duration_minutes: int = raw_data.duration_minutes
    is_successful: int = raw_data.is_successful
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "notes": notes,
        "lead_id": lead_id,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "activity_date": activity_date,
        "activity_type": activity_type,
        "is_successful": is_successful,
        "duration_minutes": duration_minutes,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    lead_id: int = raw_data.lead_id
    user_id: int = raw_data.user_id
    activity_type: str = raw_data.activity_type
    activity_date: str = raw_data.activity_date
    notes: str = raw_data.notes
    duration_minutes: int = raw_data.duration_minutes
    is_successful: int = raw_data.is_successful
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "lead_id": lead_id,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "activity_date": activity_date,
            "activity_type": activity_type,
            "is_successful": is_successful,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    last_login: str = raw_data.last_login

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "status": status,
        "role_id": role_id,
        "username": username,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "last_login": last_login,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    last_login: str = raw_data.last_login

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "status": status,
            "role_id": role_id,
            "username": username,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "last_login": last_login,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def get_campaigns_id(db: Session, id: int):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    assigned_user_id: int = raw_data.assigned_user_id
    campaign_id: int = raw_data.campaign_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    source: str = raw_data.source
    status: str = raw_data.status
    company_name: str = raw_data.company_name
    lead_score: int = raw_data.lead_score
    priority: str = raw_data.priority
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    converted_at: str = raw_data.converted_at
    is_converted: int = raw_data.is_converted
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "source": source,
            "status": status,
            "priority": priority,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "lead_score": lead_score,
            "updated_at": updated_at,
            "campaign_id": campaign_id,
            "company_name": company_name,
            "converted_at": converted_at,
            "is_converted": is_converted,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def get_lead_status_history_id(db: Session, id: int):

    query = db.query(models.LeadStatusHistory)
    query = query.filter(and_(models.LeadStatusHistory.id == id))

    lead_status_history_one = query.first()

    lead_status_history_one = (
        (
            lead_status_history_one.to_dict()
            if hasattr(lead_status_history_one, "to_dict")
            else vars(lead_status_history_one)
        )
        if lead_status_history_one
        else lead_status_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lead_status_history_one": lead_status_history_one},
    }
    return res
