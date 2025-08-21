from django.urls import path
from.views import *

urlpatterns = [
     path('autor/', AutorView.as_view(), name='autor-list'),
     path('autors/<int:pk>/', AutorRetrieveUpdateDestroyView.as_view(), name='autor-detail'),
     path('book/', Booklist.as_view(), name='book-list'),
     path('books/<int:pk>/', BookRetrieveUpdateDestroyView.as_view(), name='book-detail'),
     path('publisher/', PublisherView.as_view(), name='publisher-list'),
     path('publishers/<int:pk>/', PublisherRetrieveUpdateDestroyView.as_view(), name="publisher-detail"),
]
