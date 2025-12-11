from database import db
class orders(db.Model):
    __tablename__ = 'orders'
    
    order_id = db.Column(db.Integer, db.ForeignKey('orders.order_id'), nullable=False)
    order_date = db.Column(db.DateTime, nullable=False)
    order_status = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Order {self.order_id} - Status: {self.order_status}>"