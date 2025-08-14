from flask import Blueprint, request, jsonify
from config import db
from models import Product

bp = Blueprint('product', __name__)

@bp.route('/add', methods=['POST'])
def add_product():
    data = request.json
    product = Product(name=data['name'], price=data['price'], in_stock=data['in_stock'], description=data.get('description'))
    db.session.add(product)
    db.session.commit()
    return jsonify({'message': 'Product added successfully'})

@bp.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([{'id': p.id, 'name': p.name, 'price': p.price, 'in_stock': p.in_stock, 'description': p.description} for p in products])
