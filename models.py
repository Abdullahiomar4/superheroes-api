from flask_sqlalchemy import SQLAlchemy

DB = SQLAlchemy()

class Hero(DB.Model):
    __tablename__ = 'heroes'
    id = DB.Column(DB.Integer, primary_key=True)
    name = DB.Column(DB.String(100), nullable=False)
    super_name = DB.Column(DB.String(100), nullable=False)
    hero_powers = DB.relationship('HeroPower', back_populates='hero', cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'super_name': self.super_name
        }

class Power(DB.Model):
    __tablename__ = 'powers'
    id = DB.Column(DB.Integer, primary_key=True)
    name = DB.Column(DB.String(100), nullable=False)
    description = DB.Column(DB.String(255), nullable=False)
    hero_powers = DB.relationship('HeroPower', back_populates='power', cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description
        }

class HeroPower(DB.Model):
    __tablename__ = 'hero_powers'
    id = DB.Column(DB.Integer, primary_key=True)
    strength = DB.Column(DB.String(10), nullable=False)
    hero_id = DB.Column(DB.Integer, DB.ForeignKey('heroes.id'))
    power_id = DB.Column(DB.Integer, DB.ForeignKey('powers.id'))

    hero = DB.relationship('Hero', back_populates='hero_powers')
    power = DB.relationship('Power', back_populates='hero_powers')

    def to_dict(self):
        return {
            'id': self.id,
            'hero_id': self.hero_id,
            'power_id': self.power_id,
            'strength': self.strength,
            'hero': self.hero.to_dict() if self.hero else None,
            'power': self.power.to_dict() if self.power else None
        }

    def is_valid_strength(self):
        return self.strength in ['Strong', 'Weak', 'Average']
