from flask_restful import Api, Resource
from flask import Flask, make_response, request, jsonify
from flask_migrate import Migrate
from models import db, Mentor, Student, Cohort


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///moringa.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)

db.init_app(app)

api = Api(app)


class MentorResource(Resource):
    def get(self, mentor_id=None):
        if mentor_id:
            mentor = Mentor.query.get(mentor_id)
            if not mentor:
                return {"error": "Mentor not found"}, 404
            return jsonify(mentor.to_dict())
        else:
            mentors = Mentor.query.all()
            return jsonify([m.to_dict() for m in mentors])

    def post(self):
        data = request.get_json()
        mentor = Mentor(name=data["name"], expertise=data.get("expertise"))
        db.session.add(mentor)
        db.session.commit()
        return jsonify(mentor.to_dict()), 201

    def put(self, mentor_id):
        mentor = Mentor.query.get(mentor_id)
        if not mentor:
            return {"error": "Mentor not found"}, 404
        data = request.get_json()
        mentor.name = data["name"]
        mentor.expertise = data.get("expertise")
        db.session.commit()
        return jsonify(mentor.to_dict())

    def patch(self, mentor_id):
        mentor = Mentor.query.get(mentor_id)
        if not mentor:
            return {"error": "Mentor not found"}, 404
        data = request.get_json()
        if "name" in data:
            mentor.name = data["name"]
        if "expertise" in data:
            mentor.expertise = data["expertise"]
        db.session.commit()
        return jsonify(mentor.to_dict())

    def delete(self, mentor_id):
        mentor = Mentor.query.get(mentor_id)
        if not mentor:
            return {"error": "Mentor not found"}, 404
        db.session.delete(mentor)
        db.session.commit()
       
        return mentor.to_dict(), 200




api.add_resource(MentorResource, "/mentors", "/mentors/<int:mentor_id>")

if __name__ == '__main__':
    app.run(port=5555, debug=True)