from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", page_title="Online Course Platform")


@app.route("/courses")
def courses():
    course_list = [
        {
            "title": "Python Programming",
            "description": "Build a strong foundation in Python with hands-on exercises and real-world examples.",
            "link": "/course/python",
            "button": "View Details"
        },
        {
            "title": "Web Development",
            "description": "Learn HTML, CSS, JavaScript, and modern web practices to create responsive websites.",
            "link": "/contact",
            "button": "Get Started"
        },
        {
            "title": "Data Analysis",
            "description": "Explore data visualization, statistics, and practical analysis workflows for business insights.",
            "link": "/contact",
            "button": "Learn More"
        },
        {
            "title": "UI/UX Design",
            "description": "Design intuitive user experiences and polished interfaces with industry-standard methods.",
            "link": "/contact",
            "button": "Learn More"
        },
        {
            "title": "Digital Marketing",
            "description": "Master SEO, content strategy, and social media campaigns to grow online presence.",
            "link": "/contact",
            "button": "Learn More"
        },
        {
            "title": "Project Management",
            "description": "Improve planning, teamwork, and execution skills for modern product and service delivery.",
            "link": "/contact",
            "button": "Learn More"
        }
    ]
    return render_template("courses.html", page_title="Courses", courses=course_list)


@app.route("/course/python")
def course_python():
    syllabus = [
        "Python basics: syntax, variables, and data types",
        "Control flow: conditions, loops, and functions",
        "Working with files, modules, and packages",
        "Object-oriented programming fundamentals",
        "Data processing with practical mini-projects",
        "Final real-world project and best practices"
    ]
    return render_template("course_python.html", page_title="Python Course", syllabus=syllabus)


@app.route("/pricing")
def pricing():
    plans = [
        {
            "name": "Basic",
            "price": "$19/mo",
            "features": [
                "Access to 5 beginner courses",
                "Community support",
                "Progress tracking"
            ]
        },
        {
            "name": "Pro",
            "price": "$49/mo",
            "features": [
                "Access to all courses",
                "Downloadable resources",
                "Certificates of completion",
                "Priority support"
            ]
        },
        {
            "name": "Premium",
            "price": "$99/mo",
            "features": [
                "Everything in Pro",
                "1-on-1 mentor sessions",
                "Career guidance",
                "Exclusive project reviews"
            ]
        }
    ]
    return render_template("pricing.html", page_title="Pricing", plans=plans)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    success = False
    form_data = {"name": "", "email": "", "message": ""}
    if request.method == "POST":
        form_data["name"] = request.form.get("name", "").strip()
        form_data["email"] = request.form.get("email", "").strip()
        form_data["message"] = request.form.get("message", "").strip()
        success = True
    return render_template("contact.html", page_title="Contact", success=success, form_data=form_data)


if __name__ == "__main__":
    app.run(debug=True)