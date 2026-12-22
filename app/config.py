import os

class Config:
    """Configuración del gateway."""
    
    SERVICES = {
        "code_generator": os.getenv('CODE_GENERATOR_URL', 'http://mls_code_generator:5050'),
        "code_assessment": os.getenv('CODE_ASSESSMENT_URL', 'http://mls_toolbox_code_assessment:5060'),
        "dataset_differences": os.getenv('DSDIFFERENCES_URL', 'http://mls_toolbox_dsdifferences:5070'),
    }
    
    ROUTES = {
        "/api/create_app": "code_generator",
        "/api/test_create_app": "code_generator",
        "/api/get_config": "code_generator",
        "/api/get_base_editor": "code_generator",
        "/api/get_editor": "code_generator",
        "/api/get_available_editor": "code_generator",
        "/api/upload": "code_assessment",
        "/api/analyze/<uuid>": "code_assessment",
        # Diferencias entre versiones de un dataset (mls_dsdifferences)
        "/api/dsd/health": "dataset_differences",
        "/api/dsd/dictionary": "dataset_differences",
        "/api/dsd/taxonomy": "dataset_differences",
        "/api/dsd/upload": "dataset_differences",
        "/api/dsd/compare/<uuid>": "dataset_differences",
        "/api/dsd/report/<uuid>": "dataset_differences",
    }
    
    # Configuración del servidor (desde variables de entorno)
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', '5000'))
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

