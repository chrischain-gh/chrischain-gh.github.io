from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')



@app.route('/account_links.html')
def account_links():
    return render_template('account_links.html')

@app.route('/ig_links.html')
def ig_links():
    return render_template('ig_links.html')

@app.route('/photography.html')
def photography():
    return render_template('photography.html')

@app.route('/video.html')
def video():
    return render_template('video.html')



@app.route('/resumes/resume_aviation.html')
def resume_aviation():
    return render_template('resumes/resume_aviation.html')

@app.route('/resumes/music_resume.html')
def music_resume():
    return render_template('resumes/music_resume.html')


@app.route('/data_analysis_projects/ac_performance_compare.html')
def ac_perf_compare_js():
    return render_template('data_analysis_projects/ac_performance_compare.html')



@app.route('/python_projects/aircraft_mpg.html')
def aircraft_mpg():
    return render_template('python_projects/aircraft_mpg.html')

@app.route('/python_projects/regsearch.html')
def regsearch():
    return render_template('python_projects/regsearch.html')

@app.route('/python_projects/rekordbox_parser.html')
def rekordbox_parser():
    return render_template('python_projects/rekordbox_parser.html')

@app.route('/python_projects/pyscript_test_aircraft_mpg.html')
def pyscript_test_aircraft_mpg():
    return render_template('python_projects/pyscript_test_aircraft_mpg.html')



@app.route('/aircraft_pipe_dreams.html')
def aircraft_pipe_dreams():
    return render_template('aircraft_pipe_dreams.html')


@app.route('/aircraft_studies/zenith_build_study.html')
def zenith_build_study():
    return render_template('aircraft_studies/zenith_build_study.html')

@app.route('/aircraft_studies/ac_to_sleep_in.html')
def ac_to_sleep_in():
    return render_template('aircraft_studies/ac_to_sleep_in.html')

@app.route('/aircraft_studies/lancair_360_build_manual.html')
def lancair_360_build_manual():
    return render_template('aircraft_studies/lancair_360_build_manual.html')

@app.route('/aircraft_studies/lancair_legacy_build_manual.html')
def lancair_legacy_build_manual():
    return render_template('aircraft_studies/lancair_legacy_build_manual.html')

@app.route('/aircraft_studies/cozy_plans.html')
def cozy_plans():
    return render_template('aircraft_studies/cozy_plans.html')

@app.route('/aircraft_studies/murphy_rebel_build_manual/murphy_rebel_build_manual.html')
def murphy_rebel_build_manual():
    return render_template('aircraft_studies/murphy_rebel_build_manual/murphy_rebel_build_manual.html')


@app.route('/soundsystem/build.html')
def soundsystem_build():
    return render_template('soundsystem/build.html')



@app.route('/aircraft/CFCND.html')
def aircraft_cfcnd():
    return render_template('aircraft/CFCND.html')

@app.route('/aircraft/trips.html')
def aircraft_trips():
    return render_template('aircraft/trips.html')


@app.route('/tools/vietnamese_learning_tool.html')
def viet_learning_tool():
    return render_template('tools/vietnamese_learning_tool/Học Tiếng Việt.html')

if __name__ == '__main__':
    app.run(debug=True)