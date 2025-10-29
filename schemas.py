from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login: Optional[Any]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    created_by_user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget: Optional[float]=None
    target_audience: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCampaigns(BaseModel):
    created_by_user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[str]=None
    budget: Optional[float]=None
    target_audience: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    company_name: Optional[str]=None
    lead_score: Optional[int]=None
    priority: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    converted_at: Optional[Any]=None
    is_converted: Optional[int]=None
    is_deleted: Optional[int]=None


class ReadLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    company_name: Optional[str]=None
    lead_score: Optional[int]=None
    priority: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    converted_at: Optional[Any]=None
    is_converted: Optional[int]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class LeadStatusHistory(BaseModel):
    lead_id: Optional[int]=None
    changed_by_user_id: Optional[int]=None
    old_status: Optional[str]=None
    new_status: Optional[str]=None
    change_reason: Optional[str]=None
    created_at: Optional[Any]=None


class ReadLeadStatusHistory(BaseModel):
    lead_id: Optional[int]=None
    changed_by_user_id: Optional[int]=None
    old_status: Optional[str]=None
    new_status: Optional[str]=None
    change_reason: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    activity_date: Optional[Any]=None
    notes: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_successful: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    activity_date: Optional[Any]=None
    notes: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_successful: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostLeadStatusHistory(BaseModel):
    lead_id: Optional[int]=None
    changed_by_user_id: Optional[int]=None
    old_status: Optional[str]=None
    new_status: Optional[str]=None
    change_reason: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadStatusHistoryId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    changed_by_user_id: Optional[int]=None
    old_status: Optional[str]=None
    new_status: Optional[str]=None
    change_reason: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Optional[int]=None
    created_by_user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    budget: Optional[Any]=None
    target_audience: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    company_name: Optional[str]=None
    lead_score: Optional[int]=None
    priority: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    converted_at: Optional[str]=None
    is_converted: Optional[int]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostCampaigns(BaseModel):
    created_by_user_id: Optional[int]=None
    campaign_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[str]=None
    end_date: Optional[str]=None
    status: Optional[str]=None
    budget: Optional[str]=None
    target_audience: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    activity_date: Optional[str]=None
    notes: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_successful: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    lead_id: Optional[int]=None
    user_id: Optional[int]=None
    activity_type: Optional[str]=None
    activity_date: Optional[str]=None
    notes: Optional[str]=None
    duration_minutes: Optional[int]=None
    is_successful: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    last_login: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    last_login: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    campaign_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    source: Optional[str]=None
    status: Optional[str]=None
    company_name: Optional[str]=None
    lead_score: Optional[int]=None
    priority: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    converted_at: Optional[str]=None
    is_converted: Optional[int]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

