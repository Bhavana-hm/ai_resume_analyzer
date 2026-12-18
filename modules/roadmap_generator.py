RESOURCE_MAP={
'python':('Practice functions, collections, file handling and object-oriented programming.','Build a command-line student record manager.','https://docs.python.org/3/tutorial/'),
'sql':('Learn SELECT, JOIN, GROUP BY, subqueries and window functions.','Analyze a sample sales database.','https://sqlbolt.com/'),
'machine learning':('Study supervised learning, validation and evaluation metrics.','Train and compare classification models.','https://scikit-learn.org/stable/tutorial/'),
'docker':('Learn images, containers, Dockerfiles and volumes.','Containerize a small Python application.','https://docs.docker.com/get-started/'),
'fastapi':('Learn routes, request validation and API documentation.','Create an API that serves a trained model.','https://fastapi.tiangolo.com/tutorial/'),
'pandas':('Practice loading, filtering, grouping and cleaning datasets.','Complete an exploratory data analysis notebook.','https://pandas.pydata.org/docs/getting_started/'),
'react':('Learn components, props, state and hooks.','Build a responsive job tracker interface.','https://react.dev/learn'),
'aws':('Learn cloud fundamentals, IAM and basic deployment.','Deploy a small application using a free-tier eligible service.','https://skillbuilder.aws/'),
}
def generate_roadmap(missing_skills):
    output=[]
    for i,skill in enumerate(dict.fromkeys(missing_skills),1):
        goal,practice,url=RESOURCE_MAP.get(skill.lower(),(f'Understand the fundamentals of {skill} and practice core concepts.',f'Complete a small practical exercise using {skill}.',''))
        output.append({'week':f'Week {i}','skill':skill,'goal':goal,'practice':practice,'resource':url})
    return output
