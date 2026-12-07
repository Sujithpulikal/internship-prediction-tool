import math
import pickle
import warnings
from pathlib import Path

from flask import Flask, abort, render_template, request
from numpy import finfo, float32

app = Flask(__name__)
MODEL_DIR = Path(__file__).resolve().parent
MAX_MODEL_VALUE = float(finfo(float32).max)


def load_artifact(filename):
    with (MODEL_DIR / filename).open("rb") as artifact:
        return pickle.load(artifact)


def form_value(field, convert=str):
    value = request.form.get(field, "").strip()
    if not value:
        abort(400, description=f"Enter a value for {field}.")
    if convert is str:
        return value
    try:
        number = convert(value)
    except ValueError:
        abort(400, description=f"Enter a number in the required format for {field}.")
    if not -MAX_MODEL_VALUE <= number <= MAX_MODEL_VALUE:
        abort(400, description=f"Enter a finite number in range for {field}.")
    return number


def encode_fields(encoders, fields):
    encoded = {}
    for field, value in fields.items():
        try:
            encoded[field] = int(encoders[field].transform([value])[0])
        except ValueError:
            abort(400, description=f"Select a valid value for {field}.")
    return encoded


def predict_class(model, features):
    if any(not -MAX_MODEL_VALUE <= value <= MAX_MODEL_VALUE for value in features):
        abort(400, description="The combination of inputs exceeds the model's numeric range.")
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore", message="X does not have valid feature names", category=UserWarning
        )
        return int(model.predict([features])[0])


model = load_artifact("model1.pkl")
encoders = load_artifact("encoder.pkl")

model1 = load_artifact("model2.pkl")
encoders1 = load_artifact("label_encoders1.pkl")

model2 = load_artifact("attrition.pkl")
encoders2 = load_artifact("encoderatt.pkl")

@app.route("/")
def home():
    return render_template('home.html')

@app.route("/lead")
def lead():
    return render_template("lead.html")
@app.route("/attrition")
def attrition():
    return render_template("attrition.html")
@app.route("/placement")
def placement():
    return render_template("placement.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/about1")
def about1():
    return render_template("about1.html")

@app.route('/confirm', methods=['POST', 'GET'])
def register():
    if request.method == "POST":
        name = form_value("name")
        age = form_value("age", int)
        course = form_value("course")

        leadsource=form_value("ls")
        totalvisit=form_value("TotalVisits", int)
        timespentonwebsite=form_value("Tws", int)
        lastactivity=form_value("Las")
        country=form_value("Country")
        city=form_value("City")
        occupation=form_value("Op")
        tags = form_value("Tags")
        leadquality=form_value("LQ")
        pageviewpervisit=form_value("Pvpv", float)
        perferdcontactmethod=form_value("Pcm")
        engagementscore=form_value("Es", int)
        Qualification=form_value("Qualification")
        leadinterstlevel=form_value("Lil", int)
        contactedhour=form_value("Ch", int)
        daysincepastinteraction=form_value("Dsli", int)
        coursefee=form_value("Cfo", float)
        potentialscore=form_value("Ps", int)
        if timespentonwebsite < 0:
            abort(400, description="Time spent on the website must be zero or greater.")
        logtime = round(math.log(timespentonwebsite), 6) if timespentonwebsite else None
        interactiontime=timespentonwebsite*contactedhour
        

        
        fields = {
            "Course": course,
            "LeadSource": leadsource,
            "LastActivity": lastactivity,
            "Occupation": occupation,
            "Tags": tags,
            "LeadQuality": leadquality,
            "PreferredContactMethod": perferdcontactmethod,
            "Qualification": Qualification,
            "co": country,
            "co1": city
        }

        encoded_values = encode_fields(encoders, fields)
        
        course_encoded = encoded_values["Course"]
        leadsource_encoded = encoded_values["LeadSource"]
        lastactivity_encoded = encoded_values["LastActivity"]
        occupation_encoded = encoded_values["Occupation"]
        tags_encoded = encoded_values["Tags"]
        leadquality_encoded = encoded_values["LeadQuality"]
        preferedcontactmethod_encoded = encoded_values["PreferredContactMethod"]
        qualification_encoded = encoded_values["Qualification"]
        country_encoded = encoded_values["co"]
        city_encoded = encoded_values["co1"]
        if leadquality_encoded==0:
            leadvsquality=3*leadinterstlevel
        elif leadquality_encoded==1:
            leadvsquality=1*leadinterstlevel
        else:
            leadvsquality=2*leadinterstlevel

        predict_list=[age,course_encoded,leadsource_encoded,totalvisit,timespentonwebsite,lastactivity_encoded,
                      country_encoded,city_encoded,occupation_encoded,tags_encoded,leadquality_encoded,
                      pageviewpervisit,preferedcontactmethod_encoded,engagementscore,qualification_encoded,leadinterstlevel,
                      contactedhour,daysincepastinteraction,coursefee,potentialscore]
        y = predict_class(model, predict_list)
        return render_template('confirm.html', a=name,b=age,c=course,d=leadsource,e=totalvisit,f=timespentonwebsite,g=lastactivity,
                               h=country,i=city,j=occupation,k=tags,l=leadquality,m=pageviewpervisit,
                               n=perferdcontactmethod,o=engagementscore,p=Qualification,q=leadinterstlevel,
                               r=contactedhour,s=daysincepastinteraction,t=coursefee,
                               u=potentialscore,v=logtime,w=interactiontime,x=leadvsquality,y=y)
    return render_template('lead.html')

@app.route('/confirm1', methods=['POST', 'GET'])
def register1():
    if request.method == "POST":
        name = form_value("name")
        age = form_value("age", int)
        department = form_value("department")
        duration = form_value("duration", int)
        performance_score = form_value("performance_score", float)
        attendance_rate = form_value("attendance_rate", float)
        socio_status = form_value("socio_status")
        projects = form_value("projects")
        hours_worked = form_value("hours_worked", int)
        mentorship = form_value("mentorship")
        distance = form_value("distance", float)
        job_satisfaction = form_value("job_satisfaction")
        worklife_index = form_value("worklife_index", float)
        performance_adjusted = form_value("performance_adjusted", float)
        engagement = form_value("engagement", float)
        

        fields2 = {
        'Department':department,
        'Socioeconomic Status':socio_status,
        'Mentorship Level':mentorship,
        'Participation in Projects':projects,
        'Job Satisfaction':job_satisfaction
        }


        encoded_values2 = encode_fields(encoders2, fields2)

        department_encoded=encoded_values2['Department']
        socio_status_encoded=encoded_values2['Socioeconomic Status']
        mentorship_encoded=encoded_values2['Mentorship Level']
        projects_encoded=encoded_values2['Participation in Projects']
        job_satisfaction_encoded=encoded_values2['Job Satisfaction']

        if socio_status_encoded==0:
            socio_perf = 3*performance_score
        elif socio_status_encoded==1:
            socio_perf=1*performance_score
        else:
            socio_perf=2*performance_score

        predict_list2=[age,department_encoded,duration,performance_score,attendance_rate,socio_status_encoded,projects_encoded
                      ,hours_worked,mentorship_encoded,distance,job_satisfaction_encoded,worklife_index,engagement]

        y = predict_class(model2, predict_list2)
        


        return render_template('confirm1.html', a=name,b=age,c=department,d=duration,e=performance_score,
                               f=attendance_rate,g=socio_status,
                               h=projects,i=hours_worked,j=mentorship,k=distance,l=job_satisfaction,m=worklife_index,
                               n=performance_adjusted,o=engagement,p=socio_perf,q=y)
        
        



    return render_template('attrition.html')

@app.route('/confirm2', methods=['POST', 'GET'])
def register2():
    if request.method == "POST":
        name1 = form_value("name1")
        age1 = form_value("age1", int)
        department1 = form_value("department1")
        duration1= form_value("duration1", int)
        performance_score1 = form_value("performance_score1", float)
        attendance_rate1 = form_value("attendance_rate1", float)
        socio_status1 = form_value("socio_status1")
        projects1 = form_value("projects1", int)
        tech = form_value("tech_skill", float)
        soft = form_value("soft_skill", float)
        hours_worked1 = form_value("hours_worked1", int)
        mentorship1 = form_value("mentorship1")
        distance1 = form_value("distance1", float)
        recommendscore = form_value("recommendation_score", int)
        skillcomposite = round((0.7*tech)+(0.3*soft),3)
        performpjt = performance_score1*projects1

        

        fields1 = {
            "Department": department1,
            "Socioeconomic Status": socio_status1,
            "Mentorship Level": mentorship1
        }

        encoded_values1 = encode_fields(encoders1, fields1)

        dept_encoded = encoded_values1["Department"]
        socio_status1_encoded = encoded_values1["Socioeconomic Status"]
        mentorship1_encoded = encoded_values1["Mentorship Level"]

        if socio_status1_encoded==0:
            socioengmnt= round(3*attendance_rate1,3)
        elif socio_status1_encoded==1:
            socioengmnt=round(1*attendance_rate1,3)
        else:
            socioengmnt=round(2*attendance_rate1,3)

        predict_list1=[age1,dept_encoded,duration1,performance_score1,attendance_rate1,socio_status1_encoded,
                      projects1,tech,soft,hours_worked1,mentorship1_encoded,distance1,recommendscore
                      ]
        prediction = predict_class(model1, predict_list1)

        return render_template('confirm2.html', a=name1,b=age1,c=department1,d=duration1,e=performance_score1,
                               f=attendance_rate1,g=socio_status1,
                               h=projects1,i=tech,j=soft,k=hours_worked1,l=mentorship1,m=distance1,
                               n=recommendscore,o=skillcomposite,p=performpjt,r=socioengmnt,s=prediction)

    return render_template('placement.html')


if __name__ == "__main__":
    app.run()
