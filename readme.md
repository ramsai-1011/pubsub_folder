## Step 1: Install dependencies

pip install -r requirements.txt

## Step 2: Authenticate

gcloud auth application-default login

## Step 3: Create Topic + Subscription

python setup/create_pubsub_resources.py

## Step 4: Start Subscriber

python subscriber/subscriber.py

## Step 5: Run Publisher

python publisher/publisher.py