import click, pytest, sys
from flask.cli import with_appcontext, AppGroup

from App.database import db, get_migrate
from App.models import (User, Employer, InternshipPosition, Shortlist, Staff, Student)
from App.main import create_app
from App.controllers import ( create_user, get_all_users_json, get_all_users, initialize )


# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    db.drop_all()
    db.create_all()

    # Users
    user1 = User(username="alice", password="alice123")
    user2 = User(username="bob", password="bob123")
    user3 = User(username="carol", password="carol123")
    db.session.add_all([user1, user2, user3])
    db.session.commit()

    # Internship Positions
    internship1 = InternshipPosition(title="Software Intern", description="Work on backend systems", available=True)
    internship2 = InternshipPosition(title="Marketing Intern", description="Assist marketing team", available=True)
    db.session.add_all([internship1, internship2])
    db.session.commit()

    # Shortlist Entries
    # Assume user1 and user2 are shortlisted for internship1
    shortlist1 = Shortlist(student_id=user1.id, position_id=internship1.id, status="pending")
    shortlist2 = Shortlist(student_id=user2.id, position_id=internship1.id, status="pending")
    # user3 shortlisted for internship2
    shortlist3 = Shortlist(student_id=user3.id, position_id=internship2.id, status="pending")
    db.session.add_all([shortlist1, shortlist2, shortlist3])
    db.session.commit()

    print("Database initialized with sample users, internship positions, and shortlist entries!")

'''
User Commands
'''

# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
def create_user_command(username, password):
    create_user(username, password)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli) # add the group to the cli

'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)