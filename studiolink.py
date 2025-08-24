"""
title: StudioLink - LM Studio Bridge
author: OpenWebUI Community
author_url: https://github.com/timothyreed/studiolink
funding_url: https://github.com/sponsors/timothyreed
version: 1.0.0
license: MIT
"""

import requests
import json
import platform
import os
from pathlib import Path
from typing import Optional, List, Dict, Any, Iterator
from pydantic import BaseModel, Field

class Pipe:
    """
    StudioLink - Seamlessly bridge LM Studio and OpenWebUI
    
    This function automatically discovers and connects to LM Studio instances,
    providing a one-click setup for accessing your local models through OpenWebUI.
    """
    
    class Valves(BaseModel):
        """Configuration valves for StudioLink"""
        lm_studio_host: str = Field(
            default="localhost",
            description="LM Studio host address (usually localhost)"
        )
        lm_studio_port: int = Field(
            default=1234,
            description="LM Studio API port (default: 1234)"
        )
        auto_discovery: bool = Field(
            default=True,
            description="Automatically discover LM Studio installations"
        )
        health_check: bool = Field(
            default=True,
            description="Perform health checks before requests"
        )
        timeout: int = Field(
            default=30,
            description="Request timeout in seconds"
        )
        streaming: bool = Field(
            default=True,
            description="Enable streaming responses"
        )

    def __init__(self):
        self.type = "manifold"  # This makes it appear as a model provider
        self.id = "studiolink"
        self.name = "StudioLink"
        self.valves = self.Valves()
        self._base_url = None
        self._models_cache = None
        self._last_discovery = 0

    def get_base_url(self) -> str:
        """Get the LM Studio API base URL"""
        if self._base_url is None:
            self._base_url = f"http://{self.valves.lm_studio_host}:{self.valves.lm_studio_port}"
        return self._base_url

    def discover_lm_studio(self) -> Optional[Dict[str, Any]]:
        """
        Auto-discover LM Studio installation and check if it's running
        """
        try:
            # Check if LM Studio is running by testing the API
            response = requests.get(
                f"{self.get_base_url()}/v1/models",
                timeout=5
            )
            
            if response.status_code == 200:
                models = response.json()
                return {
                    "status": "running",
                    "url": self.get_base_url(),
                    "models": models.get("data", []),
                    "model_count": len(models.get("data", []))
                }
        except requests.exceptions.ConnectionError:
            return {
                "status": "not_running",
                "url": self.get_base_url(),
                "error": "LM Studio is not running or not accessible"
            }
        except Exception as e:
            return {
                "status": "error",
                "url": self.get_base_url(),
                "error": str(e)
            }
        
        return None

    def get_models(self) -> List[Dict[str, str]]:
        """
        Get available models from LM Studio
        """
        try:
            if self.valves.auto_discovery:
                discovery = self.discover_lm_studio()
                if discovery and discovery["status"] == "running":
                    models = discovery["models"]
                    return [
                        {
                            "id": f"studiolink.{model['id']}",
                            "name": f"🎭 {model['id']} (LM Studio)",
                            "object": "model",
                            "owned_by": "studiolink"
                        }
                        for model in models
                    ]
            
            # Fallback: try direct API call
            response = requests.get(
                f"{self.get_base_url()}/v1/models",
                timeout=self.valves.timeout
            )
            
            if response.status_code == 200:
                models = response.json().get("data", [])
                return [
                    {
                        "id": f"studiolink.{model['id']}",
                        "name": f"🎭 {model['id']} (LM Studio)",
                        "object": "model",
                        "owned_by": "studiolink"
                    }
                    for model in models
                ]
                
        except Exception as e:
            print(f"StudioLink: Error getting models - {e}")
            return []

        return []

    def health_check(self) -> Dict[str, Any]:
        """
        Perform health check on LM Studio connection
        """
        if not self.valves.health_check:
            return {"status": "skipped"}
            
        discovery = self.discover_lm_studio()
        if discovery:
            return discovery
        
        return {
            "status": "unknown",
            "error": "Could not determine LM Studio status"
        }

    def pipe(self, user_message: str, model_id: str, messages: List[Dict], body: Dict) -> Iterator[str]:
        """
        Main pipe function - routes requests to LM Studio
        """
        try:
            # Health check if enabled
            if self.valves.health_check:
                health = self.health_check()
                if health["status"] not in ["running", "skipped"]:
                    error_msg = f"🚫 StudioLink Error: LM Studio is {health['status']}"
                    if "error" in health:
                        error_msg += f" - {health['error']}"
                    yield error_msg
                    return

            # Extract the actual model ID (remove studiolink prefix)
            actual_model_id = model_id.replace("studiolink.", "") if model_id.startswith("studiolink.") else model_id

            # Prepare request body for LM Studio
            request_body = {
                "model": actual_model_id,
                "messages": messages,
                "stream": self.valves.streaming,
                "temperature": body.get("temperature", 0.7),
                "max_tokens": body.get("max_tokens", 1024),
                "top_p": body.get("top_p", 1.0),
            }

            # Make request to LM Studio
            if self.valves.streaming:
                yield from self._stream_response(request_body)
            else:
                yield from self._non_stream_response(request_body)

        except Exception as e:
            error_msg = f"🚫 StudioLink Error: {str(e)}"
            print(f"StudioLink Error: {e}")
            yield error_msg

    def _stream_response(self, request_body: Dict) -> Iterator[str]:
        """Handle streaming response from LM Studio"""
        try:
            response = requests.post(
                f"{self.get_base_url()}/v1/chat/completions",
                json=request_body,
                stream=True,
                timeout=self.valves.timeout
            )
            
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        data = line[6:]  # Remove 'data: ' prefix
                        if data.strip() == '[DONE]':
                            break
                        try:
                            parsed = json.loads(data)
                            if 'choices' in parsed and parsed['choices']:
                                delta = parsed['choices'][0].get('delta', {})
                                content = delta.get('content', '')
                                if content:
                                    yield content
                        except json.JSONDecodeError:
                            continue
                            
        except requests.exceptions.RequestException as e:
            yield f"🚫 StudioLink Connection Error: {str(e)}"
        except Exception as e:
            yield f"🚫 StudioLink Error: {str(e)}"

    def _non_stream_response(self, request_body: Dict) -> Iterator[str]:
        """Handle non-streaming response from LM Studio"""
        try:
            request_body["stream"] = False
            response = requests.post(
                f"{self.get_base_url()}/v1/chat/completions",
                json=request_body,
                timeout=self.valves.timeout
            )
            
            response.raise_for_status()
            result = response.json()
            
            if 'choices' in result and result['choices']:
                content = result['choices'][0]['message']['content']
                yield content
            else:
                yield "🚫 No response from LM Studio model"
                
        except requests.exceptions.RequestException as e:
            yield f"🚫 StudioLink Connection Error: {str(e)}"
        except Exception as e:
            yield f"🚫 StudioLink Error: {str(e)}"

    def status(self) -> Dict[str, Any]:
        """Get StudioLink status information"""
        try:
            discovery = self.discover_lm_studio()
            models = self.get_models()
            
            return {
                "name": "StudioLink",
                "version": "1.0.0",
                "description": "LM Studio Bridge for OpenWebUI",
                "lm_studio": discovery,
                "models_available": len(models),
                "models": [model["name"] for model in models],
                "configuration": {
                    "host": self.valves.lm_studio_host,
                    "port": self.valves.lm_studio_port,
                    "auto_discovery": self.valves.auto_discovery,
                    "health_check": self.valves.health_check,
                    "streaming": self.valves.streaming
                }
            }
        except Exception as e:
            return {
                "name": "StudioLink",
                "version": "1.0.0",
                "error": str(e)
            }
