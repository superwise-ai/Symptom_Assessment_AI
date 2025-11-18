"""
CSS Styles for SympAI Components

This module provides CSS styling for various components.
"""


def get_common_styles():
    """
    Get common CSS styles used across all components.

    Returns:
        str: CSS styles as HTML string
    """
    return """
    <style>
        /* Import Inter font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        /* Common styles */
        .main .block-container {
            padding-top: 0rem;
            padding-bottom: 2rem;
        }
        
        .main .block-container > div:first-child {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }
        
        .stApp > div:first-child {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }
        
        .main .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        
        .stApp > div {
            gap: 0 !important;
        }
        
        .stApp .main .block-container {
            margin-left: 0 !important;
        }
        
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: #c1c1c1;
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: #a8a8a8;
        }
        
        /* Text colors */
        .stMarkdown, .stMarkdown * {
            color: #31333f !important;
        }
        
        .stHeader, .stHeader * {
            color: #31333f !important;
        }
        
        .stSubheader, .stSubheader * {
            color: #31333f !important;
        }
        
        .main div, .main div * {
            color: #31333f !important;
        }
        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #ff4d4d 0%, #ff0000 50%, #cc0000 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 0.75rem 2rem;
            font-size: 1.2rem;
            font-weight: 900;
            box-shadow: 0 4px 15px rgba(255, 0, 0, 0.3);
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
          
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(255, 0, 0, 0.4);
        }
           
        .stButton > button:active {
            transform: translateY(0);
        }

    </style>
    """


def get_component_specific_styles(component_name):
    """
    Get component-specific CSS styles.

    Args:
        component_name: Name of the component

    Returns:
        str: CSS styles as HTML string
    """
    if component_name == "landing_page":
        return """
        <style>
            /* Image Banner Styles */
            .image-banner {
                height: 500px;
                position: relative;
                display: flex;
                align-items: center;
                margin: 2rem 0;
                border-radius: 15px;
                overflow: hidden;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            }
            
            .image-banner::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: rgba(0, 0, 0, 0.3);
                z-index: 1;
            }
            
            .banner-content {
                position: relative;
                z-index: 2;
                max-width: 1500px;
                margin: 0 auto;
                padding: 0 2rem;
                width: 100%;
            }
            
            .banner-text {
                max-width: 600px;
                color: white;
            }
            
            .banner-title {
                color: white !important;
                font-size: 3rem;
                font-weight: 800;
                margin-bottom: 1.5rem;
                line-height: 1.2;
                text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
            }
            
            .banner-subtitle {
                color: rgba(255, 255, 255, 0.95) !important;
                font-size: 1.3rem;
                line-height: 1.6;
                margin-bottom: 2rem;
                font-weight: 300;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
            }
            
            .banner-features {
                display: flex;
                gap: 1rem;
                flex-wrap: wrap;
            }
            
            .banner-feature {
                display: flex;
                align-items: center;
                gap: 0.5rem;
                background: rgba(255, 255, 255, 0.2);
                padding: 0.75rem 1.5rem;
                border-radius: 25px;
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.3);
                font-weight: 600;
                color: white;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
            }
            
            .banner-feature .feature-icon {
                font-size: 1.2rem;
            }
            
            /* Healthcare Services Section */
            .healthcare-services-section {
                padding: 5rem 2rem;
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                position: relative;
            }
            
            .healthcare-services-section::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 1px;
                background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
            }
            
            .services-container {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 3rem;
                max-width: 1200px;
                margin: 0 auto;
            }
            
            .service-section {
                text-align: left;
                padding: 2.5rem 2rem;
                background: white;
                border-radius: 16px;
                border: 1px solid #e2e8f0;
                transition: all 0.3s ease;
                position: relative;
                overflow: hidden;
                box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
            }
            
            /* Emergency Card - Red Theme */
            .emergency-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 4px;
                background: linear-gradient(90deg, #ff4d4d, #ff6b6b, #ff4d4d);
                transform: scaleX(0);
                transition: transform 0.3s ease;
            }
            
            .emergency-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 25px rgba(255, 77, 77, 0.15);
                border-color: #ff4d4d;
            }
            
            .emergency-card:hover::before {
                transform: scaleX(1);
            }
            
            .emergency-card:hover .emergency-icon {
                transform: scale(1.1);
                background: rgba(255, 77, 77, 0.2);
            }
            
            /* Routine Card - Green Theme */
            .routine-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 4px;
                background: linear-gradient(90deg, #10b981, #059669, #10b981);
                transform: scaleX(0);
                transition: transform 0.3s ease;
            }
            
            .routine-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 25px rgba(16, 185, 129, 0.15);
                border-color: #10b981;
            }
            
            .routine-card:hover::before {
                transform: scaleX(1);
            }
            
            .routine-card:hover .routine-icon {
                transform: scale(1.1);
                background: rgba(16, 185, 129, 0.2);
            }
            
            /* Wellness Card - Blue Theme */
            .wellness-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 4px;
                background: linear-gradient(90deg, #3b82f6, #1d4ed8, #3b82f6);
                transform: scaleX(0);
                transition: transform 0.3s ease;
            }
            
            .wellness-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 25px rgba(59, 130, 246, 0.15);
                border-color: #3b82f6;
            }
            
            .wellness-card:hover::before {
                transform: scaleX(1);
            }
            
            .wellness-card:hover .wellness-icon {
                transform: scale(1.1);
                background: rgba(59, 130, 246, 0.2);
            }
            
            .service-icon {
                width: 60px;
                height: 60px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.5rem;
                margin-bottom: 1.5rem;
                border: 2px solid;
                transition: all 0.3s ease;
            }
            
            .emergency-icon {
                background: rgba(255, 77, 77, 0.1);
                border-color: #ff4d4d;
                color: #ff4d4d;
            }
            
            .routine-icon {
                background: rgba(16, 185, 129, 0.1);
                border-color: #10b981;
                color: #10b981;
            }
            
            .wellness-icon {
                background: rgba(59, 130, 246, 0.1);
                border-color: #3b82f6;
                color: #3b82f6;
            }
            
            .service-category {
                font-size: 0.85rem;
                font-weight: 600;
                margin-bottom: 1.5rem;
                text-transform: uppercase;
                letter-spacing: 1px;
                position: relative;
                display: inline-block;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            /* Emergency Category - Red */
            .emergency-category {
                color: #ff4d4d;
            }
            
            .emergency-category::after {
                content: '';
                position: absolute;
                bottom: -4px;
                left: 0;
                width: 30px;
                height: 2px;
                background: linear-gradient(90deg, #ff4d4d, #ff6b6b);
                border-radius: 1px;
            }
            
            /* Routine Category - Green */
            .routine-category {
                color: #10b981;
            }
            
            .routine-category::after {
                content: '';
                position: absolute;
                bottom: -4px;
                left: 0;
                width: 30px;
                height: 2px;
                background: linear-gradient(90deg, #10b981, #059669);
                border-radius: 1px;
            }
            
            /* Wellness Category - Blue */
            .wellness-category {
                color: #3b82f6;
            }
            
            .wellness-category::after {
                content: '';
                position: absolute;
                bottom: -4px;
                left: 0;
                width: 30px;
                height: 2px;
                background: linear-gradient(90deg, #3b82f6, #1d4ed8);
                border-radius: 1px;
            }
            
            .service-title {
                color: #1a202c !important;
                font-size: 1.5rem;
                font-weight: 700;
                margin-bottom: 1.5rem;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.3;
                letter-spacing: -0.025em;
            }
            
            .service-description {
                color: #6c757d !important;
                font-size: 0.9rem;
                line-height: 1.6;
                margin: 0;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                font-weight: 400;
            }
            
            /* Bottom Section */
            .bottom-section {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 0;
                padding: 0;
                background: white;
                max-width: 1200px;
                margin: 2rem auto 0;
                border-radius: 12px;
                overflow: hidden;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            }
            
            .medical-team-section {
                background: #F87171;
                padding: 2.5rem 2rem;
                text-align: left;
                position: relative;
                color: white;
            }
            
            .medical-team-title {
                font-size: 0.9rem !important;
                font-weight: 700;
                color: white !important;
                margin-bottom: 1.5rem !important;
                text-transform: uppercase !important;
                letter-spacing: 1px;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            .medical-team-content {
                display: flex;
                flex-direction: column;
                gap: 0.3rem;
            }
            
            .medical-team-content div {
                color: white !important;
                font-size: 2.4rem !important;
                font-weight: 700 !important;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
                line-height: 1.2 !important;
            }
            
            .trust-section {
                background: white;
                padding: 2.5rem 2rem;
                position: relative;
            }
            
            .trust-title {
                color: #1f2937 !important;
                font-size: 1.3rem;
                font-weight: 700;
                margin-bottom: 1.5rem;
                text-align: left;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            .trust-features {
                display: flex;
                flex-direction: column;
                gap: 0.8rem;
            }
            
            .trust-item {
                color: #374151;
                font-size: 1rem;
                font-weight: 500;
                padding: 0.5rem 0;
                display: flex;
                align-items: center;
                gap: 0.8rem;
                position: relative;
                padding-left: 1.5rem;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            .trust-item::before {
                content: '✓';
                position: absolute;
                left: 0;
                color: #ff4d4d;
                font-weight: bold;
                font-size: 1.1rem;
            }
            
            /* Landing page specific styles - content only */
            .landing-content {
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                min-height: auto;
                text-align: center;
                padding: 2rem;
                background: white;
                position: relative;
                margin: 1rem 0;
                border-radius: 12px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            }
            
            .landing-content::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 2px;
                background: #ff4d4d;
                border-radius: 12px 12px 0 0;
            }
                        
            .welcome-title {
                color: #ff4d4d !important;
                font-size: 2.5rem;
                font-weight: 700;
                margin-bottom: 1rem;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.2;
                letter-spacing: -0.025em;
            }
            
            .welcome-subtitle {
                color: #6c757d !important;
                font-size: 1.1rem;
                line-height: 1.6;
                margin-bottom: 2rem;
                text-align: center;
                font-weight: 400;
                max-width: 500px;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            /* Button styling */
            .stButton > button {
                background: linear-gradient(135deg, #ff4d4d 0%, #ff6b6b 50%, #ff4d4d 100%);
                color: white;
                border: none;
                border-radius: 25px;
                padding: 1rem 2.5rem;
                font-size: 1rem;
                font-weight: 700;
                box-shadow: 0 4px 15px rgba(255, 77, 77, 0.3);
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                text-transform: uppercase;
                letter-spacing: 0.5px;
                position: relative;
                overflow: hidden;
                min-width: 280px;
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            }
            
            .stButton > button::before {
                content: '';
                position: absolute;
                top: 0;
                left: -100%;
                width: 100%;
                height: 100%;
                background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
                transition: left 0.5s;
            }
            
            .stButton > button:hover {
                transform: translateY(-4px) scale(1.02);
                box-shadow: 0 15px 35px rgba(255, 77, 77, 0.5);
                background: linear-gradient(135deg, #ff6b6b 0%, #ff4d4d 50%, #ff6b6b 100%);
            }
            
            .stButton > button:hover::before {
                left: 100%;
            }
            
            .stButton > button:active {
                transform: translateY(-2px) scale(1.01);
                box-shadow: 0 8px 25px rgba(255, 77, 77, 0.4);
            }
            
            /* Specific styling for the symptom assessment button */
            .stButton > button[kind="primary"] {
                background: linear-gradient(135deg, #ff4d4d 0%, #ff6b6b 50%, #ff4d4d 100%);
                animation: pulse 2s infinite;
            }
            
            @keyframes pulse {
                0% {
                    box-shadow: 0 8px 25px rgba(255, 77, 77, 0.4);
                }
                50% {
                    box-shadow: 0 8px 25px rgba(255, 77, 77, 0.6);
                }
                100% {
                    box-shadow: 0 8px 25px rgba(255, 77, 77, 0.4);
                }
            }
            
            /* Responsive Design */
            @media (max-width: 768px) {
                .image-banner {
                    height: 400px;
                    margin: 1rem 0;
                }
                
                .banner-title {
                    font-size: 2.2rem;
                }
                
                .banner-subtitle {
                    font-size: 1.1rem;
                }
                
                .banner-features {
                    flex-direction: column;
                    gap: 1rem;
                }
                
                .banner-feature {
                    justify-content: center;
                }
                
                .services-container {
                    grid-template-columns: repeat(2, 1fr);
                    gap: 2rem;
                }
                
                .service-section {
                    padding: 2rem 1.5rem;
                }
                
                .service-title {
                    font-size: 1.5rem;
                }
                
                .healthcare-services-section {
                    padding: 3rem 1rem;
                }
                
                @media (max-width: 480px) {
                    .services-container {
                        grid-template-columns: 1fr;
                        gap: 1.5rem;
                    }
                    
                    .service-section {
                        padding: 2rem 1.5rem;
                    }
                    
                    .service-title {
                        font-size: 1.4rem;
                    }
                    
                .healthcare-services-section {
                    padding: 2rem 1rem;
                }
                
                .landing-content {
                    padding: 1.5rem;
                    margin: 0.5rem 0;
                }
                
                .welcome-title {
                    font-size: 2rem;
                    margin-bottom: 0.8rem;
                }
                
                .welcome-subtitle {
                    font-size: 1rem;
                    margin-bottom: 1.5rem;
                }
                
                .stButton > button {
                    min-width: 250px;
                    padding: 0.8rem 2rem;
                    font-size: 0.9rem;
                }
                
                .bottom-section {
                    grid-template-columns: 1fr;
                    margin: 1.5rem auto 0;
                }
                
                .medical-team-section {
                    padding: 2rem 1.5rem;
                }
                
                .trust-section {
                    padding: 2rem 1.5rem;
                }
                
                .medical-team-content div {
                    font-size: 0.9rem;
                }
                
                .trust-item {
                    font-size: 0.9rem;
                }
                
                .trust-title {
                    font-size: 1.1rem;
                }
            }
            }
        </style>
        """

    elif component_name == "header":
        return """
        <style>
            /* Header specific styles */
            .header-container {
                background: linear-gradient(135deg, #ff4d4d 0%, #ff0000 50%, #cc0000 100%);
                padding: 1rem 1rem 1rem 1rem;
                border-radius: 0;
                margin: 0;
                margin-bottom: 2rem;
                box-shadow: 0 2px 4px rgba(255, 0, 0, 0.15);
                border-bottom: 1px solid #e5e7eb;
                position: relative;
                top: 0;
            }
            
            .header-content {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
            }
            
            .header-left {
                display: flex;
                align-items: center;
                gap: 1rem;
            }
            
            .header-left img {
                height: 28px;
                width: auto;
                filter: brightness(0) invert(1);
            }
            
            .header-left div {
                display: flex;
                flex-direction: column;
                gap: 0.05rem;
            }
            
            .header-title {
                color: white !important;
                font-size: 1.6rem;
                font-weight: bold;
                margin: 0;
                text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
            }
            
            .header-tagline {
                color: white !important;
                font-size: 0.85rem;
                font-weight: 400;
                opacity: 0.95;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
                margin: 0;
            }
        </style>
        """

    else:
        return ""


def get_emergency_styles():
    """
    Get emergency alert specific styles.

    Returns:
        str: CSS styles as HTML string
    """
    return """
    <style>
        .emergency-alert {
            background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 1rem 0;
            animation: pulse 2s infinite;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        
        .ai-assessment {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1rem;
            border-radius: 10px;
            color: white;
            margin: 1rem 0;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
    </style>
    """


def get_assessment_background_styles():
    """
    Get assessment background styles based on assessment type.

    Returns:
        str: CSS styles as HTML string
    """
    return """
    <style>
        /* Assessment background styles */
        .assessment-urgent {
            background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
            border-left: 4px solid #f44336;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
            box-shadow: 0 2px 8px rgba(244, 67, 54, 0.1);
        }
        
        .assessment-routine {
            background: linear-gradient(135deg, #e8f5e8 0%, #c8e6c9 100%);
            border-left: 4px solid #4caf50;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
            box-shadow: 0 2px 8px rgba(76, 175, 80, 0.1);
        }
        
        .assessment-general {
            background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
            border-left: 4px solid #2196f3;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
            box-shadow: 0 2px 8px rgba(33, 150, 243, 0.1);
        }
        
        /* Assessment type indicators */
        .assessment-type-urgent {
            background: #f44336;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.8rem;
            font-weight: bold;
            display: inline-block;
            margin-bottom: 0.5rem;
        }
        
        .assessment-type-routine {
            background: #4caf50;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.8rem;
            font-weight: bold;
            display: inline-block;
            margin-bottom: 0.5rem;
        }
        
        .assessment-type-general {
            background: #2196f3;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.8rem;
            font-weight: bold;
            display: inline-block;
            margin-bottom: 0.5rem;
        }
        
        .assessment-warning {
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border-left: 4px solid #ff9800;
            padding: 1rem;
            border-radius: 8px;
            margin: 1rem 0;
            box-shadow: 0 2px 8px rgba(255, 152, 0, 0.1);
        }
        
        .assessment-type-warning {
            background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            font-weight: bold;
            text-align: center;
            margin: 1rem 0;
            box-shadow: 0 2px 4px rgba(255, 152, 0, 0.3);
        }
        
        /* API Warning Styles */
        .api-warning {
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border: 1px solid #ffc107;
            border-left: 4px solid #ff9800;
            padding: 1.5rem;
            border-radius: 12px;
            margin: 1rem 0;
            box-shadow: 0 4px 12px rgba(255, 152, 0, 0.1);
            position: relative;
            overflow: hidden;
        }
        
        .api-warning::before {
            content: '';
            position: absolute;
            top: 0;
            right: 0;
            width: 60px;
            height: 60px;
            background: rgba(255, 152, 0, 0.1);
            border-radius: 50%;
            transform: translate(20px, -20px);
        }
        
        .api-warning h4 {
            color: #856404;
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1rem;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .api-warning p {
            color: #856404;
            font-size: 0.9rem;
            line-height: 1.6;
            margin-bottom: 0.8rem;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .api-warning ul {
            color: #856404;
            font-size: 0.9rem;
            line-height: 1.6;
            margin-bottom: 1rem;
            padding-left: 1.5rem;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .api-warning strong {
            color: #856404;
            font-weight: 600;
        }
        
        /* Quick Overview Metrics Styles - Font Only */
        .metric-label {
            font-size: 0.9rem;
            color: #6c757d;
            margin-bottom: 0.5rem;
            font-weight: 500;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .metric-value {
            font-size: 1.2rem;
            color: #212529;
            font-weight: 600;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .metric-value-large {
            font-size: 1.3rem;
            color: #212529;
            font-weight: 700;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        .metric-value-small {
            font-size: 1rem;
            color: #212529;
            font-weight: 600;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        /* Responsive design for metrics */
        @media (max-width: 768px) {
            .metric-label {
                font-size: 0.8rem;
            }
            
            .metric-value {
                font-size: 1.1rem;
            }
            
            .metric-value-large {
                font-size: 1.5rem;
            }
            
            .metric-value-small {
                font-size: 1rem;
            }
        }
        
        @media (max-width: 480px) {
            .metric-label {
                font-size: 0.75rem;
            }
            
            .metric-value {
                font-size: 1rem;
            }
            
            .metric-value-large {
                font-size: 1.3rem;
            }
            
            .metric-value-small {
                font-size: 0.9rem;
            }
        }
    </style>
    """


def get_disclaimer_dialog_styles():
    """
    Get CSS styles for the disclaimer dialog modal.

    Returns:
        str: CSS styles as HTML string
    """
    return """
    <style>
        .disclaimer-container {
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border: 2px solid #ffc107;
            border-left: 5px solid #ff9800;
            padding: 2rem;
            border-radius: 10px;
            margin: 2rem 0;
            box-shadow: 0 4px 20px rgba(255, 152, 0, 0.3);
        }
        .disclaimer-header {
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 1rem;
            color: #d32f2f;
        }
        .disclaimer-text {
            line-height: 1.8;
            margin-bottom: 1.5rem;
            color: #333;
        }
    </style>
    """
