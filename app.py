"""Streamlit application for AI Travel Planner."""

import streamlit as st
from dotenv import load_dotenv

from app.core.exceptions import ItineraryGenerationError, ValidationError
from app.services.generator.itinerary_generator import ItineraryGenerator
from app.services.itinerary.planner import TravelPlanner

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
)

# Custom CSS for better appearance
st.markdown("""
<style>
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1000px;
    }
    
    /* Header styling */
    .header-container {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .header-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .header-subtitle {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.1rem;
        font-weight: 400;
    }
    
    /* Form card styling */
    .form-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
        border: 1px solid #e8e8e8;
    }
    
    /* Input field styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem 1rem;
        font-size: 1rem;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stNumberInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem 1rem;
    }
    
    /* Button styling */
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stFormSubmitButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Result container styling */
    .result-container {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
        border: 1px solid #e8e8e8;
        margin-top: 2rem;
    }
    
    .result-header {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        font-size: 1.3rem;
        font-weight: 600;
    }
    
    /* Success message styling */
    .stSuccess {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Error and warning styling */
    .stWarning, .stError {
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Spinner styling */
    .stSpinner > div {
        border-radius: 10px;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #888;
        font-size: 0.9rem;
        margin-top: 3rem;
        border-top: 1px solid #e8e8e8;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .header-title {
            font-size: 1.8rem;
        }
        .header-subtitle {
            font-size: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header section
st.markdown("""
<div class="header-container">
    <div class="header-title">✈️ AI Travel Itinerary Planner</div>
    <div class="header-subtitle">Create your perfect personalized travel experience with AI</div>
</div>
""", unsafe_allow_html=True)

# Main content
col1, col2, col3 = st.columns([1, 3, 1])

with col2:
    # Form section
    st.markdown("### 🎯 Plan Your Trip")
    st.markdown("Fill in the details below to generate a customized itinerary tailored to your interests.")
    st.markdown("")
    
    with st.form("planner_form"):
        # Destination input with icon
        st.markdown("**🌍 Destination City**")
        city = st.text_input(
            "Destination City",
            placeholder="e.g., Tokyo, Paris, New York",
            help="Enter the city you want to visit",
            label_visibility="collapsed",
        )
        
        st.markdown("")
        
        # Duration input
        col_days1, col_days2 = st.columns([2, 3])
        with col_days1:
            st.markdown("**📅 Number of Days**")
            days = st.number_input(
                "Number of Days",
                min_value=1,
                max_value=30,
                value=3,
                help="How many days is your trip?",
                label_visibility="collapsed",
            )
        with col_days2:
            st.markdown("**💡 Trip Duration Tips**")
            st.caption("• 1-3 days: Weekend getaway\n• 4-7 days: Short vacation\n• 8+ days: Extended exploration")
        
        st.markdown("")
        
        # Interests input
        st.markdown("**🎨 Your Interests**")
        interests = st.text_input(
            "Your Interests",
            placeholder="e.g., food, history, art, nature, adventure, nightlife",
            help="Enter your interests separated by commas",
            label_visibility="collapsed",
        )
        
        # Popular interests chips
        st.caption("**Popular interests:** 🍜 Food • 🏛️ History • 🎨 Art • 🌿 Nature • 🎭 Culture • 🛍️ Shopping • 📸 Photography")
        
        st.markdown("")
        st.markdown("")
        
        submitted = st.form_submit_button("🗺️ Generate My Itinerary", use_container_width=True)

    # Handle form submission
    if submitted:
        if not city or not interests:
            st.warning("⚠️ Please fill in both the destination city and your interests to continue.")
        else:
            try:
                with st.spinner("✨ Crafting your personalized itinerary... This may take a moment."):
                    generator = ItineraryGenerator()
                    planner = TravelPlanner(generator=generator)
                    planner.set_city(city)
                    planner.set_days(days)
                    planner.set_interests(interests)
                    itinerary = planner.create_itinerary()

                st.success("🎉 Your itinerary is ready!")
                
                st.markdown("")
                
                # Results display
                st.markdown(f"""
                <div class="result-header">
                    📍 Your {days}-Day Adventure in {city}
                </div>
                """, unsafe_allow_html=True)
                
                # Itinerary content in an expander-like container
                with st.container():
                    st.markdown(itinerary)
                
                st.markdown("")
                
                # Action buttons
                col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
                with col_btn2:
                    st.download_button(
                        label="📥 Download Itinerary",
                        data=itinerary,
                        file_name=f"{city.lower().replace(' ', '_')}_{days}day_itinerary.md",
                        mime="text/markdown",
                        use_container_width=True,
                    )

            except ValidationError as e:
                st.error(f"❌ **Validation Error:** {e.message}")
            except ItineraryGenerationError as e:
                st.error(f"❌ **Generation Failed:** {e.message}")
            except Exception as e:
                st.error(f"❌ **Unexpected Error:** {e}")

# Footer
st.markdown("""
<div class="footer">
    Made with ❤️ using AI | Plan smarter, travel better
</div>
""", unsafe_allow_html=True)


