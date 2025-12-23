# construct.py
import unreal
import sgUtils
import importlib
import json

importlib.reload(sgUtils)

sgu = sgUtils.shotgridUtils()




def get_project() -> str:
    """ Convert user project dict to json string """
    user_projects = sgu.get_user_projects() 
    payload = {"projects": user_projects}   
    return json.dumps(payload)

def get_user() -> str:
    """ convert user dict to json string """
    user_dict = sgu.get_user()
    return json.dumps(user_dict)
