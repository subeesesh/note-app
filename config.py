class Config:
    # Replace <RDS-ENDPOINT> and <PASSWORD> after setting up AWS RDS
    SQLALCHEMY_DATABASE_URI = (
        'mysql+pymysql://admin:<PASSWORD>@<RDS-ENDPOINT>:3306/notesdb'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'notes-app-secret-key-2025'
