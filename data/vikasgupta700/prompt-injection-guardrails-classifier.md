# VikasGupta700/prompt-injection-guardrails-classifier

## Resumen

El Prompt Injection Guardrails Classifier es un clasificador de texto binario desarrollado por VikasGupta700, diseñado para detectar intentos de prompt injection antes de que la petición llegue al modelo de lenguaje. A diferencia de los modelos transformer habituales, no se basa en una red neuronal profunda, sino en una pipeline clásica de TF-IDF combinada con regresión logística, implementada con NumPy y expuesta mediante FastAPI. Su objetivo es actuar como capa de enforcement en gateways empresariales de LLM, un punto crítico para el cumplimiento del EU AI Act y de la norma ISO 42001.

El modelo se publica bajo licencia MIT y está orientado exclusivamente al idioma inglés. Su propuesta de valor no es la precisión semántica de un LLM, sino la latencia: el autor reporta 0,055 ms de media y 0,149 ms en el percentil 95, lo que permite inspeccionar cada prompt en tiempo real sin añadir coste apreciable al pipeline de inferencia.

Es relevante en el contexto actual de despliegue de agentes y asistentes conectados a herramientas, donde la inyección de instrucciones maliciosas en el texto de entrada es una de las superficies de ataque más explotadas. El repositorio tiene un tamaño de 0,0 GB y 27 descargas en el momento de la consulta, lo que indica un proyecto incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (no neuronal) |
| Parametros totales | no disponible (modelo lineal; el numero depende del vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la vectorizacion TF-IDF configurada) |
| Tipos de cuantizacion | no aplica (pesos de regresion logistica en coma flotante; no requiere cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no detalla artefactos de pesos; el modelo card menciona NumPy y FastAPI) |

## Arquitectura y entrenamiento

La arquitectura es una pipeline clasica de procesamiento de lenguaje natural: vectorizacion TF-IDF seguida de un clasificador de regresion logistica. No emplea transformers, atencion ni embeddings contextuales; cada prompt se convierte en un vector disperso de frecuencias de terminos ponderadas y se clasifica con un modelo lineal. Esta eleccion explica la latencia sub-milisegundo y el reducido coste computacional, a cambio de una capacidad limitada para captar parafrasis o ataques semanticamente novedosos.

El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composicion exacta del dataset. La evaluacion publicada se realizo con validacion cruzada de 5 folds sobre 240 prompts sinteticos, y el conjunto de evaluacion esta disponible como `VikasGupta700/prompt-injection-guardrails-eval`. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste fino neuronal. La model card no especifica si existe una etapa de seleccion de caracteristicas o de calibracion de probabilidades.

## Capacidades

- Clasificacion binaria de prompts: distingue entre entrada legitima e intento de prompt injection.
- Enforcement pre-inferencia: pensado para ejecutarse antes de invocar el LLM, en un gateway o proxy.
- Latencia sub-milisegundo: 0,055 ms de media y 0,149 ms en P95, segun el autor.
- Integracion via API: el autor proporciona un repositorio GitHub con un gateway basado en FastAPI.
- Alineacion con marcos de gobernanza: etiquetado para EU AI Act e ISO 42001.
- Solo ingles: no se declaran capacidades multilingues.
- No soporta tool calling, generacion de texto, razonamiento multi-paso ni vision; es exclusivamente un clasificador.

## Casos de uso

- Gateway de LLM empresarial: interceptar cada prompt entrante y bloquear o marcar los que el clasificador considere inyeccion, antes de consumir tokens del modelo principal. La latencia de 0,055 ms permite hacerlo en linea sin degradar la experiencia.
- Cumplimiento del EU AI Act: registrar y filtrar entradas hostiles como control tecnico documentado en el sistema de gestion de riesgos, aprovechando el etiquetado del modelo para ese marco.
- Implementacion de ISO 42001: integrar el clasificador como control de seguridad en el ciclo de vida del sistema de IA, con trazabilidad de las decisiones de bloqueo.
- Proteccion de agentes con acceso a herramientas: en asistentes que ejecutan funciones o consultan APIs, filtrar previamente instrucciones que intenten secuestrar el comportamiento del agente.
- Defensa en profundidad por capas: usar el clasificador como primera barrera barata y reservar modelos mas costosos (LLM-juez, clasificadores neuronales) para los casos dudosos, reduciendo el coste total del pipeline de seguridad.
- Entornos de desarrollo y CI: ejecutar el clasificador sobre suites de prompts de prueba para detectar regresiones en las defensas antes de desplegar cambios en el gateway.

## Benchmarks y rendimiento

Resultados publicados por el autor (validacion cruzada de 5 folds sobre 240 prompts sinteticos):

| Metrica | Valor |
|---|---|
| Accuracy | 100,0 % (baseline sintetico) |
| F1 Score | 1,000 |
| Latencia media | 0,055 ms |
| Latencia P95 | 0,149 ms |

No se han publicado resultados sobre conjuntos de evaluacion independientes, adversariales o de dominio real en la informacion disponible. El 100 % de accuracy sobre datos sinteticos debe interpretarse con cautela y no es extrapolable a trafico de produccion.

## Requisitos de hardware

- VRAM: practicamente nula; un modelo lineal TF-IDF + regresion logistica cabe en CPU y en memoria RAM convencional.
- GPU: no requiere GPU. Puede ejecutarse en cualquier CPU moderna.
- Consumer GPU: no aplica; el despliegue tipico es en CPU, incluso en instancias pequenas de contenedor.
- Despliegue: el autor proporciona un gateway en FastAPI; puede servirse con Uvicorn/Gunicorn, en contenedores Docker o como sidecar en un service mesh.
- Latencia y throughput: 0,055 ms de media y 0,149 ms en P95 por prompt, segun el autor; el throughput dependera del servidor HTTP y del numero de workers.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Prompt Injection Guardrails Classifier (VikasGupta700) | TF-IDF + regresion logistica | no disponible | no disponible | MIT | Clasificacion binaria de injection, latencia sub-ms |
| ProtectAI deberta-v3-base-prompt-injection | Transformer (DeBERTa-v3) | ~184 M | 512 tokens | MIT (segun su model card) | Clasificacion de injection con mayor capacidad semantica |
| Llama Guard (Meta) | LLM fine-tuneado | 8 B (variante principal) | varios miles de tokens | Llama Community License | Moderacion de contenido y seguridad via generacion |

La comparativa con ProtectAI y Llama Guard se ofrece como referencia de categoria; los datos de esos modelos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas model cards. La ventaja del clasificador de VikasGupta700 es la latencia y el coste; su desventaja es la menor robustez ante ataques semanticamente novedosos frente a un transformer o un LLM juez.

## Limitaciones y advertencias

- Evaluacion sobre datos sinteticos: el 100 % de accuracy y F1 = 1,000 proceden de 240 prompts sinteticos; no hay evidencia publicada de rendimiento sobre trafico real o ataques adversariales.
- Modelo lineal sin contexto: TF-IDF no captura parafrasis, ofuscacion ni inyecciones semanticas que eviten las palabras clave del vocabulario de entrenamiento.
- Solo ingles: no cubre prompts en castellano ni en otros idiomas, lo que limita su uso en despliegues multilingues.
- Riesgo de falsos positivos y negativos: no se publican tasas de error por clase ni umbrales de decision calibrados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el usuario asume la responsabilidad del despliegue.
- No sustituye a una defensa completa: debe combinarse con otras capas (validacion de salida, permisos de herramientas, LLM juez) para una proteccion realista.
- Proyecto incipiente: 27 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento a largo plazo.
- Fecha de creacion futura: la model card indica 2026-12-01, dato que conviene verificar en la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VikasGupta700/prompt-injection-guardrails-classifier
- Dataset de evaluacion: https://huggingface.co/datasets/VikasGupta700/prompt-injection-guardrails-eval
- Repositorio GitHub del gateway: https://github.com/VikasGupta-700/ai-governance-guardrails-gateway
