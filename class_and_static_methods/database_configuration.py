class DatabaseConfig:
    """Database Setup"""
    _host = "localhost"
    _port = 5432
    _database = "mydb"
    _username = "admin"
    _password = None

    @classmethod
    def configure(cls, host, port, database, username, password):
        """Parameter Setup"""
        cls._host = host
        cls._port = port
        cls._database = database
        cls._username = username
        cls._password = password

    @classmethod
    def from_dict(cls, config_dict):
        """Loading from Dictionary"""
        cls._host = config_dict.get("host", cls._host)
        cls._port = config_dict.get("port", cls._port)
        cls._database = config_dict.get("database", cls._database)
        cls._username = config_dict.get("username", cls._username)
        cls._password = config_dict.get("password", cls._password)

    @classmethod
    def get_connection_string(cls):
        """Connection String"""
        return f"postgresql://{cls._username}:{cls._password}@{cls._host}:{cls._port}/{cls._database}"

    @classmethod
    def reset(cls):
        """Default Setup"""
        cls._host = "localhost"
        cls._port = 5432
        cls._database = "mydb"
        cls._username = "admin"
        cls._password = None


# Use
config = {
    'host': '192.168.1.100',
    'port': 3306,
    'database': 'production_db',
    'username': 'prod_user',
    'password': 'secret123'
}

config1 = DatabaseConfig()
config1.from_dict(config)
print(config1.get_connection_string())

DatabaseConfig.reset()
print(DatabaseConfig.get_connection_string())
