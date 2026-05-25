import pyodbc

conexion = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost;'
    'DATABASE=ArenaMatch;'
    'Trusted_Connection=yes;'
)

print("Conexión exitosa a SQL Server")