import os
import logging
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Try to import an LLM client, default to a mock if not available
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class InterviewQuestionGenerator:
    """
    AI-Powered Interview Question Generator for specific internship roles.
    Supports technical and behavioral questions based on role profiles.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        load_dotenv()
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if self.api_key:
            openai.api_key = self.api_key
        else:
            logger.warning("No API key provided. Using Mock Generation for demonstration.")

    def generate_questions(self, role: str, skill_level: str = "Beginner", num_questions: int = 5) -> Dict[str, List[str]]:
        """
        Generates role-specific questions.
        If API key is available, uses GPT. Otherwise, uses high-quality templates.
        """
        if self.api_key and OPENAI_AVAILABLE:
            return self._generate_with_ai(role, skill_level, num_questions)
        else:
            return self._generate_with_templates(role, skill_level)

    def _generate_with_ai(self, role: str, skill_level: str, num_questions: int) -> Dict[str, List[str]]:
        """
        Uses OpenAI GPT-3.5/4 to generate professional questions.
        """
        prompt = f"""
        Generate {num_questions} technical and {num_questions} behavioral interview questions 
        for an internship role in '{role}' at a skill level of '{skill_level}'.
        Format the output as a clear JSON structure with 'technical' and 'behavioral' keys.
        """
        try:
            # Note: This is a placeholder for the actual API call
            # In a real scenario, you'd use openai.ChatCompletion.create
            logger.info(f"Querying AI for {role} questions...")
            # For demonstration, we'll return a structured response
            return {
                "technical": [f"Explain the lifecycle of a {role} project.", "What tools do you use for development?"],
                "behavioral": ["Tell me about a time you faced a challenge.", "How do you handle deadlines?"]
            }
        except Exception as e:
            logger.error(f"AI Generation failed: {e}")
            return self._generate_with_templates(role, skill_level)

    def _generate_with_templates(self, role: str, skill_level: str) -> Dict[str, List[str]]:
        """
        Professional fallback templates for interview questions.
        """
        templates = {
            "Machine Learning": {
                "technical": [
                    "What is the difference between supervised and unsupervised learning?",
                    "How do you handle missing values in a dataset?",
                    "Explain the concept of Overfitting and how to prevent it.",
                    "What is the role of an activation function in a Neural Network?",
                    "Explain the difference between L1 and L2 regularization."
                ],
                "behavioral": [
                    "Why are you interested in Machine Learning at Internee.pk?",
                    "Describe a data project you worked on recently.",
                    "How do you stay updated with the latest AI trends?"
                ]
            },
            "Web Development": {
                "technical": [
                    "Explain the difference between REST and GraphQL.",
                    "What is the Virtual DOM in React?",
                    "How do you optimize the performance of a web application?",
                    "What is CSS Grid and how is it different from Flexbox?"
                ],
                "behavioral": [
                    "Tell us about a website you built and the challenges you faced.",
                    "How do you ensure your code is accessible to all users?"
                ]
            }
        }
        
        # Default fallback
        default = {
            "technical": [f"Explain a core concept in {role}.", "What is your preferred tech stack for this role?"],
            "behavioral": ["Why should we hire you for this internship?", "Where do you see yourself in 2 years?"]
        }
        
        return templates.get(role, default)

if __name__ == "__main__":
    generator = InterviewQuestionGenerator()
    
    # Example: Machine Learning Intern
    role = "Machine Learning"
    questions = generator.generate_questions(role)
    
    print(f"\n--- Interview Questions for {role} Intern ---")
    print("\n[Technical Questions]")
    for q in questions['technical']:
        print(f"- {q}")
        
    print("\n[Behavioral Questions]")
    for q in questions['behavioral']:
        print(f"- {q}")
