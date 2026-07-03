#===========================================================
# APP NAME HERE
# By YOUR NAME HERE
#===========================================================

from flask import Flask, request, session, render_template, flash, redirect, send_file, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from os import getenv
from io import BytesIO
import html
from app.helpers import *


# Create the app
app = Flask(__name__)


#===========================================================
# App Routes Handlers
#===========================================================

#-----------------------------------------------------------
# Welcome page
#-----------------------------------------------------------
# @app.get("/")
# def show_welcome():
#     return render_template("pages/home.jinja")


#-----------------------------------------------------------
# Creature list page - Show all the creatures
#-----------------------------------------------------------
@app.get("/")
def show_all_items():
    with connect_db() as db:
        sql = """
            SELECT id, name, priority, complete
            FROM items
            ORDER BY complete ASC, priority DESC
        """
        params = ()
        items = db.execute(sql, params).fetchall()

        return render_template("pages/home.jinja", items=items)

@app.get("/item/new")
def new_item_form():
    return render_template("pages/new_item.jinja")

@app.post("/item/new")
def process_item_form():
    
    # Get the form data
    name = request.form.get("name", "unknown").strip()
    priority = request.form.get("priority", 0)

    # Connect with the DB
    with connect_db() as db:


        sql = """
            INSERT INTO items (name, priority, complete)
            VALUES (?, ?, 0)
        """

        params = (name, priority)

        # Run the query
        db.execute(sql, params)

        flash(f"Item {name} added successfully")

        # Done so back to list
        return redirect("/")


@app.get("/item/<int:id>/complete")
def complete_item(id):
        
    with connect_db() as db:
        sql = """
            UPDATE items SET complete = NOT complete
            WHERE id = ?
        """
        params = (id,)
        db.execute(sql, params)


        # Back to the list
        flash("Item updated", "success")
        return redirect("/")

@app.get("/item/<int:id>/delete")
def delete_an_item(id):

    # Deleting a creature
    with connect_db() as db:
        sql = """
            DELETE FROM items
            WHERE id=?
        """
        params = (id,)
        db.execute(sql, params)

        # Back to the list
        flash("Item deleted", "success")
        return redirect("/")

#-----------------------------------------------------------
# Help page - Show some help
#-----------------------------------------------------------
@app.get("/help")
def show_help():

    flash("Flash test message")
    flash("Flash test message with a longer bit of text")
    flash("Success test message", "success")
    flash("Error test message", "error")

    return render_template("pages/help.jinja")


#===========================================================
# Configure the app
#===========================================================
load_dotenv()
app.config.from_prefixed_env()
init_logging(app)
init_text_filters(app)
init_date_filters(app)
init_error_handlers(app)
init_database()
register_commands(app)

