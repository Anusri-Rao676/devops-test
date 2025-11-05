import json
import boto3

def lambda_handler(event, context):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('Emp_master') 

    try:
        item_to_insert = event['item'] 
            
        table.put_item(Item=item_to_insert)
            
        return {
            'statusCode': 200,
            'body': json.dumps('Item inserted successfully!')
        }
    except Exception as e:
        print(f"Error inserting item: {e}")
        return {
            'statusCode': 500,
            'body': json.dumps(f'Error inserting item: {str(e)}')
        }