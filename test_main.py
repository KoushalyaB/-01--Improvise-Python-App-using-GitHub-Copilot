"""
Comprehensive pytest test cases for FastAPI endpoints.
Tests cover positive scenarios, validation, and checksum verification.
"""
import pytest
import hashlib
from fastapi.testclient import TestClient
from main import app, generate_checksum


@pytest.fixture
def client():
    """Fixture to provide a TestClient instance for API testing."""
    return TestClient(app)


class TestGenerateEndpointPositive:
    """Positive test cases for POST /generate/ endpoint."""
    
    def test_generate_basic_text(self, client):
        """Test generating MD5 checksum for basic text."""
        response = client.post("/generate/", json={"text": "hello world"})
        assert response.status_code == 200
        assert "checksum" in response.json()
        assert response.json()["checksum"] == "5eb63bbbe01eeed093cb22bb8f5acdc3"
    
    def test_generate_single_character(self, client):
        """Test generating MD5 checksum for single character."""
        response = client.post("/generate/", json={"text": "a"})
        assert response.status_code == 200
        assert response.json()["checksum"] == hashlib.md5("a".encode()).hexdigest()
    
    def test_generate_long_text(self, client):
        """Test generating MD5 checksum for longer text."""
        long_text = "The quick brown fox jumps over the lazy dog" * 10
        response = client.post("/generate/", json={"text": long_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(long_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_text_with_special_characters(self, client):
        """Test generating MD5 checksum for text with special characters."""
        special_text = "!@#$%^&*()_+-=[]{}|;:',.<>?/\\"
        response = client.post("/generate/", json={"text": special_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(special_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_text_with_unicode(self, client):
        """Test generating MD5 checksum for text with Unicode characters."""
        unicode_text = "Hello 世界 🌍 Привет مرحبا"
        response = client.post("/generate/", json={"text": unicode_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(unicode_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_text_with_whitespace(self, client):
        """Test generating MD5 checksum for text with various whitespace."""
        whitespace_text = "   leading and trailing spaces   "
        response = client.post("/generate/", json={"text": whitespace_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(whitespace_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_text_with_newlines(self, client):
        """Test generating MD5 checksum for multiline text."""
        multiline_text = "line1\nline2\nline3"
        response = client.post("/generate/", json={"text": multiline_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(multiline_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_numeric_string(self, client):
        """Test generating MD5 checksum for numeric string."""
        numeric_text = "1234567890"
        response = client.post("/generate/", json={"text": numeric_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(numeric_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_response_has_correct_format(self, client):
        """Test that response has correct structure and data types."""
        response = client.post("/generate/", json={"text": "test"})
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "checksum" in data
        assert isinstance(data["checksum"], str)
        # MD5 produces 32-character hex string
        assert len(data["checksum"]) == 32
        # Verify it's a valid hex string
        assert all(c in "0123456789abcdef" for c in data["checksum"])


class TestGenerateEndpointEmptyText:
    """Test cases for empty text validation in POST /generate/ endpoint."""
    
    def test_generate_empty_string(self, client):
        """Test generating MD5 checksum for empty string."""
        response = client.post("/generate/", json={"text": ""})
        assert response.status_code == 200
        # MD5 of empty string is well-known
        expected_checksum = hashlib.md5("".encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
        assert response.json()["checksum"] == "d41d8cd98f00b204e9800998ecf8427e"


class TestGenerateEndpointMissingField:
    """Test cases for missing text field validation in POST /generate/ endpoint."""
    
    def test_generate_missing_text_field(self, client):
        """Test that missing text field returns validation error."""
        response = client.post("/generate/", json={})
        assert response.status_code == 422  # Unprocessable Entity
        assert "detail" in response.json()
    
    def test_generate_null_text_field(self, client):
        """Test that null text field returns validation error."""
        response = client.post("/generate/", json={"text": None})
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_generate_empty_json_body(self, client):
        """Test sending empty JSON body."""
        response = client.post("/generate/", json={})
        assert response.status_code == 422


class TestGenerateEndpointInvalidDataType:
    """Test cases for invalid data type validation in POST /generate/ endpoint."""
    
    def test_generate_text_as_integer(self, client):
        """Test that integer text field returns validation error."""
        response = client.post("/generate/", json={"text": 12345})
        # Pydantic requires text field to be a string
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_generate_text_as_float(self, client):
        """Test that float text field returns validation error."""
        response = client.post("/generate/", json={"text": 123.45})
        # Pydantic requires text field to be a string
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_generate_text_as_boolean(self, client):
        """Test that boolean text field returns validation error."""
        response = client.post("/generate/", json={"text": True})
        # Pydantic requires text field to be a string
        assert response.status_code == 422
        assert "detail" in response.json()
    
    def test_generate_text_as_list(self, client):
        """Test that list as text field returns validation error."""
        response = client.post("/generate/", json={"text": ["hello", "world"]})
        assert response.status_code == 422
    
    def test_generate_text_as_object(self, client):
        """Test that object as text field returns validation error."""
        response = client.post("/generate/", json={"text": {"key": "value"}})
        assert response.status_code == 422
    
    def test_generate_extra_fields_in_request(self, client):
        """Test that extra fields in request are ignored (Pydantic behavior)."""
        response = client.post("/generate/", json={
            "text": "hello",
            "extra_field": "should be ignored"
        })
        assert response.status_code == 200
        expected_checksum = hashlib.md5("hello".encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum


class TestChecksumVerification:
    """Test cases for checksum verification and correctness."""
    
    def test_checksum_matches_md5_algorithm(self, client):
        """Test that returned checksum matches MD5 algorithm."""
        test_text = "checksum_verification_test"
        response = client.post("/generate/", json={"text": test_text})
        assert response.status_code == 200
        
        expected_checksum = hashlib.md5(test_text.encode()).hexdigest()
        actual_checksum = response.json()["checksum"]
        assert actual_checksum == expected_checksum
    
    def test_checksum_is_hexadecimal(self, client):
        """Test that checksum is valid hexadecimal string."""
        response = client.post("/generate/", json={"text": "test"})
        assert response.status_code == 200
        checksum = response.json()["checksum"]
        
        # Verify it's a valid hex string (all characters are 0-9, a-f)
        try:
            int(checksum, 16)
            is_valid_hex = True
        except ValueError:
            is_valid_hex = False
        
        assert is_valid_hex
    
    def test_checksum_length_is_32_characters(self, client):
        """Test that MD5 checksum is 32 characters long."""
        response = client.post("/generate/", json={"text": "test"})
        assert response.status_code == 200
        checksum = response.json()["checksum"]
        assert len(checksum) == 32
    
    def test_different_inputs_produce_different_checksums(self, client):
        """Test that different inputs produce different checksums."""
        response1 = client.post("/generate/", json={"text": "input1"})
        response2 = client.post("/generate/", json={"text": "input2"})
        
        assert response1.status_code == 200
        assert response2.status_code == 200
        assert response1.json()["checksum"] != response2.json()["checksum"]
    
    def test_same_input_produces_same_checksum(self, client):
        """Test that same input always produces same checksum (deterministic)."""
        test_text = "deterministic_test"
        
        response1 = client.post("/generate/", json={"text": test_text})
        response2 = client.post("/generate/", json={"text": test_text})
        response3 = client.post("/generate/", json={"text": test_text})
        
        assert response1.status_code == 200
        assert response2.status_code == 200
        assert response3.status_code == 200
        
        checksum1 = response1.json()["checksum"]
        checksum2 = response2.json()["checksum"]
        checksum3 = response3.json()["checksum"]
        
        assert checksum1 == checksum2 == checksum3
    
    def test_case_sensitive_checksum(self, client):
        """Test that input is case-sensitive for checksums."""
        response1 = client.post("/generate/", json={"text": "Hello"})
        response2 = client.post("/generate/", json={"text": "hello"})
        
        assert response1.status_code == 200
        assert response2.status_code == 200
        assert response1.json()["checksum"] != response2.json()["checksum"]
    
    def test_checksum_uses_helper_function(self, client):
        """Test that endpoint uses the generate_checksum helper function correctly."""
        test_text = "helper_function_test"
        response = client.post("/generate/", json={"text": test_text})
        assert response.status_code == 200
        
        # Verify using the same helper function
        expected_checksum = generate_checksum(test_text, "md5")
        actual_checksum = response.json()["checksum"]
        assert actual_checksum == expected_checksum
    
    def test_known_md5_checksums(self, client):
        """Test against known MD5 checksums for common strings."""
        known_checksums = {
            "": "d41d8cd98f00b204e9800998ecf8427e",
            "a": "0cc175b9c0f1b6a831c399e269772661",
            "abc": "900150983cd24fb0d6963f7d28e17f72",
            "message digest": "f96b697d7cb7938d525a2f31aaf161d0",
            "The quick brown fox jumps over the lazy dog": "9e107d9d372bb6826bd81d3542a419d6",
        }
        
        for text, expected_hash in known_checksums.items():
            response = client.post("/generate/", json={"text": text})
            assert response.status_code == 200
            assert response.json()["checksum"] == expected_hash


class TestGenerateEndpointIntegration:
    """Integration test cases for POST /generate/ endpoint."""
    
    def test_generate_multiple_requests_in_sequence(self, client):
        """Test multiple sequential requests work correctly."""
        texts = ["text1", "text2", "text3"]
        responses = []
        
        for text in texts:
            response = client.post("/generate/", json={"text": text})
            assert response.status_code == 200
            responses.append(response.json()["checksum"])
        
        # Verify all checksums are different
        assert len(set(responses)) == len(responses)
    
    def test_generate_large_payload(self, client):
        """Test handling large text payload."""
        large_text = "x" * 100000  # 100KB of data
        response = client.post("/generate/", json={"text": large_text})
        assert response.status_code == 200
        expected_checksum = hashlib.md5(large_text.encode()).hexdigest()
        assert response.json()["checksum"] == expected_checksum
    
    def test_generate_endpoint_path_with_trailing_slash(self, client):
        """Test that /generate/ endpoint works with trailing slash."""
        response = client.post("/generate/", json={"text": "test"})
        assert response.status_code == 200
        assert "checksum" in response.json()
    
    def test_generate_content_type_header(self, client):
        """Test that application/json content-type is handled correctly."""
        response = client.post(
            "/generate/",
            json={"text": "test"},
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 200
        assert response.headers["Content-Type"].startswith("application/json")
