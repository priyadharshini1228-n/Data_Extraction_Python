from database import db

class order_items(db.Model):
    __tablename__ = 'order_items'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.order_id'), nullable=False)
    item_id = db.Column(db.Integer, db.ForeignKey('menu_master.item_id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    size = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, nullable=False)
    line_total = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"<OrderItem {self.id} - Order {self.order_id} - Item {self.item_id}>"