# SDLC-Corp/Praxis-AI-Model

## Resumen

Praxis-AI-Model es un modelo de clasificacion tabular publicado por SDLC-Corp en Hugging Face bajo el identificador `SDLC-Corp/Praxis-AI-Model`. No es un modelo de lenguaje: es un `Pipeline` de scikit-learn que combina un `OneHotEncoder` para la variable `subject` con un `RandomForestClassifier` de 100 arboles y profundidad maxima 8, serializado con joblib. Predice la categoria de rendimiento de un estudiante (`Good`, `Average`, `Needs Improvement`) a partir de cuatro entradas: porcentaje de asistencia, nota de cuestionario, nota de tareas y asignatura.

El modelo se presenta explicitamente como una demostracion educativa entrenada sobre un conjunto de datos sintetico de 600 registros generados aleatoriamente. Su utilidad practica es limitada por diseno: los autores advierten que las metricas reflejan la capacidad de reproducir la formula que genero las etiquetas, no el rendimiento sobre estudiantes reales, y que no esta integrado en ningun sistema de produccion de Praxis.

La relevancia del artefacto es metodologica mas que de rendimiento: ilustra un patron de separacion entre un modelo estadistico ligero (clasificacion con probabilidades por clase) y un motor de reglas determinista y auditable que genera recomendaciones de aprendizaje. Todo el flujo es reproducible (generador con semilla, script de entrenamiento y metricas guardadas) y se despliega solo en CPU con un fichero de aproximadamente 1 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `OneHotEncoder` (subject) + `RandomForestClassifier` (100 arboles, max_depth 8) |
| Parametros totales | No aplica (modelo de arboles, no neuronal); fichero de modelo de aproximadamente 1 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 4 columnas) |
| Tipos de cuantizacion | No disponible (no aplica; serializacion joblib) |
| Idiomas soportados | Ingles (`en`) en documentacion y etiquetas de asignatura |
| Licencia | No disponible |
| Formato de pesos | joblib (`models/student_model.joblib`, basado en pickle) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de aprendizaje supervisado para datos tabulares. La variable categorica `subject` (Math, Science, English, History, Computer Science) se transforma mediante one-hot encoding y se alimenta, junto con las tres variables numericas en rango 0-100 (`attendance`, `quiz_score`, `assignment_score`), a un bosque aleatorio de 100 arboles con profundidad maxima 8. La salida es una clase entre tres (`Good`, `Average`, `Needs Improvement`) acompanada de la probabilidad de cada clase via `predict_proba`.

El entrenamiento se realizo sobre un dataset completamente sintetico de 600 registros generados aleatoriamente con una semilla fija. No hay informacion sobre validacion cruzada, particiones de entrenamiento/validacion, ni sobre tecnicas de regularizacion o ajuste de hiperparametros mas alla de los valores indicados. El repositorio incluye un generador de datos con semilla y un script de entrenamiento que permiten reconstruir el modelo de extremo a extremo.

La innovacion tecnica destacable no esta en el modelo sino en su desacoplamiento: las recomendaciones de aprendizaje no las produce el bosque aleatorio, sino un motor de reglas determinista (`src/recommend.py`) con umbrales documentados y consejos especificos por asignatura. Esto permite auditar las recomendaciones sin inspeccionar el modelo.

## Capacidades

- Clasificacion tabular en tres clases (`Good`, `Average`, `Needs Improvement`) con probabilidades por clase.
- Entrada de cuatro columnas: `attendance`, `quiz_score`, `assignment_score` (0-100) y `subject`.
- Generacion de recomendaciones de aprendizaje mediante reglas deterministas y auditables basadas en umbrales y en la asignatura.
- Cobertura de cinco asignaturas: Math, Science, English, History y Computer Science.
- Reproducibilidad completa: generador de datos con semilla, script de entrenamiento y metricas guardadas.
- Interfaz doble: API de Python (via `joblib.load` y `predict`/`predict_proba`) y panel web con Gradio.
- Inferencia solo en CPU, sin dependencias de GPU ni servicios externos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Prototipado educativo y docencia: el modelo sirve como ejemplo reproducible de un flujo completo de clasificacion tabular con separacion entre modelo y reglas, adecuado para cursos de machine learning o de ingenieria de datos.
- Demostracion de IA explicable: al combinar probabilidades del bosque aleatorio con recomendaciones generadas por umbrales documentados, permite ilustrar como auditar las salidas de un sistema sin abrir el modelo.
- Validacion de pipelines de despliegue ligero: con un fichero de aproximadamente 1 MB y dependencias minimas (scikit-learn 1.9.1, joblib, pandas), sirve para probar integraciones de inferencia en CPU con latencia de milisegundos.
- Pruebas de interfaz con Gradio: el panel incluido permite validar flujos de entrada de formularios y presentacion de probabilidades por clase antes de construir una interfaz real.
- Generacion de datos sinteticos de referencia: el generador con semilla fija puede reutilizarse como base para construir conjuntos de prueba controlados en proyectos de analitica de aprendizaje.
- Evaluacion de estrategias de recomendacion basadas en reglas: el motor `src/recommend.py` permite experimentar con umbrales y consejos por asignatura de forma aislada respecto al clasificador.
- No es adecuado para decisiones sobre estudiantes reales, tal como advierte la propia model card.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) sobre el split de test del dataset sintetico `data/synthetic_students.csv`:

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| Accuracy | 0,842 | Synthetic students (test) | No |
| Macro F1 | 0,851 | Synthetic students (test) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los autores advierten que estas metricas miden la capacidad de reproducir la formula que genero las etiquetas sinteticas, no el rendimiento sobre estudiantes reales.

## Requisitos de hardware

- VRAM: no aplica; el modelo es solo CPU y ocupa aproximadamente 1 MB en disco.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: carga directa con `joblib.load` en Python 3.12 con scikit-learn 1.9.1; interfaz web con Gradio 6.33; descarga de pesos via `huggingface_hub`.
- Latencia: inferencia del orden de milisegundos segun la model card; no se publican cifras de throughput.
- Dependencias declaradas: `huggingface_hub`, `joblib`, `pandas`, `scikit-learn==1.9.1` (y Gradio para el panel).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion tabular de rendimiento estudiantil) ni resultados de terceros para contrastar.

## Limitaciones y advertencias

- Modelo de demostracion: la model card advierte explicitamente que no debe usarse para tomar decisiones sobre estudiantes reales.
- Entrenado sobre 600 registros sinteticos generados aleatoriamente; las metricas (accuracy 0,842, macro F1 0,851) no son extrapolables a datos reales.
- No integrado en ningun sistema de produccion de Praxis.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribucion.
- Sesgos: no hay informacion sobre sesgos demograficos, de genero, socioeconomicos o de otro tipo; el dataset sintetico no permite evaluarlos.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto libre), pero las recomendaciones dependen de umbrales fijos que pueden ser inadecuados fuera del dominio sintetico.
- Idioma: documentacion y etiquetas en ingles; no se declara soporte multilingue.
- Serializacion con joblib basada en pickle: solo deben cargarse ficheros de fuentes de confianza, tal como advierte la propia documentacion.
- Dependencia estricta de version: el modelo se serializo con scikit-learn 1.9.1 y debe cargarse con esa version exacta.
- Esquema de entrada rigido: las columnas deben llamarse `attendance`, `quiz_score`, `assignment_score` y `subject`; no se documenta manejo de valores faltantes ni fuera de rango.
- Sin informacion sobre validacion cruzada, particiones de entrenamiento ni ajuste de hiperparametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SDLC-Corp/Praxis-AI-Model
- Captura del panel Gradio: https://huggingface.co/SDLC-Corp/Praxis-AI-Model/resolve/main/docs/screenshot.png
- Repositorio de scikit-learn: https://scikit-learn.org/
- Gradio: https://www.gradio.app/
- Python: https://www.python.org/
