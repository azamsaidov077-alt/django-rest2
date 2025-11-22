from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from rest_framework.views import APIView

from app1.models import *
from app1.serializers import *

#
# @swagger_auto_schema(
#     method='GET',
#     responses={200:OrderSerializer(many=True)},
#
# )
# @swagger_auto_schema(
#     method='Post',
#     request_body=OrderSerializer,
#     responses={201:OrderSerializer},
#
# )
# @api_view(['GET','POST' ])
# def order_get_post(request):
#     if request.method == 'GET':
#         suppliers = Order.objects.all()
#         serializer = OrderSerializer(suppliers, many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#     elif request.method == 'POST':
#         serializer = OrderSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)

class OrderApi(APIView):
    @swagger_auto_schema(request_body=OrderSerializer)
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request):
        order=Order.objects.all()
        serializer = OrderSerializer(order, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class OrderDetailApi(APIView):
    def get(self,request,pk):
        order=get_object_or_404(Order,pk=pk)
        serializer=OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self,request,pk):
        order=get_object_or_404(Order,pk=pk)
        serializer=OrderSerializer(order,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)



class EmployeeApi(APIView):
    @swagger_auto_schema(request_body=EmployeeSerializer)
    def post(self,request):
        serializer=EmployeeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request):
        employee=Employee.objects.all()
        serializer=EmployeeSerializer(employee, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
class EmployeeDetailApi(APIView):
    def get(self,request,pk):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self,request,pk):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

class CustomerApi(APIView):
    @swagger_auto_schema(request_body=CustomerSerializer)
    def post(self,request):
        serializer=CustomerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    def get(self, request):
        customer=Customer.objects.all()
        serializer=CustomerSerializer(customer, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
class CustomerDetailApi(APIView):
    def get(self,request,pk):
        customer=get_object_or_404(Customer,pk=pk)
        serializer=CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self,request,pk):
        customer=get_object_or_404(Customer,pk=pk)
        serializer=CustomerSerializer(customer,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)








