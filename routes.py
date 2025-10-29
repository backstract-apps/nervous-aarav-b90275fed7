from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import clerk_authentication_clerk_authentication_package_group_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/campaigns/')
async def get_campaigns(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_campaigns(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/lead_status_history/')
async def post_lead_status_history(raw_data: schemas.PostLeadStatusHistory, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_lead_status_history(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/lead_status_history/id/')
async def put_lead_status_history_id(raw_data: schemas.PutLeadStatusHistoryId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_lead_status_history_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/lead_status_history/id/')
async def delete_lead_status_history_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_lead_status_history_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/activities/')
async def get_activities(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_activities(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/roles/id/')
async def put_roles_id(raw_data: schemas.PutRolesId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_roles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/campaigns/id/')
async def put_campaigns_id(raw_data: schemas.PutCampaignsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_campaigns_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/roles/id/')
async def delete_roles_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/leads/')
async def post_leads(raw_data: schemas.PostLeads, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_leads(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/leads/id/')
async def delete_leads_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_leads_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/lead_status_history/')
async def get_lead_status_history(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_lead_status_history(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/campaigns/id/')
async def delete_campaigns_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/campaigns/')
async def post_campaigns(raw_data: schemas.PostCampaigns, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_campaigns(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/leads/')
async def get_leads(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_leads(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/activities/')
async def post_activities(raw_data: schemas.PostActivities, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_activities(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/activities/id/')
async def put_activities_id(raw_data: schemas.PutActivitiesId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_activities_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/activities/id/')
async def delete_activities_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_activities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/')
async def get_roles(db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_roles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/leads/id/')
async def get_leads_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_leads_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/activities/id/')
async def get_activities_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_activities_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/campaigns/id/')
async def get_campaigns_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_campaigns_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/roles/')
async def post_roles(raw_data: schemas.PostRoles, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.post_roles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/leads/id/')
async def put_leads_id(raw_data: schemas.PutLeadsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.put_leads_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/roles/id/')
async def get_roles_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_roles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/lead_status_history/id/')
async def get_lead_status_history_id(id: int, db: Session = Depends(get_db), protected_deps_1: dict = Depends(clerk_authentication_clerk_authentication_package_group_dependency)):
    try:
        return await service.get_lead_status_history_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

