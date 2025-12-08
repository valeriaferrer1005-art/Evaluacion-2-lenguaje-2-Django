from gettext import translation
from urllib import request
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from apps.casinone.models import Casino
from apps.casinone.serializers import CasinoSerializer
from .models import Saldo, Casino
from .serializers import SaldoSerializer, ErrorValidacion
# Create your views here.

@api_view(['GET'])
def casino_lista(request):
    try:
        casinos = Casino.objects.all()
        serializer = CasinoSerializer(casinos, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@api_view(['POST'])
def crear_usuario(request):
    try:
        with translation.atomic():
            seralizers = CasinoSerializer(data=request.data)
            if seralizers.is_valid():
                seralizers.save()
                return Response({"Respuesta": "Usuario Creado Exitosamente", "data":seralizers.data}, status=status.HTTP_201_CREATED)
            else:
                return Response ({"Respuesta no Valida": "Error"}, status=status.HTTP_401_CONFLICT)
    except Exception as e:
        return Response ({"Respuesta": "Error Interno del Servidor"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def validar_saldo_usuario(value):
    try:
        with translation.atomic():
            Saldo = CasinoSerializer(value)
            if value < 0:
                raise CasinoSerializer.ValidacionError("El saldo debe ser positivo")
            Saldo = CasinoSerializer.IntergerField(validators=[validar_saldo_usuario])
            return Response({"Respuesta": "Saldo Validado"}, status=status.HTTP_200_OK)
    except CasinoSerializer.ValidacionError as e:
        return Response({"Respuesta": "Saldo invalido"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def actualizar_saldo_usuario(request, pk=None):
    try:
        with translation.atomic():
            casino = Casino.objects.get(id_usuario=pk)
            serializer = CasinoSerializer(casino, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"Respuesta": "Saldo Actualizado"}, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Casino.DoesNotExist:
        return Response({"Respuesta": "Usuario No Encontrado"}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response ({"Respuesta": "Error Interno del Servidor"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['DELETE'])
def eliminar_Usuario(request, pk=None):
    try:
        with translation.atomic():
            casino = casino.objects.get(id_usuario=pk)
            casino.delete()
            return Response({"Respuesta": "Usuario Eliminado"}, status=status.HTTP_404_NOT_FOUND)
    except Casino.DoesNotExist:
        return Response({"Respuesta": "Usuario No Encontrado"}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response ({"Respuesta": "Error"}, status=status.HTTP_404_NOT_FOUND)