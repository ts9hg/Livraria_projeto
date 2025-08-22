from django.urls import path
from.views import *

urlpatterns = [
    # GET e POST
     path('autor/', AutorView.as_view(), name='autor'),
     # UPDATE e DELETE
     path('autors/<int:pk>/', AutorRetrieveUpdateDestroyView.as_view(), name='autor-detail'),
     path('book/', BookView.as_view(), name='book'),
     path('books/<int:pk>/', BookRetrieveUpdateDestroyView.as_view(), name='book-detail'),
     path('booklist/', Booklist.as_view(), name='book-list'),
     path('publisher/', PublisherView.as_view(), name='publisher'),
     path('publishers/<int:pk>/', PublisherRetrieveUpdateDestroyView.as_view(), name="publisher-detail"),
]
