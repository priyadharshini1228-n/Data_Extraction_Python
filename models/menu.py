from database import mysql

class menu_master(mysql.Model):
    __tablename__ =  'menu_master'

    item_id = mysql.Column(mysql.Integer, primary_key=True, autoincrement=True)
    item_name = mysql.Column(mysql.String(100), nullable=False)
    cat_id = mysql.Column(mysql.Integer, mysql.ForeignKey('category.cat_id'), nullable=False)
    menu_id = mysql.Column(mysql.Integer, primary_key=True, autoincrement=True)
    available_sizes = mysql.Column(mysql.String(100), nullable=False)
    price_map = mysql.Column(mysql.String(255), nullable=False)
    
    def __repr__(self):
        return f"<MenuItem {self.item_name}>"
    