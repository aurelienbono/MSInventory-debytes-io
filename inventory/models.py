from django.db import models
from  uuid import uuid4



class Product(models.Model):
    id = models.UUIDField(primary_key=True, null=False ,default=uuid4, editable=False,  )
    name = models.CharField(max_length=255)
    favorite = models.CharField(max_length=255)
    internalReference = models.CharField(max_length=255)
    responsible = models.CharField(max_length=255)
    barcode =  models.CharField(max_length=255)
    salesPrice = models.PositiveIntegerField(default=0)
    cost = models.PositiveIntegerField(default=0)
    productCategory = models.CharField(max_length=255)
    productType = models.CharField(max_length=255)
    quantityOnHand = models.PositiveIntegerField(default=0)
    forecastedQuantity = models.PositiveIntegerField(default=0)
    ActivityExceptionDecoration = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.id




class Location(models.Model): 
    CODE_TYPES = [
        ("MAIN",'MAIN'),
        ("STAGING",'STAGING'),
        ("RETURNS",'RETURNS'),
    ]
    id = models.UUIDField(primary_key=True, null=False ,default=uuid4, editable=False,  )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=255 ,choices=CODE_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.id




class StockMove(models.Model): 
    INBOUND = 'INBOUND'
    OUTBOUND = 'OUTBOUND'
    TRANSFER = 'TRANSFER'
    MOVE_TYPES = [
        (INBOUND, 'Inbound'),
        (OUTBOUND, 'Outbound'),
        (TRANSFER, 'Transfer'),
    ]
    id = models.UUIDField(primary_key=True, null=False ,default=uuid4, editable=False,  )
    type = models.CharField(max_length=10, choices=MOVE_TYPES)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField()
    from_location = models.ForeignKey(Location, related_name='from_location_moves', on_delete=models.SET_NULL, null=True, blank=True)
    to_location = models.ForeignKey(Location, related_name='to_location_moves', on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.id




class InventoryLevel(models.Model):
    id = models.UUIDField(primary_key=True, null=False ,default=uuid4, editable=False,  )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('product', 'location')

    @staticmethod
    def get_stock(product, location):
        level, _ = InventoryLevel.objects.get_or_create(product=product, location=location)
        return level.qty

    @staticmethod
    def update_level(stock_move):
        if stock_move.type == StockMove.INBOUND:
            level, _ = InventoryLevel.objects.get_or_create(product=stock_move.product, location=stock_move.to_location)
            level.qty += stock_move.qty
            level.save()
        elif stock_move.type == StockMove.OUTBOUND:
            level, _ = InventoryLevel.objects.get_or_create(product=stock_move.product, location=stock_move.from_location)
            level.qty -= stock_move.qty
            level.save()
        elif stock_move.type == StockMove.TRANSFER:
            src_level, _ = InventoryLevel.objects.get_or_create(product=stock_move.product, location=stock_move.from_location)
            src_level.qty -= stock_move.qty
            src_level.save()
            dest_level, _ = InventoryLevel.objects.get_or_create(product=stock_move.product, location=stock_move.to_location)
            dest_level.qty += stock_move.qty
            dest_level.save()