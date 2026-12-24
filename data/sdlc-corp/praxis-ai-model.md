# SDLC-Corp/Praxis-AI-Model

## Resumen

Praxis-AI-Model es un clasificador tabular de scikit-learn desarrollado por SDLC-Corp que predice el nivel de rendimiento de un estudiante (`Good`, `Average` o `Needs Improvement`) a partir de tres señales academicas (asistencia, nota de test y nota de tarea, todas en escala 0-100) y la asignatura cursada (Math, Science, English, History y Computer Science). A cada prediccion le acompana una probabilidad por clase y un conjunto de recomendaciones de aprendizaje generadas por un motor de reglas determinista y auditable, separado del modelo.

Tecnicamente es un `Pipeline` de scikit-learn 1.9.1 que aplica un `OneHotEncoder` sobre la asignatura y alimenta un `RandomForestClassifier` de 100 arboles con profundidad maxima 8. El artefacto pesa aproximadamente 1 MB, se serializa en formato joblib, funciona solo en CPU con inferencia del orden de milisegundos y se distribuye junto a una interfaz Gradio y un script de entrenamiento reproducible con semilla fija.

Su relevancia es limitada y de caracter educativo: el propio autor lo etiqueta como modelo de demostracion entrenado sobre 600 registros sinteticos generados aleatoriamente, sin integracion en ningun sistema de produccion. Es util como ejemplo de pipeline tabular ligero, explicable y reproducible, no como herramienta para decisiones sobre estudiantes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `OneHotEncoder` + `RandomForestClassifier` (100 arboles, profundidad maxima 8) |
| Parametros totales | No disponible (modelo basado en arboles; no se declara numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular; 4 variables de entrada) |
| Tipos de cuantizacion | No disponible (no se publican pesos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | joblib (`models/student_model.joblib`, serializacion basada en pickle) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular clasico en dos etapas dentro de un `Pipeline` de scikit-learn. La primera etapa codifica la variable categorica `subject` mediante `OneHotEncoder`; la segunda es un `RandomForestClassifier` con 100 arboles y profundidad maxima 8 que devuelve una de tres clases (`Good`, `Average`, `Needs Improvement`) junto con la probabilidad de cada clase. Las variables numericas de entrada son `attendance`, `quiz_score` y `assignment_score`, todas en rango 0-100.

El entrenamiento se realizo sobre un conjunto sintetico de 600 registros generados aleatoriamente mediante un generador con semilla (`data/synthetic_students.csv`). Segun el autor, las metricas reflejan la capacidad del modelo para reproducir la formula que genero las etiquetas, no su comportamiento sobre estudiantes reales. No se documenta el uso de tecnicas de ajuste como RLHF o DPO, ni composicion de dataset mas alla del caracter sintetico. El aspecto tecnico diferencial es la separacion explicita entre el modelo predictivo y el motor de reglas (`src/recommend.py`): las recomendaciones se derivan de umbrales documentados y consejos por asignatura, auditables sin inspeccionar el bosque aleatorio.

## Capacidades

- Clasificacion tabular multiclase en tres categorias de rendimiento (`Good`, `Average`, `Needs Improvement`) con probabilidad por clase.
- Generacion de recomendaciones de aprendizaje deterministas y auditables mediante reglas de umbral documentadas.
- Guia especifica por asignatura para Math, Science, English, History y Computer Science.
- Explicabilidad por diseno: las recomendaciones no dependen del modelo y pueden revisarse sin analizar los arboles.
- Reproducibilidad completa: generador de datos con semilla, script de entrenamiento y metricas guardadas.
- Interfaz Python (API) y panel web Gradio.
- No soporta generacion de texto, razonamiento, codigo, matematicas avanzadas, vision, audio, tool calling ni agentes.

## Casos de uso

- Prototipado academico de sistemas de alerta temprana: el modelo sirve para construir una demo funcional de clasificacion de riesgo academico con datos simulados antes de disponer de un dataset real etiquetado.
- Docencia de machine learning: ejemplo completo y reproducible de pipeline tabular con `OneHotEncoder`, `RandomForestClassifier`, metricas y serializacion joblib, adecuado para practicas de clasificacion supervisada.
- Demostracion de IA explicable: el motor de reglas separado permite mostrar en un aula o taller como separar prediccion y recomendacion auditable, sin necesidad de tecnicas de atribucion sobre el modelo.
- Validacion de arquitecturas de despliegue ligero: con ~1 MB de artefacto y ejecucion solo en CPU, sirve para probar integraciones de un endpoint de inferencia tabular en un servicio pequeno.
- Generacion de recomendaciones didacticas en entornos simulados: el panel Gradio permite introducir notas y obtener categoria, probabilidades y consejos por asignatura para escenarios ficticios.
- Pruebas de contrato de API de clasificacion tabular: util como modelo de relleno en pipelines de CI/CD que necesitan un clasificador tabular estable, rapido y con dependencias minimas antes de conectar el modelo real.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados; `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Student performance classification | Synthetic students (`data/synthetic_students.csv`), split test | Test accuracy (synthetic) | 0,842 |
| Student performance classification | Synthetic students (`data/synthetic_students.csv`), split test | Macro F1 (synthetic) | 0,851 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas sobre datos sinteticos. Estas cifras miden la reproduccion de la formula generadora de etiquetas, no el rendimiento sobre estudiantes reales.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia solo en CPU. El peso del artefacto joblib es de aproximadamente 1 MB.
- GPU recomendadas: no aplica; el modelo se ejecuta en CPU.
- Cabe en cualquier GPU de consumo (y en cualquier CPU moderna) por su huella minima; no necesita aceleracion.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3.12 y scikit-learn 1.9.1 exactamente (la version de serializacion), o mediante el panel Gradio incluido. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: el autor indica inferencia del orden de milisegundos; no se publican cifras concretas de latencia ni throughput.
- Advertencia de seguridad: el formato joblib es pickle-based; solo deben cargarse ficheros de fuentes de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Praxis-AI-Model (SDLC-Corp) | scikit-learn, Random Forest tabular | No disponible (artefacto ~1 MB) | No aplica (4 variables) | Accuracy 0,842 y macro F1 0,851 en datos sinteticos | No disponible | Hugging Face, 0 descargas |
| no disponible | - | - | - | - | - | - |

No se dispone de modelos comparables identificados en la informacion proporcionada. Los modelos tabulares de referencia habituales (XGBoost, LightGBM, CatBoost) son librerias, no modelos publicados con pesos concretos comparables a este artefacto.

## Limitaciones y advertencias

- Modelo de demostracion: el autor advierte explicitamente de que no debe usarse para tomar decisiones sobre estudiantes reales.
- Entrenado con 600 registros completamente sinteticos generados aleatoriamente; las metricas no son extrapolables a datos reales.
- No integrado en ningun sistema de produccion de Praxis segun la model card.
- Licencia no disponible: no hay terminos claros para uso comercial; conviene tratarlo como no autorizado para explotacion comercial hasta que el autor la especifique.
- Formato joblib (pickle): riesgo de ejecucion de codigo arbitrario al cargar ficheros no confiables.
- Dependencia estricta de scikit-learn 1.9.1; cargar el artefacto con otra version puede fallar o producir comportamiento incorrecto.
- Solo en ingles; no se contemplan otros idiomas.
- Unicas entradas admitidas: asistencia, nota de test, nota de tarea y asignatura; no cubre variables socioeconomicas, historial ni contexto temporal.
- Al ser un Random Forest, las probabilidades pueden ser poco calibradas; no se documenta calibracion.
- Riesgo de alucinacion no aplicable en el sentido de modelos generativos; sin embargo, las recomendaciones provienen de reglas y no deben interpretarse como diagnostico pedagogico.
- No soporta texto libre, vision ni interacciones conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/SDLC-Corp/Praxis-AI-Model
- Artefacto del modelo: https://huggingface.co/SDLC-Corp/Praxis-AI-Model/resolve/main/models/student_model.joblib
- Miniatura: https://huggingface.co/SDLC-Corp/Praxis-AI-Model/resolve/main/docs/thumbnail.png
- Captura del panel: https://huggingface.co/SDLC-Corp/Praxis-AI-Model/resolve/main/docs/screenshot.png
- Dataset sintetico referenciado en la model card: `data/synthetic_students.csv` (dentro del repositorio)
- Script de reglas referenciado: `src/recommend.py` (dentro del repositorio)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos del propio repositorio de Hugging Face.
