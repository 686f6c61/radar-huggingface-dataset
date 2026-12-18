# Sudhanshu619/Praxis-AI-Model

## Resumen

Praxis-AI-Model es un clasificador tabular de scikit-learn publicado por el usuario Sudhanshu619 bajo el nombre de proyecto StudentLearningAI. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un Random Forest de 100 arboles y profundidad maxima 8 que predice la categoria de rendimiento de un estudiante (Good, Average o Needs Improvement) a partir de cuatro variables de entrada: asistencia (%), nota de cuestionario, nota de tareas y asignatura.

El modelo se entrena sobre un conjunto de datos sinteticos generado aleatoriamente (480 muestras de entrenamiento y 120 de test tras un split estratificado 80/20) y se acompana de un motor de recomendaciones basado en reglas, sin aprendizaje automatico, que senala areas debiles y anade consejos por asignatura. La interfaz es una aplicacion Gradio ejecutable en CPU.

Su relevancia es limitada y de caracter educativo: sirve como demostracion reproducible de un flujo completo (generacion de datos, entrenamiento, evaluacion, inferencia y recomendaciones) y no como herramienta para tomar decisiones sobre estudiantes reales. El propio autor advierte de que las metricas reflejan la capacidad del modelo para reproducir la regla que genero las etiquetas sinteticas, no su precision en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), 100 arboles, max depth 8 |
| Parametros totales | no disponible (modelo basado en arboles, sin parametros en el sentido habitual) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular con 4 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que no se ha elegido licencia) |
| Formato de pesos | joblib (basado en pickle) |

## Arquitectura y entrenamiento

El modelo es un clasificador Random Forest de scikit-learn con 100 arboles y profundidad maxima 8, entrenado sobre un dataset sintetico de estudiantes generado con semilla 42 (`data/synthetic_students.csv`). Las caracteristicas de entrada son asistencia (%), nota de cuestionario, nota de tareas y asignatura; la salida es una de tres clases: Good, Average o Needs Improvement.

El entrenamiento utiliza un split estratificado 80/20 (480 muestras de entrenamiento y 120 de test). No hay informacion sobre tecnicas de regularizacion adicionales, ajuste de hiperparametros ni validacion cruzada mas alla del 5-fold reportado. El modelo se guardo con scikit-learn 1.9.1, version que debe respetarse al cargarlo. Las recomendaciones asociadas no provienen del modelo sino de un motor de reglas independiente (`src/recommend.py`).

## Capacidades

- Clasificacion tabular en tres categorias de rendimiento academico (Good, Average, Needs Improvement).
- Prediccion a partir de cuatro variables numericas y categoricas: asistencia, nota de cuestionario, nota de tareas y asignatura.
- Generacion de recomendaciones de aprendizaje mediante reglas deterministas que detectan areas debiles y anaden consejos especificos por asignatura.
- Interfaz web Gradio ejecutable en CPU (`app.py`).
- Reproducibilidad completa: generador de datos sinteticos, script de entrenamiento y metricas guardadas.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Demostracion educativa de un pipeline de machine learning: el repositorio incluye generacion de datos, entrenamiento, evaluacion y despliegue en Gradio, por lo que sirve para ensenar el ciclo completo a estudiantes con CPU y Python 3.12.
- Prototipado de sistemas de alerta temprana: el clasificador puede integrarse en un cuaderno o script para probar la logica de umbrales de asistencia y notas antes de sustituirlo por un modelo entrenado con datos reales.
- Pruebas unitarias de motores de recomendacion: el modulo `src/recommend.py` y su bateria de tests con pytest permiten validar reglas de negocio independientemente del modelo.
- Base para comparativas de modelos tabulares: al ser un Random Forest pequeno y reproducible, puede usarse como linea base frente a gradient boosting o redes tabulares en experimentos con datos sinteticos.
- Ejemplo de despliegue en Hugging Face Spaces: `app.py` actua como punto de entrada de Spaces, lo que permite publicar la demo sin infraestructura adicional.
- Validacion de carga de artefactos joblib: el ejemplo de `hf_hub_download` mas `joblib.load` sirve para documentar el riesgo de seguridad de los ficheros basados en pickle en un entorno controlado.
- No es adecuado para evaluar, clasificar o tomar decisiones sobre estudiantes reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset sintetico, no verificado):

| Metrica | Valor |
|---|---|
| Test accuracy (sintetico) | 0.842 |
| Train accuracy | 0.979 |
| 5-fold CV accuracy | 0.833 ± 0.028 |

El autor senala que la brecha entre train (0.979) y test (0.842) indica sobreajuste moderado y que estas cifras no dicen nada sobre el rendimiento con estudiantes reales. La matriz de confusion y los resultados por clase estan en `models/metrics.json`, no incluidos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest pequeno (100 arboles, profundidad 8) y la aplicacion Gradio esta disenada para ejecutarse en CPU.
- VRAM: no requiere GPU; no se ha publicado una estimacion de memoria, pero el artefacto joblib ocupa una fraccion muy pequena del repositorio (tamano total del repo: 0.0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: portatil o escritorio con Python 3.12 y scikit-learn 1.9.1.
- Opciones de despliegue: ejecucion local con `python app.py` (Gradio en http://127.0.0.1:7860) o publicacion como Hugging Face Space. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; al ser un Random Forest de 100 arboles, la inferencia es del orden de milisegundos por muestra en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia generica de la categoria (clasificacion tabular con scikit-learn), alternativas habituales serian Gradient Boosting o XGBoost, pero no se han encontrado datos de comparacion en la busqueda web.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Praxis-AI-Model | no disponible (Random Forest, 100 arboles) | no aplica | Test accuracy 0.842 (sintetico) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados aleatoriamente; no contiene datos de estudiantes reales.
- Las metricas (0.842 de accuracy en test) reflejan la reproduccion de la regla que genero las etiquetas sinteticas, no el rendimiento en el mundo real.
- El autor advierte explicitamente: no usar el modelo para tomar decisiones sobre estudiantes reales.
- Sobreajuste moderado: train accuracy 0.979 frente a test accuracy 0.842.
- No esta integrado en ningun sistema de produccion de Praxis.
- Licencia no elegida: no hay permisos claros para uso comercial ni redistribucion.
- Los artefactos joblib estan basados en pickle; cargar solo ficheros de confianza por riesgo de ejecucion de codigo arbitrario.
- Dependencia estricta de scikit-learn 1.9.1 para cargar el modelo guardado.
- Sin soporte multilingue, sin capacidades de lenguaje, vision ni audio; el alcance se limita a clasificacion tabular con cuatro caracteristicas.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Sudhanshu619/Praxis-AI-Model
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
