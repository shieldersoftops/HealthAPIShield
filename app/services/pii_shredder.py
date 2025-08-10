"""
PII Shredder service for cleaning sensitive data from responses.
"""
from typing import Dict, Any, List, Union

class PIIShredderService:
    """
    Service for removing personally identifiable information (PII) from responses.
    
    This service:
    - Identifies sensitive fields
    - Removes or obfuscates PII
    - Ensures compliance with privacy regulations
    """
    
    async def clean_pii(self, data: Union[Dict[str, Any], List, Any]) -> Union[Dict[str, Any], List, Any]:
        """
        Clean PII from response data.
        
        Args:
            data: The response data (dict, list, or scalar)
            
        Returns:
            The cleaned data with PII removed or obfuscated
        """
        # Implementation will:
        # 1. Traverse the data structure (dict or list)
        # 2. Identify PII fields based on configuration
        # 3. Obfuscate or remove those fields
        
        # Simple recursive implementation
        if isinstance(data, dict):
            return await self._clean_dict(data)
        elif isinstance(data, list):
            return await self._clean_list(data)
        else:
            # Scalar value, return as is
            return data
    
    async def _clean_dict(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Clean a dictionary of PII."""
        result = {}
        for key, value in data.items():
            # Check if this key is a PII field
            if self._is_pii_field(key):
                # Replace with redacted value
                result[key] = self._redact_value(value)
            elif isinstance(value, dict):
                # Recursively clean nested dictionary
                result[key] = await self._clean_dict(value)
            elif isinstance(value, list):
                # Recursively clean list
                result[key] = await self._clean_list(value)
            else:
                # Keep non-PII scalar values
                result[key] = value
        return result
    
    async def _clean_list(self, data: List) -> List:
        """Clean a list of PII."""
        result = []
        for item in data:
            if isinstance(item, dict):
                # Recursively clean dictionary
                result.append(await self._clean_dict(item))
            elif isinstance(item, list):
                # Recursively clean nested list
                result.append(await self._clean_list(item))
            else:
                # Keep scalar values
                result.append(item)
        return result
    
    def _is_pii_field(self, field_name: str) -> bool:
        """
        Check if a field is considered PII.
        
        This would use a configuration of known PII fields.
        """
        # List of common PII fields
        pii_fields = [
            "ssn", "social_security", "dob", "date_of_birth", "birth_date",
            "phone", "phone_number", "address", "email", "patient_id",
            "medical_record_number", "mrn", "first_name", "last_name",
            "credit_card", "credit_card_number", "cc_number", "passport",
            "driver_license", "license_number", "national_id"
        ]
        
        return field_name.lower() in pii_fields
    
    def _redact_value(self, value: Any) -> str:
        """
        Redact a PII value.
        
        This could be more sophisticated, like keeping the first/last characters.
        """
        if isinstance(value, str):
            if len(value) <= 4:
                return "****"
            else:
                # Keep first and last character, redact the rest
                return value[0] + "****" + value[-1]
        else:
            return "****"
