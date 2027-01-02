# sloweyne/parcel-router-vi-en

## Resumen
Parcel Router VI-EN es un clasificador de intenciones para solicitudes cortas de comercio electronico en vietnamita e ingles, desarrollado por sloweyne. No es un modelo de lenguaje neuronal: es un pipeline clasico de scikit-learn que combina extraccion de n-gramas de caracteres (2 a 5 gramos), ponderacion TF-IDF y regresion logistica multinomial, empaquetado junto a un archivo JSON de pesos y un script de inferencia en Python puro. Su tarea es enrutar un mensaje breve del usuario hacia una de cinco etiquetas: track, address, cancel, clarify u other.

El modelo esta pensado para ejecutarse en CPU sin dependencias de aprendizaje profundo, lo que lo hace adecuado para entornos con recursos muy limitados o para servir como componente de enrutamiento previo en sistemas de atencion al cliente. Se entrena desde cero sobre 320 filas sinteticas derivadas de 80 escenarios del dataset sloweyne/parcel-intent-vi-en, con evaluacion sobre 100 filas de test (25 por subconjunto: vietnamita, vietnamita sin acentos, ingles y mixto).

Su relevancia es acotada pero clara: demuestra un enfoque reproducible y ligero para clasificacion de intenciones con code-switching vietnamita-ingles, con artefactos auditables (codigo, pesos y predicciones de test publicados) y licencia MIT. No debe confundirse con un LLM ni usarse para tomar decisiones sobre pedidos sin intervencion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: TF-IDF sobre n-gramas de caracteres (2-5) + regresion logistica multinomial |
| Parametros totales | No disponible (no es una red neuronal; pesos almacenados en weights.json) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (clasificacion de frases cortas, sin ventana de contexto formal) |
| Tipos de cuantizacion | No disponible (no aplica; no hay pesos neuronales) |
| Idiomas soportados | Vietnamita (vi) e ingles (en), incluyendo texto mixto |
| Licencia | MIT |
| Formato de pesos | JSON (weights.json) acompanado de router.py; sin safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo normaliza mayusculas y acentos, extrae n-gramas de caracteres de longitud 2 a 5, los pondera con TF-IDF y entrena una regresion logistica multinomial con alpha 0.2 y semilla 42. El conjunto de entrenamiento consta de 320 filas sinteticas generadas a partir de 80 escenarios del dataset sloweyne/parcel-intent-vi-en. El pipeline se ejecuta integramente en CPU con la biblioteca estandar de Python y scikit-learn, sin pesos preentrenados ni GPU.

El proceso de entrenamiento incluye una comprobacion que valida las predicciones exportadas en JSON frente a las salidas de scikit-learn sobre las 420 filas totales (entrenamiento y test). La inferencia se realiza con router.py, que lee weights.json y devuelve una de las cinco etiquetas. Como baseline de comparacion se usa un clasificador por palabras clave que busca palabras o frases completas en orden de prioridad y recurre a clarify cuando no encuentra coincidencia.

## Capacidades
- Clasificacion de texto corto en cinco etiquetas: track, address, cancel, clarify y other.
- Manejo de code-switching vietnamita-ingles en una misma solicitud.
- Normalizacion de texto que elimina acentos, lo que permite procesar vietnamita sin diacriticos (con la contrapartida de fusionar palabras distintas).
- Ejecucion en CPU con Python y un archivo JSON, sin GPU ni librerias de inferencia neuronal.
- Reproducibilidad completa: codigo, pesos y predicciones de test publicados.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso
- Enrutamiento previo en atencion al cliente: clasificar mensajes breves de usuarios hacia track, address, cancel, clarify u other antes de pasarlos a un agente humano o a otro sistema, gracias a su bajo coste de ejecucion en CPU.
- Preprocesado en chatbots de comercio electronico vietnamita-ingles: detectar si un mensaje va sobre seguimiento de pedido frente a direccion o cancelacion, incluso con texto mixto entre ambos idiomas.
- Filtrado de ruido: enviar a clarify las solicitudes ambiguas o sin palabras clave reconocibles, reduciendo el volumen de casos que llegan a agentes especializados.
- Servicio en entornos sin GPU: desplegar el clasificador en un contenedor minimo con Python 3.12 y la biblioteca estandar, sin dependencias de frameworks de deep learning.
- Prototipado de datasets de intenciones: usar el pipeline y el dataset sintetico como plantilla para construir clasificadores similares en otros dominios de e-commerce.
- Baseline de comparacion: emplear el modelo y el baseline por palabras clave como referencia al evaluar clasificadores neuronales mas pesados sobre la misma tarea.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el split de test (100 filas, 25 por subconjunto):

| Subconjunto de test | Filas | Keyword macro-F1 | Classifier macro-F1 |
|---|---:|---:|---:|
| Todos | 100 | 0.4281 | 0.6248 |
| Vietnamita | 25 | 0.3203 | 0.5510 |
| Vietnamita sin acentos | 25 | 0.3203 | 0.5510 |
| Ingles | 25 | 0.5443 | 0.6727 |
| Mixto | 25 | 0.4653 | 0.7200 |

Ambos metodos eliminan acentos antes de puntuar, por lo que las filas emparejadas de vietnamita con y sin acentos producen predicciones identicas por construccion. Solo hay 25 escenarios sinteticos independientes en el split de test, y los resultados se obtuvieron tras corregir un fallo de normalizacion Unicode detectado en una evaluacion inicial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo no usa GPU y se ejecuta en CPU con Python y scikit-learn.
- GPU recomendadas: ninguna; el entrenamiento original se ejecuto en una Apple M5 Pro.
- Cabe en cualquier equipo: el artefacto se reduce a router.py y weights.json, sin requisitos de memoria propios de modelos neuronales.
- Opciones de despliegue: ejecucion directa con Python 3.12 en CPU mediante router.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Parcel Router VI-EN (sloweyne) | TF-IDF + regresion logistica | vi, en | MIT | Hugging Face |
| Baseline por palabras clave (incluido en la model card) | Reglas de coincidencia | vi, en | MIT | Incluido en el repositorio |
| Clasificadores neuronales de intenciones (p. ej. fine-tunes de BERT multilingue) | Transformer | multi | variable | No comparados en la informacion disponible |

No se dispone de datos de benchmarks de terceros ni de comparativas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Solo 25 escenarios sinteticos independientes en el split de test: los resultados tienen alta varianza y no garantizan generalizacion.
- Entrenamiento exclusivamente sintetico (320 filas de 80 escenarios), lo que limita la cobertura de lenguaje real.
- Error conocido: "Cancel my newsletter subscription" se clasifica como cancel cuando la etiqueta esperada es other; el modelo tambien confundio cinco solicitudes de direccion con tracking.
- La eliminacion de acentos fusiona palabras distintas en vietnamita, lo que introduce ambiguedad.
- El modelo devuelve una sugerencia de ruta; nunca debe conectarse directamente a cambios de pedidos sin validacion humana.
- Sin soporte de generacion, tool calling ni razonamiento multi-paso; es unicamente un clasificador de texto corto.
- Licencia MIT para codigo y pesos; el dataset de test procede de Parcel Intent VI-EN con licencia CC BY 4.0, por lo que su reutilizacion requiere atribucion.
- El autor recomienda inspeccionar el codigo de inferencia antes de ejecutarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sloweyne/parcel-router-vi-en
- Dataset: https://huggingface.co/datasets/sloweyne/parcel-intent-vi-en
- Demo comparativa: https://huggingface.co/spaces/sloweyne/parcel-intent-lab
- Predicciones de test: https://huggingface.co/sloweyne/parcel-router-vi-en/blob/main/predictions.json
- Codigo de inferencia: https://huggingface.co/sloweyne/parcel-router-vi-en/blob/main/router.py
- Pesos: https://huggingface.co/sloweyne/parcel-router-vi-en/blob/main/weights.json
