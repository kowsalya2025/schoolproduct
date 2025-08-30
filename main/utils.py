from decimal import Decimal


def get_cart(request):
 return request.session.setdefault("cart", {})




def save(request):
 request.session.modified = True




def add_to_cart(request, product, qty=1):
 cart = get_cart(request)
 pid = str(product.id)
 if pid not in cart:
  cart[pid] = {
"name": product.name,
"price": str(product.price),
"image_url": product.image_url,
"qty": 0,
}
 cart[pid]["qty"] += int(qty)
 save(request)




def remove_from_cart(request, product_id):
 cart = get_cart(request)
 cart.pop(str(product_id), None)
 save(request)




def update_qty(request, product_id, qty):
 cart = get_cart(request)
 pid = str(product_id)
 if pid in cart:
  cart[pid]["qty"] = max(1, int(qty))
  save(request)




def totals(cart):
 subtotal = sum(Decimal(item["price"]) * item["qty"] for item in cart.values())
 tax = subtotal * Decimal("0.10") # 10% sample tax
 total = subtotal + tax
 return subtotal, tax, total