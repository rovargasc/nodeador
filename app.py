from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

NODOS = {
    # --- Obligatorios (todas las rutas los incluyen) ---
    "intro-ia": {
        "id": "intro-ia",
        "nombre": "Aspectos básicos de la IA",
        "modulo": "01-fundamentos-contexto/01-aspectos-basicos",
        "nivel": "Básico",
        "duracion": "2 semanas",
        "horas": 6,
        "color": "verde",
        "obligatorio": True,
        "descripcion": "¿Qué es la IA?, tipos, conceptos fundamentales y panorama actual",
    },
    "etica-filosofia": {
        "id": "etica-filosofia",
        "nombre": "Perspectivas filosóficas",
        "modulo": "02-etica-filosofia-normativa/01-perspectivas-filosoficas",
        "nivel": "Básico/Intermedio",
        "duracion": "1.5 semanas",
        "horas": 5,
        "color": "azul",
        "obligatorio": True,
        "descripcion": "Fundamentos filosóficos y epistemológicos de la IA",
    },
    "etica-normativa": {
        "id": "etica-normativa",
        "nombre": "Normativa y ética",
        "modulo": "02-etica-filosofia-normativa/02-normativa-etica",
        "nivel": "Básico/Intermedio",
        "duracion": "1 semana",
        "horas": 5,
        "color": "azul",
        "obligatorio": True,
        "descripcion": "Regulación, marcos normativos y casos de estudio éticos",
    },
    # --- Fundamentos opcionales ---
    "historia-ia": {
        "id": "historia-ia",
        "nombre": "Historia y evolución",
        "modulo": "01-fundamentos-contexto/02-historia-evolucion",
        "nivel": "Básico",
        "duracion": "1 semana",
        "horas": 4,
        "color": "verde",
        "obligatorio": False,
        "descripcion": "Hitos históricos y evolución de la inteligencia artificial",
    },
    "metodos-campos": {
        "id": "metodos-campos",
        "nombre": "Métodos y campos de la IA",
        "modulo": "01-fundamentos-contexto/03-metodos-campos",
        "nivel": "Intermedio",
        "duracion": "1.5 semanas",
        "horas": 6,
        "color": "verde",
        "obligatorio": False,
        "descripcion": "Principales métodos y áreas de aplicación de la IA",
    },
    # --- Ética opcional ---
    "etica-impacto": {
        "id": "etica-impacto",
        "nombre": "Impacto multidimensional",
        "modulo": "02-etica-filosofia-normativa/03-impacto-multidimensional",
        "nivel": "Básico/Intermedio",
        "duracion": "1 semana",
        "horas": 5,
        "color": "azul",
        "obligatorio": False,
        "descripcion": "Impacto social, económico y ambiental de la IA",
    },
    "etica-equidad": {
        "id": "etica-equidad",
        "nombre": "Equidad e inclusión",
        "modulo": "02-etica-filosofia-normativa/04-equidad-inclusion",
        "nivel": "Intermedio",
        "duracion": "1 semana",
        "horas": 5,
        "color": "azul",
        "obligatorio": False,
        "descripcion": "Sesgos algorítmicos y diseño inclusivo en IA",
    },
    # --- Formación técnica ---
    "prog-basica": {
        "id": "prog-basica",
        "nombre": "Fundamentos de programación",
        "modulo": "03-formacion-tecnica/01-fundamentos-programacion",
        "nivel": "Básico",
        "duracion": "3 semanas",
        "horas": 14,
        "color": "beige",
        "obligatorio": False,
        "descripcion": "Python, pandas y visualización de datos",
    },
    "prog-avanzada": {
        "id": "prog-avanzada",
        "nombre": "Programación avanzada",
        "modulo": "03-formacion-tecnica/02-programacion-avanzada",
        "nivel": "Avanzado",
        "duracion": "2 semanas",
        "horas": 10,
        "color": "beige",
        "obligatorio": False,
        "descripcion": "Pipelines de entrenamiento y optimización de modelos",
    },
    # --- IA generativa y educación ---
    "gen-principios": {
        "id": "gen-principios",
        "nombre": "Principios de IA generativa",
        "modulo": "04-ia-generativa-educacion/01-principios-ia-generativa",
        "nivel": "Básico",
        "duracion": "1.5 semanas",
        "horas": 4.5,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Fundamentos de modelos generativos de texto, imagen y audio",
    },
    "gen-educacion": {
        "id": "gen-educacion",
        "nombre": "Transformaciones educativas",
        "modulo": "04-ia-generativa-educacion/02-transformaciones-educativas",
        "nivel": "Básico",
        "duracion": "1 semana",
        "horas": 5,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Cómo la IA transforma los procesos educativos",
    },
    "gen-ensenanza": {
        "id": "gen-ensenanza",
        "nombre": "Enseñanza con IA",
        "modulo": "04-ia-generativa-educacion/03-ensenanza-con-ia",
        "nivel": "Intermedio",
        "duracion": "1.5 semanas",
        "horas": 6,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Estrategias pedagógicas con herramientas de IA",
    },
    "gen-aprendizaje": {
        "id": "gen-aprendizaje",
        "nombre": "Aprendizaje con IA",
        "modulo": "04-ia-generativa-educacion/04-aprendizaje-con-ia",
        "nivel": "Intermedio",
        "duracion": "1 semana",
        "horas": 5,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Analítica del aprendizaje y personalización educativa",
    },
    "gen-texto": {
        "id": "gen-texto",
        "nombre": "Mundo: Palabra",
        "modulo": "04-ia-generativa-educacion/05-mundo-palabra",
        "nivel": "Intermedio",
        "duracion": "1.5 semanas",
        "horas": 6,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Modelos de lenguaje, LLMs y generación de texto",
    },
    "gen-imagen": {
        "id": "gen-imagen",
        "nombre": "Mundo: Imágenes",
        "modulo": "04-ia-generativa-educacion/06-mundo-imagenes",
        "nivel": "Intermedio",
        "duracion": "1.5 semanas",
        "horas": 6,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Modelos de generación y análisis de imágenes",
    },
    "gen-audio": {
        "id": "gen-audio",
        "nombre": "Mundo: Sonidos",
        "modulo": "04-ia-generativa-educacion/07-mundo-sonidos",
        "nivel": "Avanzado",
        "duracion": "1 semana",
        "horas": 5,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Modelos de generación y síntesis de audio",
    },
    "gen-investigacion": {
        "id": "gen-investigacion",
        "nombre": "IA e investigación",
        "modulo": "04-ia-generativa-educacion/08-ia-investigacion",
        "nivel": "Avanzado",
        "duracion": "2 semanas",
        "horas": 8,
        "color": "naranja",
        "obligatorio": False,
        "descripcion": "Metodologías de investigación con IA",
    },
    # --- IA y territorio ---
    "territorio": {
        "id": "territorio",
        "nombre": "IA al servicio del territorio",
        "modulo": "05-ia-territorio/01-ia-servicio-territorio",
        "nivel": "Avanzado",
        "duracion": "2 semanas",
        "horas": 8,
        "color": "morado",
        "obligatorio": False,
        "descripcion": "Aplicaciones geoespaciales y análisis territorial con IA",
    },
}

NODOS_OBLIGATORIOS = ["intro-ia", "etica-filosofia", "etica-normativa"]

RUTAS = {
    "ruta_express": {
        "id": "ruta_express",
        "nombre": "Ruta Express",
        "descripcion": (
            "Visión rápida de la IA y su impacto educativo. "
            "Ideal para quienes tienen poco tiempo y quieren entender el panorama general."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "gen-principios",
            "gen-educacion",
        ],
    },
    "ruta_fundamentos": {
        "id": "ruta_fundamentos",
        "nombre": "Ruta Fundamentos Completos",
        "descripcion": (
            "Bases sólidas en IA, ética y aplicaciones educativas, "
            "incluyendo un primer contacto con programación en Python."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "historia-ia",
            "etica-impacto",
            "etica-equidad",
            "prog-basica",
            "gen-principios",
            "gen-educacion",
        ],
    },
    "ruta_practica_guiada": {
        "id": "ruta_practica_guiada",
        "nombre": "Ruta Práctica Guiada",
        "descripcion": (
            "Enfoque en aplicación práctica con ejercicios guiados. "
            "Para usuarios con conocimientos previos que quieren aprender haciendo."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "metodos-campos",
            "prog-basica",
            "gen-principios",
            "gen-texto",
        ],
    },
    "ruta_proyectos": {
        "id": "ruta_proyectos",
        "nombre": "Ruta Proyectos",
        "descripcion": (
            "Formación completa con proyectos en múltiples modalidades generativas. "
            "Combina ética profunda, programación y práctica en texto e imágenes."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "historia-ia",
            "metodos-campos",
            "etica-impacto",
            "etica-equidad",
            "prog-basica",
            "prog-avanzada",
            "gen-principios",
            "gen-educacion",
            "gen-texto",
            "gen-imagen",
        ],
    },
    "ruta_especializacion": {
        "id": "ruta_especializacion",
        "nombre": "Ruta Especialización",
        "descripcion": (
            "Profundización técnica y en investigación con IA. "
            "Para perfiles avanzados que buscan resultados concretos en poco tiempo."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "metodos-campos",
            "prog-avanzada",
            "gen-principios",
            "gen-investigacion",
        ],
    },
    "ruta_profesional": {
        "id": "ruta_profesional",
        "nombre": "Ruta Profesional Completa",
        "descripcion": (
            "Formación integral en todas las dimensiones de la IA: "
            "técnica, ética, educativa y territorial. La ruta más completa del programa."
        ),
        "nodos": NODOS_OBLIGATORIOS + [
            "historia-ia",
            "metodos-campos",
            "etica-impacto",
            "etica-equidad",
            "prog-basica",
            "prog-avanzada",
            "gen-principios",
            "gen-educacion",
            "gen-ensenanza",
            "gen-aprendizaje",
            "gen-texto",
            "gen-imagen",
            "gen-audio",
            "gen-investigacion",
            "territorio",
        ],
    },
}


AJUSTES_OBJETIVO = {
    "tecnico":       0.8,
    "investigacion": 0.4,
    "docencia":      0.0,
    "etica":        -0.4,
    "general":      -0.8,
}

LABELS_OBJETIVO = {
    "docencia":      "integrar la IA en tu práctica de enseñanza",
    "etica":         "comprender el impacto ético y social de la IA",
    "tecnico":       "desarrollar proyectos técnicos con IA",
    "investigacion": "investigar con herramientas de IA",
    "general":       "explorar el panorama general de la IA",
}


def calcular_puntaje(conocimiento_ia, programacion, objetivos):
    """
    conocimiento_ia: 0–3  (peso 1.2×; es un curso de IA)
    programacion:    0–3  (peso 0.8×)
    objetivos:       lista de strings; el ajuste es el promedio de todos los seleccionados
    """
    puntaje = int(conocimiento_ia) * 1.2 + int(programacion) * 0.8
    if objetivos:
        ajuste = sum(AJUSTES_OBJETIVO.get(o, 0) for o in objetivos) / len(objetivos)
        puntaje += ajuste
    return max(0.0, puntaje)


def nodeador_model(rol, conocimiento_ia, programacion, objetivos, tiempo):
    puntaje = calcular_puntaje(conocimiento_ia, programacion, objetivos)
    tiempo_score = {"poco": 0, "medio": 1, "alto": 2}.get(tiempo, 0)

    if puntaje < 1.5:
        return "ruta_express" if tiempo_score == 0 else "ruta_fundamentos"
    if puntaje < 3.2:
        return "ruta_practica_guiada" if tiempo_score <= 1 else "ruta_proyectos"
    return "ruta_especializacion" if tiempo_score == 0 else "ruta_profesional"


def generar_explicacion(rol, conocimiento_ia, programacion, objetivos, tiempo, ruta_id):
    intro_rol = {
        "docente":      "Como docente o formador/a",
        "investigador": "Como investigador/a",
        "estudiante":   "Como estudiante",
        "profesional":  "Como profesional de otro sector",
        "gestor":       "Desde tu rol de gestión o administración",
    }.get(rol, "Según tu perfil")

    if objetivos:
        focos = [LABELS_OBJETIVO.get(o, o) for o in objetivos]
        if len(focos) == 1:
            foco_txt = focos[0]
        else:
            foco_txt = ", ".join(focos[:-1]) + " y " + focos[-1]
    else:
        foco_txt = "tu objetivo de formación"

    ia_lvl = int(conocimiento_ia)
    prog_lvl = int(programacion)

    if ia_lvl == 0 and prog_lvl == 0:
        base = "tu punto de partida es desde cero en IA y programación"
    elif ia_lvl >= 2 or prog_lvl >= 2:
        base = "ya cuentas con experiencia previa en IA o en programación"
    else:
        base = "tienes un contacto inicial con estas tecnologías"

    return (
        f"{intro_rol}, con interés en {foco_txt}, "
        f"y dado que {base}, esta ruta se ajusta a tu disponibilidad y punto de partida."
    )


@app.route("/")
def home():
    return jsonify({
        "api": "Nodeador",
        "endpoints": {
            "GET /rutas": "Lista todas las rutas disponibles",
            "POST /nodeador": "Recibe perfil y devuelve ruta recomendada",
        }
    })


@app.route("/nodeador", methods=["POST"])
def nodeador():
    data = request.json
    rol             = data.get("rol", "")
    conocimiento_ia = data.get("conocimiento_ia", "0")
    programacion    = data.get("programacion", "0")
    objetivos       = data.get("objetivos", ["general"])   # ahora es lista
    tiempo          = data.get("tiempo", "poco")

    ruta_id = nodeador_model(rol, conocimiento_ia, programacion, objetivos, tiempo)
    ruta    = RUTAS[ruta_id]

    nodos_completos = [NODOS[nid] for nid in ruta["nodos"]]
    horas_total     = sum(n["horas"] for n in nodos_completos)
    explicacion     = generar_explicacion(
        rol, conocimiento_ia, programacion, objetivos, tiempo, ruta_id
    )

    return jsonify({
        "ruta":        ruta_id,
        "nombre":      ruta["nombre"],
        "descripcion": ruta["descripcion"],
        "explicacion": explicacion,
        "nodos":       nodos_completos,
        "total_horas": horas_total,
        "total_nodos": len(nodos_completos),
    })


@app.route("/rutas", methods=["GET"])
def listar_rutas():
    resumen = []
    for r in RUTAS.values():
        nodos = [NODOS[nid] for nid in r["nodos"]]
        resumen.append({
            "id":          r["id"],
            "nombre":      r["nombre"],
            "descripcion": r["descripcion"],
            "total_nodos": len(nodos),
            "total_horas": sum(n["horas"] for n in nodos),
        })
    return jsonify(resumen)


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
