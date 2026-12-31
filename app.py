"""Fictional trading dashboard. Fake money only; not connected to any market or broker.

Inspired by the faults described in the SEC's 2013 order on Knight Capital.
It is a simplified teaching model, not Knight's software.
"""
import sys

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

SERVERS = [f"Server {n}" for n in range(1, 9)]
OLD, NEW = "1.0", "2.0"
PRICE = 50                  # dollars a share
LIMIT = 2_000_000           # dollars the firm may hold
RUNAWAY_STOP = 10_000       # the simulation ends a runaway order here
state = {}


def reset(build="faulty"):
    state.clear()
    state.update(build=build, versions={s: OLD for s in SERVERS}, trading="Closed",
                 position=0, orders=[], alerts=[], log=[], message="")


def fixed():
    return state["build"] == "fixed"


def out_of_date():
    return [s for s in SERVERS if state["versions"][s] != NEW]


@app.route("/")
def dashboard():
    return render_template("dashboard.html", s=state, servers=SERVERS, limit=LIMIT)


@app.route("/log")
def log():
    return render_template("log.html", lines=state["log"])


@app.post("/deploy")
def deploy():
    # FAULT 1: the last server is skipped, and the page still says "complete".
    targets = SERVERS if fixed() else SERVERS[:-1]
    for server in targets:
        state["versions"][server] = NEW
    state["message"] = "Deployment complete"
    return redirect(url_for("dashboard"))


@app.post("/rollback")
def rollback():
    for server in SERVERS:
        state["versions"][server] = OLD
    state["message"] = "Version 2.0 removed"
    return redirect(url_for("dashboard"))


@app.post("/open")
def open_market():
    state["alerts"].clear()
    state["message"] = ""
    behind = out_of_date()
    if behind:
        warning = "Old program found on " + ", ".join(behind)
        state["log"].append(warning)
        # FAULT 2: the warning only goes to a log page, and trading opens anyway.
        if fixed():
            state["alerts"].append(warning)
            return redirect(url_for("dashboard"))
    state["trading"] = "Open"
    return redirect(url_for("dashboard"))


@app.post("/order")
def order():
    state["alerts"].clear()
    state["message"] = ""
    server, shares = request.form["server"], int(request.form["shares"])
    if state["trading"] != "Open":
        state["alerts"].append(f"Order refused: trading is {state['trading'].lower()}")
        return redirect(url_for("dashboard"))

    program = "New"
    bought = shares
    if state["versions"][server] == OLD:
        # FAULT 3: version 2.0 reuses the switch that started the old program,
        # so a server without version 2.0 runs the old program.
        if fixed():
            state["alerts"].append(f"Order refused: {server} is not on version {NEW}")
            return redirect(url_for("dashboard"))
        program = "Old"
        # FAULT 4: the old program no longer counts what it has bought, so it keeps buying.
        bought = max(shares, RUNAWAY_STOP)

    # FAULT 5: the limit is shown on the page, but nothing enforces it.
    if fixed():
        room = (LIMIT - state["position"]) // PRICE
        if bought >= room:
            bought = room
            state["trading"] = "Stopped"
            state["alerts"].append("Position limit reached: trading stopped")

    state["position"] += bought * PRICE
    state["orders"].append(dict(server=server, ordered=shares, bought=bought, program=program))
    return redirect(url_for("dashboard"))


@app.post("/reset")
def start_again():
    reset(state["build"])
    return redirect(url_for("dashboard"))


reset()

if __name__ == "__main__":
    reset("fixed" if "fixed" in sys.argv else "faulty")
    app.run(port=5071)
