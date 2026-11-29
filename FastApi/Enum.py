from enum import Enum

class Role (Enum):
    Admin = 'admin'
    Editor = 'editor'
    Viewer = 'viewer'

def assign_role(user: str,role:Role) -> str:
    return f'{user} has role name {role.name}, role value {role.value}'
print(assign_role('Vivek', Role.Admin))

