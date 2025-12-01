aws dynamodb create-table \
    --table-name CaravanReservations \
    --attribute-definitions \
        AttributeName=reservation_id,AttributeType=S \
        AttributeName=caravan_id,AttributeType=S \
    --key-schema \
        AttributeName=reservation_id,KeyType=HASH \
    --provisioned-throughput \
        ReadCapacityUnits=5,WriteCapacityUnits=5 \
    --global-secondary-indexes \
        'IndexName=CaravanIndex,KeySchema=[{AttributeName=caravan_id,KeyType=HASH}],Projection={ProjectionType=ALL},ProvisionedThroughput={ReadCapacityUnits=5,WriteCapacityUnits=5}'