from database import db

class payments(db.Model):
    __tablename__ = 'payments'
    
    payment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    order_id = db.Column(db.String(50), db.ForeignKey('orders.order_id'), nullable=False)
    amount_due = db.Column(db.Float, nullable=False)
    payment_date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), nullable=False)
    tips = db.Column(db.Float, nullable=True)
    discount = db.Column(db.Float, nullable=True)
    total_paid = db.Column(db.Float, nullable=False)
    payment_Status = db.Column(db.String(20), nullable=False)
    

    def __repr__(self):
        return f"<Payment {self.payment_id} - User {self.user_id} - Amount {self.amount} - Status {self.status}>"