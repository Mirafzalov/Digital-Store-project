from django.contrib.auth.models import User
from django.db import models


# Create your models here.
from django.urls import reverse


class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название категори')
    icon = models.ImageField(upload_to='icons/', verbose_name='Иконки', null=True, blank=True)
    slug = models.SlugField(unique=True, verbose_name='Слаг категории')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('category', kwargs={'slug': self.slug})

    def get_icon(self):
        if self.icon:
            return self.icon.url
        else:
            return '-'

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'


class Brand(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название бренда')
    slug = models.SlugField(unique=True, verbose_name='Слаг бренда')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренды'


class Product(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название товара')
    slug = models.SlugField(unique=True, verbose_name='Слаг товара')
    quantity = models.IntegerField(default=10, verbose_name='Количества товара')
    price = models.IntegerField(default=1000000, verbose_name='Цена товара')
    color_name = models.CharField(max_length=50, default='Белый', verbose_name='Название цвета')
    color_code = models.CharField(max_length=50, default='#ffffff', verbose_name='Код цвета')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавление')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изменение')
    discount = models.IntegerField(default=0, verbose_name='Скидка на товар')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория', related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name='Бренд', related_name='brand')


    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('detail', kwargs={'slug': self.slug})


    def first_photo(self):
        if self.images:
            try:
                return self.images.first().image.url
            except:
                return ''
        else:
            return ''

    def divided_price(self):
        if self.discount:
            self.price = int(self.price * (1 - (self.discount / 100)))
        return self.price // 12


    def get_price(self):
        if self.discount:
            return int(self.price * (1 - (self.discount / 100)))
        else:
            return int(self.price)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'


# Дополнительные характеристики для продуктов
class Characteristic(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название характеристики')
    description = models.CharField(max_length=200, verbose_name='Описание характеристики')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Товар', related_name='characteristics')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Характеристика товара'
        verbose_name_plural = 'Характеристики товаров'


class ImagesProduct(models.Model):
    image = models.ImageField(upload_to='products/', verbose_name='Фото товара')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Фото товара', related_name='images')

    def __str__(self):
        return f'Фото товара {self.product.title}'

    class Meta:
        verbose_name = 'Фото'
        verbose_name_plural = 'Фото товаров'



class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    photo = models.ImageField(upload_to='profile/', verbose_name='Фото профиля', null=True, blank=True)
    phone = models.CharField(max_length=20, verbose_name='Номер телефона', null=True, blank=True)

    def get_photo(self):
        if self.photo:
            return self.photo.url
        else:
            return 'https://i.pinimg.com/474x/e0/b3/26/e0b326a2adb43d8ae4504cbac7e9797b.jpg'



    def __str__(self):
        return f'Покупатель {self.user.username}'

    class Meta:
        verbose_name = 'Покупателя'
        verbose_name_plural = 'Покупатели'




class FavoriteProduct(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Товар')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')

    def __str__(self):
        return f'Товар {self.product.title} пользователя {self.user.username}'

    class Meta:
        verbose_name = 'Избранное'
        verbose_name_plural = 'Избранное'



 # Корзины
class Cart(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, verbose_name='Покупатель')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return f'Корзина покупателя {self.customer.user.username} №: {self.pk}'

    class Meta:
        verbose_name = 'Корзину'
        verbose_name_plural = 'Корзины покупателей'

    @property
    def cart_total_price(self):
        products = self.productcart_set.all()
        price = sum([i.get_total_price for i in products])
        return price

    @property
    def cart_total_quantity(self):
        products = self.productcart_set.all()
        quantity = sum([i.quantity for i in products])
        return quantity


class ProductCart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Товар')
    quantity = models.IntegerField(default=0, verbose_name='В количестве')
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, verbose_name='Корзина')
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата изменения')

    @property
    def get_total_price(self):
        return self.quantity * self.product.get_price()

    @property
    def get_old_price(self):
        return self.quantity * self.product.price

    def __str__(self):
        return f'Товар {self.product.title} корзины №: {self.cart.pk} покупателя {self.cart.customer.user}'

    class Meta:
        verbose_name = 'Товар в корзине'
        verbose_name_plural = 'Товары корзин'




class Delivery(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name='Покупатель')
    phone = models.CharField(max_length=30, verbose_name='Номер получателя')
    comment = models.CharField(max_length=250, verbose_name='Комментарий к заказу', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата оформления доставки')
    region = models.ForeignKey('Region', on_delete=models.CASCADE, verbose_name='Регион')
    city = models.ForeignKey('City', on_delete=models.CASCADE, verbose_name='Город')
    address = models.CharField(max_length=200, verbose_name='Адрес', null=True, blank=True)
    status = models.BooleanField(default=False, verbose_name='Статус доставки (получна или нет)')
    first_name = models.CharField(max_length=100, verbose_name='Имя получателя', null=True, blank=True)
    last_name = models.CharField(max_length=100, verbose_name='Фамилия получателя', null=True, blank=True)
    email = models.EmailField(max_length=100, verbose_name='Фамилия получателя', null=True, blank=True)

    def __str__(self):
        return f'Доставка для покупателя {self.customer.user.username}'

    class Meta:
        verbose_name = 'Доставку'
        verbose_name_plural = 'Доставки'



class Region(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название региона')

    def __str__(self):
        return self.name


    class Meta:
        verbose_name = 'Регион'
        verbose_name_plural = 'Регионы'



class City(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название города')
    region = models.ForeignKey(Region, on_delete=models.CASCADE, verbose_name='Регион', related_name='cities')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Город'
        verbose_name_plural = 'Города'





class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name='Покупатель', related_name='orders')
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, verbose_name='Корзина')
    delivery = models.OneToOneField(Delivery, on_delete=models.CASCADE, verbose_name='Доставка')
    price = models.IntegerField(default=0, verbose_name='Цена заказа')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата заказа')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата оплаты заказа')
    completed = models.BooleanField(default=False, verbose_name='Статус оплаты заказа')

    def __str__(self):
        return f'Заказа № {self.pk} покупателя {self.customer.user.username}'

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы покупателей'




class ProductOrder(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Заказ', related_name='products')
    name = models.CharField(max_length=300, verbose_name='Название товара')
    slug = models.CharField(max_length=300, verbose_name='Слаг товара')
    price = models.IntegerField(default=0, verbose_name='Цена товара')
    photo = models.ImageField(upload_to='products/', verbose_name='Фото товара')
    quantity = models.IntegerField(default=0, verbose_name='Количество')
    total_price = models.IntegerField(default=0, verbose_name='На сумму в кол-ве')

    def __str__(self):
        return f'Товар {self.name}, заказа №: {self.order.pk}, покупателя {self.order.customer.user.username}'

    class Meta:
        verbose_name = 'Товар заказа'
        verbose_name_plural = 'Товары заказов'


