from __future__ import annotations

import json
import time
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional

import importlib

import sgUtils
importlib.reload(sgUtils)

sgu = sgUtils.shotgridUtils()


@dataclass
class Context:

    def __init__(self):
        # Backing fields
        self._user = sgu.get_user()
        self._projects = sgu.get_user_projects()
        self._tasks = sgu.get_user_tasks()
        self._steps = self._extract_steps_from_tasks()
        self._entity = self._get_entity_from_task()

    # Properties
    @property
    def user(self) -> Dict[str, Any]:
        return self._user

    @user.setter
    def user(self, value: Dict[str, Any]) -> None:
        self._user = value

    @property
    def projects(self) -> List[Dict[str, Any]]:
        return self._projects

    @projects.setter
    def projects(self, value: List[Dict[str, Any]]) -> None:
        self._projects = value

    @property
    def tasks(self) -> List[Dict[str, Any]]:
        return self._tasks
    
    @tasks.setter
    def tasks(self, value: List[Dict[str, Any]]) -> None:
        self._tasks = value

    @property
    def steps(self) -> List[Dict[str, Any]]:
        return self._steps
    
    @steps.setter
    def steps(self, value: List[Dict[str, Any]]) -> None:
        self._steps = value

    @property
    def entity(self) -> Optional[Dict[str, Any]]:
        return self._entity
    
    @entity.setter
    def entity(self, value: Optional[Dict[str, Any]]) -> None:
        self._entity = value

    # Getter functions
    def get_user(self) -> Dict[str, Any]:
        return self._user

    def get_projects(self) -> List[Dict[str, Any]]:
        return self._projects
    
    def get_tasks(self) -> List[Dict[str, Any]]:
        return self._tasks


    def _extract_steps_from_tasks(self) -> List[Dict[str, Any]]:
        """
        Collect steps from tasks.
         
        Returns:
            List[Dict[str, Any]]: List of unique step dictionaries.  
        """
        steps = []
        step_ids = set()
        for task in self._tasks:
            step = task.get('step')
            if step and step['id'] not in step_ids:
                steps.append(step)
                step_ids.add(step['id'])
        return steps

    def _get_entity_from_task(self) -> Optional[Dict[str, Any]]:
        """
        Collect all entities from tasks

        Returns:
            Optional[Dict[str, Any]]: List of unique entity dictionaries or None if no entities
        """
        entity = []
        entity_ids = set()
        for task in self._tasks:
            ent = task.get('entity')
            if ent and ent['id'] not in entity_ids:
                entity.append(ent)
                entity_ids.add(ent['id'])
        return entity if entity else None
    


    def to_dict(self) -> Dict[str, Any]:
        return {
            "user": self._user,
            "projects": self._projects,
            "tasks": self._tasks,
            "steps": self._steps,
            "entity": self._entity
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict())