from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator


class Muallif(models.Model):
    ism = models.CharField(max_length=100)
    familiya = models.CharField(max_length=100)
    tugilgan_yil = models.IntegerField(null=True, blank=True)
    tarjimai_hol = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "Muallif"
        verbose_name_plural = "Mualliflar"
        ordering = ['familiya', 'ism']

    def __str__(self):
        return f"{self.familiya} {self.ism}"

    def toliq_ism(self):
        return f"{self.familiya} {self.ism}"


class Janr(models.Model):
    nomi = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"

    def __str__(self):
        return self.nomi


class Kitob(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.ForeignKey(Muallif, on_delete=models.CASCADE, related_name='kitoblar')
    janr = models.ForeignKey(Janr, on_delete=models.SET_NULL, null=True, blank=True, related_name='kitoblar')
    nashr_yili = models.IntegerField(validators=[MinValueValidator(1000), MaxValueValidator(2026)])
    tavsif = models.TextField(blank=True, null=True)
    rasm = models.ImageField(upload_to='kitob_rasmlari/', blank=True, null=True)
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    yangilangan_sana = models.DateTimeField(auto_now=True)

    # Reyting uchun
    reyting = models.FloatField(default=0, validators=[MinValueValidator(0), MaxValueValidator(5)])
    reyting_soni = models.IntegerField(default=0)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ['-yaratilgan_sana']

    def __str__(self):
        return self.nomi

    def get_absolute_url(self):
        return reverse('kitob_detail', args=[str(self.id)])

    def reyting_qoshish(self, baho):
        """Kitobga baho qo'shish va o'rtacha reytingni yangilash"""
        jami = self.reyting * self.reyting_soni
        self.reyting_soni += 1
        self.reyting = (jami + baho) / self.reyting_soni
        self.save()

    def reyting_foizi(self):
        """Reytingni foizda qaytarish (5 yulduzli tizim uchun)"""
        if self.reyting == 0:
            return 0
        return (self.reyting / 5) * 100


class KitobBahosi(models.Model):
    kitob = models.ForeignKey(Kitob, on_delete=models.CASCADE, related_name='baholar')
    baho = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    izoh = models.TextField(blank=True, null=True)
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kitob bahosi"
        verbose_name_plural = "Kitob baholari"
        ordering = ['-yaratilgan_sana']

    def __str__(self):
        return f"{self.kitob.nomi} - {self.baho}⭐"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Kitobning umumiy reytingini yangilash
        self.kitob.reyting_qoshish(self.baho)