from django.urls  import path
from . import views 
urlpatterns = [
    path('',views.products,name='products'),
    path('<int:pk>',views.ProductDetailview.as_view(),name='product-detail'),
    path('<slug:slug>',views.CategoryDetailview.as_view(),name='category-detail'),
    path('search/',views.search,name='search')
    
]
