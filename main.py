import os

from flask import Flask
from flask_jwt_extended import JWTManager

from app.api.tasks import task_blueprint
from app.api.users import user_blueprint

app = Flask(__name__)
app.register_blueprint(task_blueprint)
app.register_blueprint(user_blueprint)

secret_key = os.environ.get("JWT_SECRET_KEY", "")
if len(secret_key.encode("utf-8")) < 32:
    raise RuntimeError("Set JWT_SECRET_KEY to a random value of at least 32 bytes")
app.config["JWT_SECRET_KEY"] = secret_key

jwt = JWTManager(app)

@app.route("/")
def main():
    return "Landing. This is main."

if __name__ == "__main__":
    app.run()
