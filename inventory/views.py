from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .models import Item
from .serializers import ItemSerializer
from rest_framework import status

@api_view(['GET'])
def api_item_list(request):
    # 1. Fetch all raw items out of the database vault
    items = Item.objects.all().order_by('id')

    paginator = PageNumberPagination()

    paginated_items = paginator.paginate_queryset(items, request)


    
    # 2. Hand items to the translator clerk
    translator = ItemSerializer(paginated_items, many=True)
    
    # 3. Ship the translated text payload box back to the browser
    return paginator.get_paginated_response(translator.data)

@api_view(['POST'])
def api_item_create(request):
# 2. Hand incoming visitor text parameters straight to the translator    
    translator = ItemSerializer(data=request.data)
# 3. Force the translator to run strict structural formatting safety checks
    if translator.is_valid():
        translator.save()
# 4. Success: Return a clear '21 Created' validation receipt box
        return Response(translator.data, status=status.HTTP_201_CREATED)
 # 5. Failure: Return a '40 Bad Request' package highlighting typos
    return Response(translator.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE']) # 2. Allow reading, updating, or deleting
def api_item_detail(request, pk):
    # 3. Securely search the vault for the item matching the Primary Key (pk) ID
    item = get_object_or_404(Item, id=pk)
    # --- PHASE A: READ A SINGLE ITEM (GET) ---
    if request.method == "GET":
        translator = ItemSerializer(item)
        return Response(translator.data)
    # --- PHASE B: UPDATE A SINGLE ITEM (PUT) ---
    elif request.method == "PUT":
        translator = ItemSerializer(item, data=request.data)
        if translator.is_valid():
            translator.save()
            return Response(translator.data)
        return Response(translator.errors,status=status.HTTP_400_BAD_REQUEST)
     # --- PHASE C: DELETE A SINGLE ITEM (DELETE) ---
    elif request.method == "DELETE":
        item.delete()
        return Response({'message':'item wiped successfuly'},status=status.HTTP_204_NO_CONTENT)
        