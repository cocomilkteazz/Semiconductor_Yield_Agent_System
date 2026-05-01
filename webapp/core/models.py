from django.db import models

class Equipment(models.Model):
    equipment_id = models.CharField(max_length=50, unique=True)
    model_name = models.CharField(max_length=100)
    status_code = models.IntegerField(default=0) # 0: Normal, 1: Warning, 2: Error
    last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.equipment_id

class YieldRecord(models.Model):
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE)
    timestamp = models.DateTimeField()
    batch_no = models.CharField(max_length=100)
    input_qty = models.IntegerField()
    output_qty = models.IntegerField()
    yield_rate = models.FloatField()
    
    class Meta:
        ordering = ['-timestamp']
