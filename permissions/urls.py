from django.urls import path
from permissions.views import (
    RoleListView, AssignRoleView, 
    AccessRuleListView, UpdateAccessRuleView,
    CheckPermissionView
)

urlpatterns = [
    path('roles/', RoleListView.as_view(), name='roles'),
    path('assign-role/', AssignRoleView.as_view(), name='assign-role'),
    path('access-rules/', AccessRuleListView.as_view(), name='access-rules'),
    path('access-rules/<int:rule_id>/', UpdateAccessRuleView.as_view(), name='update-access-rule'),
    path('check-permission/', CheckPermissionView.as_view(), name='check-permission'),
]
