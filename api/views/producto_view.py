from rest_framework import viewsets,status
from rest_framework.response import Response
from api.models import Producto
from api.serializers import ProductoSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    
                        
    def create(self ,request ,*args, **kwargs):
            response = super().create(request,*args,**kwargs)
            return Response({
                'message': 'Producto creado exitosamente',
                'data':response.data
        })
    
    def update(self , request,*args, **kwargs):
        response = super().update(request,*args,**kwargs)
        
        return Response({
                'message': 'Producto actualizado exitosamente',
                'data':response.data
        })         
            
    def destroy(self,request,*args,**kwargs):
        super().destroy(request,*args,**kwargs)
        return Response({
                'message': 'Producto eliminado exitosamente'})    
            