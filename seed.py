from app import app
from models import DB, Hero, Power, HeroPower

with app.app_context():
    DB.drop_all()
    DB.create_all()

    h1 = Hero(name='JJ Olatunji', super_name='ForeHead Man')
    h2 = Hero(name='Barry Allen', super_name='The Flash')

    p1 = Power(name='super strength', description='Gives the wielder super-human strengths.')
    p2 = Power(name='flight', description='Gives the wielder the ability to fly through the skies at supersonic speed.')

    DB.session.add_all([h1, h2, p1, p2])
    DB.session.commit()

    hp = HeroPower(strength='Strong', hero_id=h1.id, power_id=p2.id)
    DB.session.add(hp)
    DB.session.commit()

    print("Database seeded successfully.")
