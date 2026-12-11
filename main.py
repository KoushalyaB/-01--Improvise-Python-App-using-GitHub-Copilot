from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import hashlib
# Create a Pydantic model named TextRequest
# that accepts a JSON request body
# containing one string field called text.

app = FastAPI()

# Pydantic model for the text field
class TextRequest(BaseModel):
    """
    Pydantic model for validating incoming JSON request bodies.
    
    Attributes:
        text (str): A string value to be processed or hashed by the API endpoints.
                   This field is required in the JSON request body.
    
    Example:
        {"text": "hello world"}
    """
    text: str

# Helper function to generate checksums with different algorithms
def generate_checksum(text: str, algorithm: str = "md5") -> str:
    """
    Generate a checksum (hash) of the provided text using the specified algorithm.
    
    This helper function encapsulates the checksum generation logic to avoid 
    code duplication across multiple endpoints. It supports MD5 and SHA-256 
    hashing algorithms.
    
    Args:
        text (str): The input text to be hashed.
        algorithm (str): The hashing algorithm to use. 
                        Supported values: "md5" (default) or "sha256".
    
    Returns:
        str: A hexadecimal string representation of the computed hash.
             MD5 produces 32-character hashes, SHA-256 produces 64-character hashes.
    
    Example:
        >>> generate_checksum("hello", "md5")
        '5d41402abc4b2a76b9719d911017c592'
        >>> generate_checksum("hello", "sha256")
        '2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824'
    """
    if algorithm == "sha256":
        return hashlib.sha256(text.encode()).hexdigest()
    return hashlib.md5(text.encode()).hexdigest()

# Welcome Note
@app.get("/")
def read_root():
    return {"message": "Welcome to the API! Customized for Koushalya"}

# Welcome endpoint with personalized message
@app.get("/welcome")
def welcome():
    """
    Returns a personalized welcome message for the user.
    
    This GET endpoint provides a friendly greeting that acknowledges the 
    development process using GitHub Copilot.
    
    Returns:
        dict: A JSON response containing a welcome message.
    
    Example Response:
        {
            "message": "Welcome Koushalya! This Python application was developed using GitHub Copilot."
        }
    """
    return {"message": "Welcome Koushalya! This Python application was developed using GitHub Copilot."}

# FastAPI endpoint to accept POST request with a JSON body containing a single field "text"
@app.post("/generate/")
def generate(data: TextRequest):
    """
    Generates an MD5 checksum for the provided text.
    
    This POST endpoint accepts a JSON request body containing a text field,
    computes the MD5 hash of the input, and returns the hexadecimal checksum.
    
    Args:
        data (TextRequest): A Pydantic model containing:
                           - text (str): The input string to hash
    
    Returns:
        dict: A JSON response containing the generated MD5 checksum.
    
    Request Example:
        POST /generate/
        Content-Type: application/json
        {
            "text": "hello world"
        }
    
    Response Example:
        {
            "checksum": "5eb63bbbe01eeed093cb22bb8f5acdc3"
        }
    """
    # Generate a checksum of the text using MD5
    checksum = generate_checksum(data.text, "md5")
    return {"checksum": checksum}

# New FastAPI endpoint that returns SHA-256 checksum
@app.post("/generate")
def generate_sha256(data: TextRequest):
    """
    Generates a SHA-256 checksum for the provided text.
    
    This POST endpoint accepts a JSON request body containing a text field,
    computes the SHA-256 hash of the input, and returns the hexadecimal checksum.
    SHA-256 is more secure and collision-resistant compared to MD5.
    
    Args:
        data (TextRequest): A Pydantic model containing:
                           - text (str): The input string to hash
    
    Returns:
        dict: A JSON response containing the generated SHA-256 checksum.
    
    Request Example:
        POST /generate
        Content-Type: application/json
        {
            "text": "hello world"
        }
    
    Response Example:
        {
            "checksum": "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9"
        }
    
    Note:
        SHA-256 produces a 64-character hexadecimal string, 
        which is longer and more secure than MD5's 32-character output.
    """
    # Generate a SHA-256 checksum of the text
    checksum = generate_checksum(data.text, "sha256")
    return {"checksum": checksum}
