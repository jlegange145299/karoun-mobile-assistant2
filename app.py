"""
Mobile-Optimized Menu Assistant Application
Specifically designed for iPhone and mobile devices
"""

import time
import streamlit as st
from typing import Optional

def demo_generate_video(script: str) -> str:
    """Demo video generation that returns a placeholder video"""
    time.sleep(2)
    return "https://photosfordidd.s3.eu-central-1.amazonaws.com/Ani+en-CA-ClaraNeural.mp4"

def demo_chat_response(user_input: str) -> str:
    """Generate demo responses based on user input"""
    user_lower = user_input.lower()
    
    if any(word in user_lower for word in ['menu', 'food', 'dish', 'eat']):
        return """🍽️ **Karoun Restaurant Menu**

**Popular Dishes:**
• Kabab Torsh - $16
• Hummus & Pita - $8  
• Fresh Tabbouleh - $10
• Baklava - $6

What sounds good to you?"""
    
    elif any(word in user_lower for word in ['price', 'cost', 'expensive']):
        return """💰 **Our Pricing**

**Main Dishes:** $12-18
**Appetizers:** $6-10  
**Desserts:** $5-8
**Drinks:** $3-6

🎉 **Lunch Special:** 20% off Mon-Fri 11am-3pm!"""
    
    elif any(word in user_lower for word in ['hours', 'open', 'close', 'time']):
        return """🕐 **Restaurant Hours**

**Mon-Thu:** 11am - 9pm
**Fri-Sat:** 11am - 10pm  
**Sunday:** 12pm - 8pm

📍 123 Main Street
📞 Call for reservations!"""
    
    elif any(word in user_lower for word in ['vegetarian', 'vegan', 'dietary']):
        return """🌱 **Vegetarian & Vegan Options**

**Vegetarian:**
• Veggie Kabab with grilled vegetables
• Stuffed grape leaves (dolmas)
• Lentil soup
• Garden salads

**Vegan options** available - just ask your server!"""
    
    else:
        return f"""👋 Thanks for asking about "{user_input}"!

I can help you with:
• 🍽️ Menu & dishes
• 💰 Prices & specials  
• 🕐 Hours & location
• 🌱 Dietary options

What would you like to know?"""

def initialize_mobile_session_state():
    """Initialize session state for mobile app"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "current_video_url" not in st.session_state:
        st.session_state.current_video_url = None
    
    if "show_video" not in st.session_state:
        st.session_state.show_video = False
    
    if "video_key" not in st.session_state:
        st.session_state.video_key = 0
    
    if "mobile_sidebar_open" not in st.session_state:
        st.session_state.mobile_sidebar_open = False

def render_mobile_header():
    """Render mobile-optimized header"""
    # Mobile header with restaurant logo
    st.markdown("""
    <div style="text-align: center; padding: 10px 0; background: linear-gradient(135deg, #7A1214, #a01517); border-radius: 0 0 20px 20px; margin-bottom: 20px;">
        <img src="https://photosfordidd.s3.eu-central-1.amazonaws.com/Karoun+menu-1.png" 
             style="max-width: 90%; height: auto; border-radius: 10px;">
    </div>
    """, unsafe_allow_html=True)

def render_mobile_video(video_url: str, video_key: int):
    """Render mobile-optimized video player"""
    video_html = f"""
    <div style="
        position: sticky; 
        top: 0; 
        z-index: 1000; 
        background: white; 
        padding: 15px; 
        border-radius: 0 0 20px 20px; 
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
    ">
        <div style="text-align: center;">
            <h4 style="margin: 0 0 15px 0; color: #7A1214;">🎬 AI Assistant</h4>
            <video 
                controls 
                autoplay 
                muted 
                playsinline
                width="100%" 
                style="
                    border-radius: 15px; 
                    box-shadow: 0 6px 15px rgba(0,0,0,0.2); 
                    max-width: 350px;
                    border: 2px solid #7A1214;
                "
            >
                <source src="{video_url}" type="video/mp4">
                Your browser does not support the video tag.
            </video>
        </div>
    </div>
    """
    return video_html

def render_quick_actions():
    """Render quick action buttons for mobile"""
    st.markdown("### 🚀 Quick Questions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🍽️ Menu", use_container_width=True, type="secondary"):
            st.session_state.messages.append({"role": "user", "content": "What's on your menu?"})
            handle_mobile_response("What's on your menu?")
        
        if st.button("🕐 Hours", use_container_width=True, type="secondary"):
            st.session_state.messages.append({"role": "user", "content": "What are your hours?"})
            handle_mobile_response("What are your hours?")
    
    with col2:
        if st.button("💰 Prices", use_container_width=True, type="secondary"):
            st.session_state.messages.append({"role": "user", "content": "What are your prices?"})
            handle_mobile_response("What are your prices?")
        
        if st.button("🌱 Vegan", use_container_width=True, type="secondary"):
            st.session_state.messages.append({"role": "user", "content": "Do you have vegan options?"})
            handle_mobile_response("Do you have vegan options?")

def handle_mobile_response(prompt: str):
    """Handle response generation for mobile"""
    # Generate response
    response = demo_chat_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Generate video
    video_url = demo_generate_video(response)
    st.session_state.current_video_url = video_url
    st.session_state.show_video = True
    st.session_state.video_key += 1
    st.session_state.video_start_time = None
    
    st.rerun()

def render_mobile_chat():
    """Render mobile-optimized chat interface"""
    # Chat messages with mobile styling
    st.markdown("### 💬 Chat")
    
    # Display messages in mobile-friendly format
    for i, message in enumerate(st.session_state.messages[-6:]):  # Show last 6 messages
        if message["role"] == "user":
            st.markdown(f"""
            <div style="
                background: #e3f2fd; 
                padding: 12px 16px; 
                border-radius: 18px 18px 4px 18px; 
                margin: 8px 0 8px 20%; 
                border-left: 4px solid #2196f3;
                font-size: 16px;
            ">
                <strong>You:</strong> {message['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="
                background: #f5f5f5; 
                padding: 12px 16px; 
                border-radius: 18px 18px 18px 4px; 
                margin: 8px 20% 8px 0; 
                border-left: 4px solid #7A1214;
                font-size: 16px;
            ">
                <strong>🤖 Assistant:</strong><br>{message['content']}
            </div>
            """, unsafe_allow_html=True)
    
    # Mobile chat input
    if prompt := st.chat_input("Ask me anything about Karoun!", key="mobile_chat"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        handle_mobile_response(prompt)

def render_mobile_footer():
    """Render mobile footer with contact info"""
    st.markdown("---")
    
    # Contact preferences in mobile format
    with st.expander("📱 Stay Connected", expanded=False):
        st.markdown("**Get updates about specials & events!**")
        
        contact_method = st.selectbox(
            "How should we contact you?",
            ["📧 Email", "📱 WhatsApp", "📞 Phone"],
            key="mobile_contact"
        )
        
        frequency = st.selectbox(
            "How often?",
            ["✨ Special events only", "📅 Weekly specials", "🚫 Don't contact me"],
            key="mobile_frequency"
        )
        
        if st.button("💾 Save Preferences", use_container_width=True):
            st.success("✅ Preferences saved!")
    
    # Rating
    st.markdown("**Rate your experience:**")
    rating = st.select_slider(
        "How satisfied were you?",
        options=["😞", "😐", "🙂", "😊", "🤩"],
        value="😊",
        key="mobile_rating"
    )
    
    # Footer info
    st.markdown("""
    <div style="text-align: center; padding: 20px; background: #f8f9fa; border-radius: 15px; margin-top: 20px;">
        <h4 style="color: #7A1214; margin-bottom: 10px;">🏪 Karoun Restaurant</h4>
        <p style="margin: 5px 0;">📍 123 Main Street</p>
        <p style="margin: 5px 0;">📞 (555) 123-4567</p>
        <p style="margin: 5px 0;">🌐 www.karounrestaurant.com</p>
        <hr style="margin: 15px 0;">
        <small style="color: #666;">Mobile-optimized AI assistant demo</small>
    </div>
    """, unsafe_allow_html=True)

def main():
    """Main mobile application"""
    st.set_page_config(
        page_title="Karoun - Mobile",
        page_icon="🍽️",
        layout="centered",  # Better for mobile
        initial_sidebar_state="collapsed"  # Hide sidebar on mobile
    )
    
    # Mobile-specific CSS
    st.markdown("""
    <style>
    /* Mobile optimizations */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
        max-width: 100%;
    }
    
    /* Hide Streamlit elements that don't work well on mobile */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Mobile-friendly button styling */
    .stButton > button {
        width: 100%;
        border-radius: 25px;
        height: 50px;
        font-size: 16px;
        font-weight: 600;
        border: 2px solid #7A1214;
        background: white;
        color: #7A1214;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: #7A1214;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(122, 18, 20, 0.3);
    }
    
    /* Chat input styling */
    .stChatInput > div > div > input {
        border-radius: 25px;
        border: 2px solid #7A1214;
        font-size: 16px;
        padding: 12px 20px;
    }
    
    /* Mobile video styling */
    video {
        width: 100% !important;
        height: auto !important;
    }
    
    /* Responsive text */
    h1, h2, h3 {
        text-align: center;
    }
    
    /* Touch-friendly spacing */
    .element-container {
        margin-bottom: 1rem;
    }
    
    /* Hide sidebar toggle on mobile */
    .css-1d391kg {
        display: none;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize
    initialize_mobile_session_state()
    
    # Video at the very top (sticky)
    if st.session_state.show_video and st.session_state.current_video_url:
        # Auto-hide timer
        if st.session_state.get('video_start_time') is None:
            st.session_state.video_start_time = time.time()
        
        elapsed_time = time.time() - st.session_state.video_start_time
        estimated_duration = 15  # 15 seconds for mobile
        
        if elapsed_time > estimated_duration:
            st.session_state.show_video = False
            st.session_state.video_start_time = None
            st.rerun()
        
        # Render sticky video
        video_html = render_mobile_video(st.session_state.current_video_url, st.session_state.video_key)
        st.markdown(video_html, unsafe_allow_html=True)
        
        # Skip button
        if st.button("⏭️ Skip Video", use_container_width=True, type="secondary"):
            st.session_state.show_video = False
            st.session_state.video_start_time = None
            st.rerun()
        
        # Auto-refresh
        if elapsed_time < estimated_duration:
            time.sleep(1)
            st.rerun()
    
    # Header
    render_mobile_header()
    
    # Welcome message
    if len(st.session_state.messages) == 0:
        st.markdown("""
        <div style="text-align: center; padding: 20px; background: linear-gradient(135deg, #fff3e0, #fce4ec); border-radius: 20px; margin-bottom: 20px;">
            <h2 style="color: #7A1214; margin-bottom: 10px;">👋 Welcome to Karoun!</h2>
            <p style="font-size: 18px; margin-bottom: 15px;">Your AI menu assistant is here to help!</p>
            <p style="color: #666;">Tap a quick question below or ask me anything!</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Quick actions for first-time users
        render_quick_actions()
    
    # Chat interface
    render_mobile_chat()
    
    # Footer
    render_mobile_footer()

if __name__ == "__main__":
    main()