from django.urls import re_path
from popolo.views import (
    OrganizationDetailView,
    PersonDetailView,
    MembershipDetailView,
    PostDetailView,
    KeyEventDetailView,
    AreaDetailView,
)

__author__ = "guglielmo"

urlpatterns = [
    re_path(r"^person/(?P<slug>[-\w]+)/$", PersonDetailView.as_view(), name="person-detail"),
    re_path(r"^organization/(?P<slug>[-\w]+)/$", OrganizationDetailView.as_view(), name="organization-detail"),
    re_path(r"^membership/(?P<slug>[-\w]+)/$", MembershipDetailView.as_view(), name="membership-detail"),
    re_path(r"^post/(?P<slug>[-\w]+)/$", PostDetailView.as_view(), name="post-detail"),
    re_path(r"^key-event/(?P<slug>[-\w]+)/$", KeyEventDetailView.as_view(), name="electoral-event-detail"),
    re_path(r"^area/(?P<slug>[-\w]+)/$", AreaDetailView.as_view(), name="area-detail"),
]
