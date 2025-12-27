from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from Mehedi_24_Portfolio.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('register/',registerPage,name='register'),
    path('dashboard/',dashboardPage,name='dashboard'),
    path('userDetails/',userDetailsPage,name='userDetails'), 
    path('editProfile/<int:id>',editProfile,name='editProfile'), 
    path('addProjects/',addProjectPage,name='addProjects'),
    path('projectList/',projectListPage,name='projectList'),
    path('editProject/<int:id>',editProjectPage,name='editProject'),
    path('deleteProject/<int:id>/',deleteProjectPage,name='deleteProject'),
    
    
    
    path('workExperience/',workExperiencePage,name='workExperience'),
    path('educationalQ/',educationalPage,name='educationalQ'),
    path('educationList/',educationListPage,name='educationList'),
    path('editEducation/<int:id>',editEducationalPage,name='editEducation'),
    path('deleteEducation/<int:id>',deleteEducationalPage,name='deleteEducation'),
    
    
    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)