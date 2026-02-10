import os


def get_food_help_message() -> str:
    return (
        "<h3>ForkU Help</h3>"
        "<p><b>usage: </b>/food &lt;option&gt;</p>"
        "<p><b>Options:</b></p>"
        "<ul>"
        "<li><code>help</code> - provides this list of commands</li>"
        "<li><code>about</code> - provides information about ForkU and it's contributors</li>"
        "<li><code>kv</code>/<code>kahlert</code>* - provides a tavlo link to the kahlert village food court</li>"
        "<li><code>phc</code>* - provides a tavlo link to the peterson heritage center food court</li>"
        "</ul>"
        "<p>*these options updates your settings such that whichever location you last requested is the default response to <code>/food</code> next time given no parameter was provided.</p>"
    )


def get_food_about_message() -> str:
    contributors = os.getenv("CONTRIBUTORS").split()
    html_list = "<ul>" + "".join(f"<li>{c}</li>" for c in contributors) + "</ul>"

    return (
        "<h3>ForkU About</h3>"
        "<p>The one and only Matrix bot for ordering food from the University of Utah</p>"
        "<p> </p>"
        "<p><b>Contributors:</b></p>"
        f"{html_list}"
    )
