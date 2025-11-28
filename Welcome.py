import logging
import os

import streamlit as st

from src.utils import setup_logging

# Initialize logger
setup_logging()  # Set up logging configuration
logger = logging.getLogger(__name__)

# Set page config with title, icon, and layout
st.set_page_config(
    page_title="Document Assistant - Dheeraj Sajja", 
    page_icon="📚",
    layout="wide"
)


# Custom CSS to style the page and sidebar
def apply_custom_css() -> None:
    """Applies modern dark theme CSS styling to the Streamlit page and sidebar."""
    st.markdown(
        """
        <style>
        /* Import modern font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* Global styles */
        * {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Main app background - dark theme */
        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
            border-right: 1px solid #334155;
        }
        
        [data-testid="stSidebar"] * {
            color: #e2e8f0 !important;
        }
        
        /* Main content area */
        .block-container {
            padding: 2rem 3rem;
            max-width: 1200px;
        }
        
        /* Headers */
        h1 {
            color: #f1f5f9 !important;
            font-weight: 700 !important;
            font-size: 2.5rem !important;
            margin-bottom: 1.5rem !important;
            background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        h2 {
            color: #cbd5e1 !important;
            font-weight: 600 !important;
            margin-top: 2rem !important;
        }
        
        h3, h4 {
            color: #94a3b8 !important;
            font-weight: 500 !important;
        }
        
        /* Text and paragraphs */
        p, li, div {
            color: #cbd5e1 !important;
            line-height: 1.7 !important;
        }
        
        /* Buttons */
        .stButton button {
            background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
            color: white !important;
            border: none;
            border-radius: 8px;
            padding: 0.6rem 1.5rem;
            font-weight: 500;
            font-size: 0.95rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
        }
        
        /* Input fields */
        .stTextInput input, .stTextArea textarea {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            border-radius: 8px !important;
            color: #e2e8f0 !important;
            padding: 0.75rem !important;
        }
        
        .stTextInput input:focus, .stTextArea textarea:focus {
            border-color: #3b82f6 !important;
            box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2) !important;
        }
        
        /* Sidebar branding */
        .sidebar-brand {
            text-align: center;
            padding: 2rem 1rem;
            margin-bottom: 2rem;
            border-bottom: 1px solid #334155;
        }
        
        .brand-name {
            font-size: 1.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.25rem;
        }
        
        .brand-subtitle {
            font-size: 0.875rem;
            color: #94a3b8 !important;
            font-weight: 400;
        }
        
        /* Footer */
        .footer-text {
            text-align: center;
            padding: 1.5rem 1rem;
            margin-top: 2rem;
            border-top: 1px solid #334155;
            font-size: 0.875rem;
            color: #64748b !important;
        }
        
        /* Feature cards */
        .feature-card {
            background: rgba(30, 41, 59, 0.5);
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 1.5rem;
            margin: 1rem 0;
            backdrop-filter: blur(10px);
        }
        
        /* Markdown content */
        .stMarkdown {
            color: #cbd5e1 !important;
        }
        
        /* Links */
        a {
            color: #60a5fa !important;
            text-decoration: none;
        }
        
        a:hover {
            color: #93c5fd !important;
            text-decoration: underline;
        }
        
        /* Checkbox and radio */
        .stCheckbox, .stRadio {
            color: #e2e8f0 !important;
        }
        
        /* Slider */
        .stSlider {
            color: #e2e8f0 !important;
        }
        
        /* Number input */
        .stNumberInput input {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            color: #e2e8f0 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    logger.info("Applied modern dark theme CSS styling.")


# Function to display sidebar branding
def display_sidebar_branding() -> None:
    """Displays branding in the sidebar."""
    st.sidebar.markdown(
        """
        <div class="sidebar-brand">
            <div class="brand-name">Dheeraj Sajja</div>
            <div class="brand-subtitle">Document Assistant</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    logger.info("Displayed sidebar branding.")


# Function to display sidebar footer
def display_sidebar_footer() -> None:
    """Displays footer in the sidebar."""
    st.sidebar.markdown(
        """
        <div class="footer-text">
            © 2025 Dheeraj Sajja
        </div>
        """,
        unsafe_allow_html=True,
    )
    logger.info("Displayed sidebar footer.")


# Function to display main content
def display_main_content() -> None:
    """Displays the main welcome content on the page."""
    st.title("📚 Personal Document Assistant")
    
    st.markdown(
        """
        ### Welcome to Your AI-Powered Document Retrieval System
        
        A privacy-focused, local RAG (Retrieval-Augmented Generation) system that lets you chat with your documents 
        using state-of-the-art AI models—all running on your machine.
        """
    )
    
    # Feature cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <h3>🤖 Intelligent Chatbot</h3>
                <p>Have natural conversations with an AI assistant powered by local LLM models. 
                Get instant answers from your uploaded documents or general knowledge.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <h3>📄 Document Processing</h3>
                <p>Upload PDF documents and leverage hybrid search combining traditional text matching 
                with semantic vector search for accurate retrieval.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.markdown("---")
    
    st.markdown(
        """
        ### Getting Started
        
        1. **Upload Documents** - Navigate to the Upload Documents page to add your PDFs
        2. **Chat with AI** - Use the Chatbot page to ask questions about your documents
        3. **Enable RAG Mode** - Toggle RAG mode in the sidebar to search your documents
        
        **Choose a page from the sidebar to begin!**
        """
    )
    
    logger.info("Displayed main welcome content.")


# Main execution
if __name__ == "__main__":
    apply_custom_css()
    display_sidebar_branding()
    display_sidebar_footer()
    display_main_content()
