import boto3
from botocore.exceptions import ClientError
import os
from dotenv import load_dotenv
from boto3.dynamodb.conditions import Key
from decimal import Decimal

def get_db():
    return boto3.resource('dynamodb', region_name='eu-west-3')

load_dotenv()

def connect_to_dynamodb():
    try:
        dynamodb = boto3.resource('dynamodb',
            region_name=os.getenv('AWS_DEFAULT_REGION'),
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
        )
        print("Successfully connected")
        return dynamodb
    except ClientError as e:
        print(f"Erreur lors de la connexion à DynamoDB: {e}")
        return None
    
    
#--------------------------------------------Tabel USERS--------------------------------------------------------

def create_users_table(db):
    table_name = "Users_Nolwen2"
    try:
        existing_table = db.Table(table_name)
        existing_table.load()
        print(f"Table {table_name} already exists")
        return existing_table
    except ClientError as e :
        if e.response['Error']['Code'] == 'ResourceNotFoundException':
            try:
                table = db.create_table(
                    TableName = table_name,
                    KeySchema = [
                        {'AttributeName': 'email', 'KeyType': 'HASH'},
                        {"AttributeName": "created_at", "KeyType": "RANGE"}
                    ],
                    AttributeDefinitions = [
                        {'AttributeName': 'email', 'AttributeType': 'S'},
                        {'AttributeName': 'created_at', 'AttributeType': 'S'}
                    ],
                    ProvisionedThroughput={
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                )
                print(f"Table {table_name} en cours de création...")
                table.meta.client.get_waiter('table_exists').wait(TableName=table_name)
                print(f"Table {table_name} created successfully")
                return table
            except ClientError as e:
                print(f"Error creating table: {e}")
                return None
        else:
            print(f"Error checking table existence: {e}")
            return None

def add_users_table(db):
    table = db.Table("Users_Nolwen2")

    users = [
        {
            "email": "nolwen@gmail.com",
            "name": "Nolwen",
            "age": 21,
            "city": "Gentilly",
            "created_at": "2026-01-28"
        },
        {
            "email": "archibald@gmail.com",
            "name": "Archibald",
            "age": 22,
            "city": "Kremlin-Bicetre",
            "created_at": "2026-02-14"
        },
        {
            "email": "sammy@gmail.com",
            "name": "Sammy",
            "age": 21,
            "city": "Ivry",
            "created_at": "2026-03-31"
        }
    ]

    for user in users :
        table.put_item(Item=user)

    print("Utilisateurs insérés !")

def read_users_table(db):
    table = db.Table("Users_Nolwen2")
    response = table.scan()
    items = response.get("Items", [])
    print(items)

def delete_users_table(db):
    table = db.Table("Users_Nolwen2")
    table.delete_item(
    Key={
    "email": "nolwen@gmail.com",
    "created_at": "2026-01-28"
    }
    )
    print("Utilisateur supprimé")

def requette_cle_primaire(db):
    table = db.Table("Users_Nolwen2")
    response = table.query(
    KeyConditionExpression=
    Key("email").eq("archibald@gmail.com")
    )
    print(response["Items"])


#--------------------------------------------Tabel COMMANDE--------------------------------------------------------

def create_commande_table(db):
    table_name = "Commande_Nolwen"
    try:
        existing_table = db.Table(table_name)
        existing_table.load()
        print(f"Table {table_name} already exists")
        return existing_table
    except ClientError as e :
        if e.response['Error']['Code'] == 'ResourceNotFoundException':
            try:
                table = db.create_table(
                    TableName = table_name,
                    KeySchema = [
                        {'AttributeName': 'log_id', 'KeyType': 'HASH'},
                        {"AttributeName": "created_at", "KeyType": "RANGE"}
                    ],
                    AttributeDefinitions = [
                        {'AttributeName': 'log_id', 'AttributeType': 'S'},
                        {'AttributeName': 'created_at', 'AttributeType': 'S'}
                    ],
                    ProvisionedThroughput={
                        'ReadCapacityUnits': 5,
                        'WriteCapacityUnits': 5
                    }
                )
                print(f"Table {table_name} en cours de création...")
                table.meta.client.get_waiter('table_exists').wait(TableName=table_name)
                print(f"Table {table_name} created successfully")
                return table
            except ClientError as e:
                print(f"Error creating table: {e}")
                return None
        else:
            print(f"Error checking table existence: {e}")
            return None

def add_commande_table(db):
    table = db.Table("Commande_Nolwen")

    commande = [
        {
            "log_id": "com_1",
            "article": [
                {
                    "nom": "Coca Cherry 33cl",
                    "quantite": 2,
                    "prix": Decimal("4.00")
                },
                {
                    "nom": "Big Mama",
                    "quantite": 1,
                    "prix": Decimal("14.90")
                }
            ],
            "total": Decimal("22.90"), 
            "statut": "En cours",
            "created_at": "2026-01-28"
        },
        {
            "log_id": "com_2",
            "article": [
                {
                    "nom": "Pepsi Zero 33cl",
                    "quantite": 1,
                    "prix": Decimal("3.98")
                },
                {
                    "nom": "Triple chess",
                    "quantite": 1,
                    "prix": Decimal("10.53")
                }
            ],
            "total": Decimal("14.51"), 
            "statut": "Livré",
            "created_at": "2026-01-28"
        }        
    ]

    for commandes in commande :
        table.put_item(Item=commandes)

    print("Commande validé !")

def read_commande_table(db):
    table = db.Table("Commande_Nolwen")
    response = table.scan()
    items = response.get("Items", [])
    print(items)

def update_commandetable(db):
    table = db.Table("Commande_Nolwen")
    table.update_item(
        Key={"log_id": "com_1", "created_at": "2026-01-28"},
        UpdateExpression="SET statut = :sta",
        ExpressionAttributeValues={
        ":sta": "Livré"
        }
    )
    print("Commande modifié")

def update_item_table(db):
    table = db.Table("Commande_Nolwen")
    log_id = "com_1"
    created_at = "22026-01-28"
    table.update_item(
        Key={
            "log_id": log_id,           
            "created_at": created_at  
        },
        UpdateExpression="SET statut = :sta", 
        ExpressionAttributeValues={
            ":sta": "Livré"
        }
    )
    print("Commande mise à jour !")