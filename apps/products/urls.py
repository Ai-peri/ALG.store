from django.urls import path

from apps.products.views import ProductAPIViews,  ProductCreateAPIView, ProductDetailAPIView, ProductUpdateAPIView, ProductDeleteAPIView

urlpatterns = [
    path('products/', ProductAPIViews.as_view(), name = 'product_api'),
    path('create_product/', ProductCreateAPIView.as_view(), name='product_create_api'),
    path('detail_product/<int:pk>', ProductDetailAPIView.as_view(), name='product_detail_api'),
    path('product_update/<int:pk>', ProductUpdateAPIView.as_view(), name='product_update_api'),
    path('product_delete/<int:pk>', ProductDeleteAPIView.as_view(), name='product_delete_api'),
]