from django.http import HttpResponse

def pagina_inicio(request):
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sistema de Gestión Institucional</title>
        <style>
            /* 1. Reset básico para evitar márgenes ocultos del navegador */
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }

            /* 2. Técnica GRID para centrado perfecto absoluto */
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                height: 100vh; /* Altura completa de la ventana */
                width: 100vw;
                
                display: grid;          /* Activamos Grid */
                place-items: center;    /* Centra contenido horizontal y verticalmente */
                overflow-x: hidden;     /* Evita scroll lateral */
            }

            /* 3. Un contenedor maestro que agrupa Título + Cartas */
            .main-wrapper {
                text-align: center; /* Centra el texto del título */
                width: 100%;
                display: flex;
                flex-direction: column;
                align-items: center; /* Alinea los hijos (título y grid de cartas) al centro */
                gap: 60px; /* Espacio exacto entre título y cartas */
            }

            .main-title {
                color: white;
                font-size: 2.8rem;
                text-shadow: 0 4px 6px rgba(0,0,0,0.2);
                font-weight: 700;
                padding: 0 20px;
                letter-spacing: 1px;
            }

            /* 4. Contenedor de las cartas */
            .cards-container {
                display: flex;
                justify-content: center; /* Centra las cartas horizontalmente */
                align-items: center;
                flex-wrap: wrap; /* Permite que bajen si la pantalla es pequeña */
                gap: 40px; /* Espacio uniforme entre cartas */
                padding: 20px;
                max-width: 1200px;
            }

            /* Estilo Vidrio Opaco (Glassmorphism) */
            .card {
                background: rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(12px); /* Un poco más de blur para elegancia */
                -webkit-backdrop-filter: blur(12px);
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.3); /* Borde más visible */
                box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
                
                width: 280px;
                height: 320px; /* Altura fija para uniformidad */
                
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                
                color: white;
                text-decoration: none;
                transition: all 0.3s ease;
                cursor: pointer;
                padding: 20px;
            }

            .card:hover {
                transform: translateY(-10px) scale(1.02);
                background: rgba(255, 255, 255, 0.25);
                border-color: rgba(255, 255, 255, 0.8);
                box-shadow: 0 15px 40px rgba(0, 0, 0, 0.4);
            }

            h2 {
                margin: 20px 0 10px 0;
                font-size: 1.4rem;
                text-transform: uppercase;
                letter-spacing: 2px;
            }

            p {
                font-size: 0.95rem;
                opacity: 0.9;
                line-height: 1.5;
                max-width: 90%;
            }

            .icon {
                font-size: 4.5rem;
                filter: drop-shadow(0 2px 4px rgba(0,0,0,0.2));
            }
        </style>
    </head>
    <body>
        
        <div class="main-wrapper">
            <div class="main-title">Sistema de Gestión Institucional</div>

            <div class="cards-container">
                <a href="/admin/registro_calificaciones/calificacion/" class="card">
                    <span class="icon">📝</span>
                    <h2>Calificaciones</h2>
                    <p>Registro y consulta de notas estudiantiles por materia.</p>
                </a>
            </div>
        </div>

    </body>
    </html>
    """
    return HttpResponse(html_content)