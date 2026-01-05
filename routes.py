from flask import Blueprint, jsonify, request
from models import DB, Hero, Power, HeroPower
from flask_mail import Message, Mail

bp = Blueprint('api', __name__)
MAIL = Mail()  


@bp.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([h.to_dict() for h in heroes])


@bp.route('/heroes/<int:id>', methods=['GET'])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({'error': 'Hero not found'}), 404

    return jsonify({
        'id': hero.id,
        'name': hero.name,
        'super_name': hero.super_name,
        'hero_powers': [
            {
                'id': hp.id,
                'hero_id': hp.hero_id,
                'power_id': hp.power_id,
                'strength': hp.strength,
                'power': hp.power.to_dict()
            } for hp in hero.hero_powers
        ]
    })


@bp.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([p.to_dict() for p in powers])


@bp.route('/powers/<int:id>', methods=['GET'])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404
    return jsonify(power.to_dict())


@bp.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({'error': 'Power not found'}), 404

    description = request.json.get('description')
    if not description or len(description) < 20:
        return jsonify({'errors': ['Description must be at least 20 characters']}), 400

    power.description = description
    DB.session.commit()
    return jsonify(power.to_dict())


@bp.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.json
    try:
        hp = HeroPower(
            strength=data['strength'],
            hero_id=data['hero_id'],
            power_id=data['power_id']
        )

        if not hp.is_valid_strength():
            return jsonify({'errors': ['Strength must be Strong, Weak, or Average']}), 400

        DB.session.add(hp)
        DB.session.commit()

        msg = Message('Hero Power Created', recipients=['test@example.com'])
        msg.body = f"HeroPower created: Hero ID {hp.hero_id}, Power ID {hp.power_id}"
        MAIL.send(msg)

        return jsonify(hp.to_dict()), 201
    except Exception as e:
        DB.session.rollback()
        return jsonify({'errors': [str(e)]}), 400
