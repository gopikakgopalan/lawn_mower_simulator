Welcome to Robotic Lawn Mower Simulator. A containerised REST API that simulates a robotic lawn mower. Give it the lawn dimensions, the obstacle (rock) positions and a list of directions, and it reports how much grass was cut and whether the mower crashed.

What this project demonstrates: a FastAPI REST service with Pydantic input validation, auto-generated Swagger docs, standard HTTP error codes (200 / 422 / 500), Docker packaging, unit tests, a scripted test client, and a GitHub Actions CI pipeline (flake8, mypy, pytest).Lets get familiarized with the simulator in following sections

Table of Contents
1. [Getting Started](#1-getting-started)
2. [Simulator Architecture](#2-simulator-architecture)
3. [Testing and Quality Assurance](#3-testing-and-quality-assurance)
4. [JSON Schema Breakdown](#4-json-schema-breakdown)
5. [How to use test client](#5-how-to-use-test-client)


### 1. Getting Started

To ensure a seamless experience this project provides a containerized REST API using standard Docker environment so that it works in expected way in different systems. It is highly recommended to follow the prerequisites and installation guide for setting up the system.

#### Prerequisites

Even though application is designed for Linux first enivronment but it is fully cross platform using Docker. Before you begin make sure your system meets the following requirements:
    
- **Docker Desktop** : Required for running the containerized application without manually installing python dependencies 
- **Python 3.9 or above** : Required only if you are running the simulator without docker, if you want to modify or add test scenarios
- **Git**: Necessary for cloning the repository
- **REST API client** : Curl/ POSTMAN/ Insomnia/ Web browser to access Swagger UI  

#### Installation and Setup

##### Step 1: Clone the repository

Open the terminal and clone the project repository to your local machine using below commands
  ```
  git clone https://github.com/gopikakgopalan/lawn_mower_simulator
  cd robotic_lawn_mover_simulator
  ```
##### Step 2: Once the repository is cloned you have two ways to validate the simulator

#### Option A: Using Docker (Highly recommended)

Once the desktop is ready and running you can open CLI terminal in the project root folder (../robotic_lawn_simulator). Then we can build docker image given below so that it automates and setup the dependencies required for running lawn mower application within a 'Slim' linux environment.

##### I Build docker image
```
docker build -t 'docker image name you prefer'-mvp .
```
example:

``` 
docker build -t simulator-mvp .
```
Note: Dont skip '.' in the command as it points to Dockerfile in root folder

Once the image is generated you can see status 'FINISHED' in the terminal

Note: You can verify whether image is created or not through Docker desktop as well. Navigate towards images section in desktop and you can find your newly created docker image. In some cases you maynot find the image in docker desktop due to some technical glitches so you can use below command in terminal to verify once.
```
docker images
```
###### II Next launch the service
Map container port to hostmachne to access the API
```
docker run -d -p 8000:8000 --name simulator-service simulator-mvp
```
###### III. Verify the setup
Once the connection is established you can verify the simulator by using any REST clients or directly run URL http://localhost:8000/docs in web browser and test API using "Try it out". SON schema breakdown can be found from [JSON Schema Breakdown](#json-schema-breakdown) and test client usage can be checked in [Running with Docker](#running-with-docker).
Option B: Linux/WSL execution

Suppose you dont want to use docker but instead test the simulator manually and change the test scenarios then this is the best way.

Note: Python 3.9 or greater has to be installed

Run below command in CLI
```
uvicorn api:app --host 127.0.0.1 --port 8000
```
Open the connection established you can open the url http://localhost:8000/docs in browser and play with the API using "Try it out". JSON schema breakdown can be found from [JSON Schema Breakdown](#json-schema-breakdown), test client usage from [To run the client in local environment](#to-run-the-client-in-local-environment) and for new developers [Quick testing for developers](#quick-testing-for-developers) 


### 2. Simulator Architecture

This section describes the design philosphy and technical decisions taken to make the robotic lawn mower efficient, scalable and easy to maintain.

#### Design philosophy
Simplicity is the key feature of this simulator. The entire logic can be understood by anyone who is new to the team or is from a new background.
The design technic used in this simulator is based on Sparse Coordinate map strategy which is a strategy used for storing large data structures with only non zero elements rather than the entire set. Using this method we can save memory and improve computational efficiency.

**Memory efficiency** - Inorder to improve memory efficiency only the coordinates of obstacle and lawn path is allocated memory.

**Efficient collision detection** -  obstacle position is stored in tuples so that no need to traverse through entire list and it provides constant time lookup (O(1)) which will quickly identify collision and terminates the program.

**Scalability** - Highly scalable simulator which can handle large sized lawns because memory is not based on lawn size but only on lawn path and obstacles coordinates

**REST API** - FAST API based RESTful Architecture is established for this project over GraphQL.The decision was based on considering following facts:

- Unlike graphQL where client requests for specifi data  REST ensures the lawn mowers state is returned in predictable format which makes it easy for the user to parse the data reliably

- To make the communication layer thin. Since this simulator involve coordinate calculations when coming to large lawns it is better to keep communication simple and lower latency.

- REST provides standard error codes which helps in easily identifying the reason for the errors

- Pydantic models were used to catch wrong json input errors

- Fast Api can automatically generate swagger UI which will help understanding the working and input parsing even for those who are new to this simulator and without any background.

#### Directory Structure
**app/**: contains core simulator logic inside simulator.py

**tests/**: contains unit test file covering different test scenarios inside test_simulator.py.

**tests/test_inputs/**: contains JSON files for testing different test scenarios ranging from positive to negative scenarios.

**Root folder/** : contains docker file, CLI client which is the entry point(main.py) and CI/CD workflows

### Inline logic

The idea is based on the lawn dimensions and obstacles path, you can run the simulator for lawn mower. You can run the application using Command Line interface(CLI), Docker, REST API as well. There is a clear boundary between API layer and domain logic which enables the simulator to operate with or without the REST API thereby reducing the complexity.

*api.py* serves as the entry point for Robotic Mower Simulator built using FastApi framework which provides asynchronous REST interface which ensures data integrity. It recieves the JSON input data parses it and passes into simulator logic and returns back standardised JSON format as the response.

*simulator.py* handles the core logic of this application. It stores all the required information obtained from the JSON input, handles case sensitivity. Based on directons given by user it updates the x and y coordinates of the mower. Incase if mower hit an obstacle like rock or it went outside the lawn then corresponding error is thrown and the program terminates immediately. So make sure to pass the correct input arguments. It also calculates if there is any uncut grass remaining, all the grass are cut, mower has crashed if so what is the reason.

*main.py* is the entry point for the simple CLI based simulator logic. It handles input given through CLI as well. The lawn dimensions, obstacle path and directions to mow the mower is extracted from the input json format and it is passed on to the simulator main logic from  where it returns information like uncut grass and crash information which is in turn written into the JSON format. It ensures to handle errors like format issues, file not found errors and other exceptions.


### 3. Testing and Quality Assurance
Unit test cases can be found inside tests/test_simulator.py

The unit test cases validates the output against defined inputs. There will be scenarios evaluating happy path, crash scenarios(fence and rock), invalid inpus for directions and rock.

#### CI/CD Pipeline (GitHub Actions)
Automated quality assurance pipeline has been integrated to this project so that it ensures during every push and pull request raised on this repo will undergo minimum quality checks like:
Linting: Uses flake8 to enforce PEP 8 style guidlines
Type consistency: uses mypy for static type checking and avoiding run time calculation errors
Automated unit testing: Executes all the unit test cases written under test/test_simulator.py 

### 4. JSON Schema Breakdown
Input JSON Schema is expected to be in the below format.

```
{
  "lawn_length": 3,
  "lawn_breadth": 2,
  "rocks_position": [[1, 1]],
  "lawn_mower_path": ["UP", "RIGHT"]
}
```

- lawn_length and lawn breadth refers to the dimension of the lawn. For ex: if dimension is 4x5 then lawn_length has to be 4 and lawn_breadth has to be 5 which is in integer format.
- rocks_position - you can give the obstacles coordinates as a list here for ex: if the obstacles are at (4,5), (3,2) and (0,1) then you have to give as "rocks_position": [[4,5], [3, 2], [0, 1]]
- lawn_mower_path - you can give the directions for mow. It is case insensitive and you can use either small case or capital case. Currently it supports only 4 directions which are up, down, left and right. Based on the future requirements the directions can be upgraded.

Output Format & Status Codes
200 OK: Simulation completed (even if crashed).
Sample output is as below:
```
{
  "all_grass_cut": false,
  "uncut_grass_count": 3,
  "mower_crash_status": false,
  "reason_for_mower_crash": "None"
}
```
- all_grass_cut refers whether lawn mower has cut down all grass. In case if the         directions are incorrect or it crashed it returns false
- uncut_grass_count returns no.of grass left to cut
- mower_crash_status returns crash status of mower. If no crash it returns false
- reason_for_mower_crash returns reason for mower crash in string format

422 Error: Input format mismatch.

500 Error: Server-side logic failure.


### 5. How to use test client

You can use the test_client.py inside tests/  folder to test different scenarios ranging from happy path to negative path. Different test inputs in json format can be found inside tests/test_inputs/. test client takes all the json input files, iterates and execute all the scenarios. You can modify or add new scenarios according to your interest. 

By default test client is pointing towards localhost:8000. 

#### To run the client in local environment 
You have to use two terminals considering one as server and other as client.
##### 1. Inside terminal 1 run below commands
```
pip install -r requirements.txt
uvicorn api:app --host 0.0.0.0 --port 8000
```

##### 2. Inside terminal 2 run test client
```
python test_client.py
```

#### Running with Docker

##### 1. Start the container
```
docker build -t imagename-mvp .
docker run -d -p 8000:8000 --name imagename-service imagename-mvp
```

##### 2. Run the test client
You can directly run the python client
```
python test_client.py
```

#### Quick testing for developers
Apart from the above test client developers or new joiners can try a simple testing strategy to get familiarized with working of simulator without actual requirement of REST API and Docker environment


You can directly pass the json input files to the simulator using below command to see output in the CLI:
``` 
python main.py tests/test_inputs/mower_success.json
```
