# Source - https://stackoverflow.com/a/53772554
# Posted by JPG
# Retrieved 2026-02-18, License - CC BY-SA 4.0

from rest_framework.pagination import PageNumberPagination


class CustomPageNumberPagination(PageNumberPagination):
    page_size_query_param = 'size'  # items per page
