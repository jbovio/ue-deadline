import shotgun_api3
import sgtk

class shotgridUtils:
    def __init__( self ):
        self.auth = sgtk.authentication.ShotgunAuthenticator()
        self.sg_user = self.auth.get_default_user()
        if not self.sg_user:
            raise RuntimeError("No ShotGrid default user. Configure credentials.")
        
        self.sg = self.sg_user.create_sg_connection()

    def get_user(self) -> dict:
        """
        Get current user info from ShotGrid.
        
        Returns:
            dict: User information dictionary.
        
            e.g., {"type": "HumanUser", "id": 2718, "name": "Juan Bovio", "email": "juan.bovio@steamrollerstudios.com"}
        """
        filters = [['login', 'is', str(self.sg_user)]]
        fields = ['id', 'name', 'email']
        users = self.sg.find('HumanUser', filters, fields)
        if users:
            return users[0]
        else:
            raise RuntimeError(f"User {self.sg_user} not found in ShotGrid.")

    def get_user_projects(self) -> list:
        """
        Get list of projects associated with the current user.
        
        Returns:
            list: List of project dictionaries.

        e.g., [{'type': 'Project', 'id': 87, 'name': 'nexus'}, {'type': 'Project', 'id': 89, 'name': 'Deadwood'}]
        """
        user_info = self.get_user()
        user_id = user_info['id']
        
        filters = [['users.HumanUser.id', 'is', user_id]]
        fields = ['id', 'name']
        projects = self.sg.find('Project', filters, fields)
        
        return projects
    
    def get_user_tasks(self ) -> list:
        """
        Get all task assigned to the current user.
        Returns:
            list: List of task dictionaries.
        """
        user_info = self.get_user()
        user_id = user_info['id']
        
        
        filters = [ ['task_assignees', 'is', {'type': 'HumanUser', 'id': user_id}] ]
        fields = ['id', 'content', 'project', 'entity', 'status', 'step', 'entity.Asset.sg_assetname', 'entity.Asset.sg_variant']
        tasks = self.sg.find('Task', filters, fields)
        
        return tasks
    
