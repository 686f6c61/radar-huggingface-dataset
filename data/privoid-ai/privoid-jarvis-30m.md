# Privoid-ai/Privoid-Jarvis-30M

## Resumen

Privoid Jarvis 30M es un modelo de lenguaje de 29,9 millones de parámetros desarrollado por Privoid-ai, entrenado desde cero (tokenizador, arquitectura y bucle de entrenamiento propios) para una tarea muy concreta: convertir una petición en lenguaje natural en una llamada a herramienta exacta en formato JSON. Está pensado para operar como capa intermedia detrás de un modelo conversacional: el modelo grande habla con el usuario y delega en Jarvis la resolución de la intención y los argumentos, devolviendo la llamada o una lista vacía `[]` cuando ninguna herramienta encaja.

Su relevancia radica en el tamaño: con apenas 30M de parámetros y licencia Apache-2.0, está diseñado para ejecutarse en dispositivo (on-device) y en entornos con recursos muy limitados, donde desplegar un modelo de cientos de millones de parámetros no es viable. Emplea una arquitectura transformer de estilo Llama con tokenizador SentencePiece propio y se distribuye también en formato GGUF.

El modelo se entrenó en dos fases sobre una única GPU NVIDIA L4: un calentamiento en inglés con texto web educativo (0,66B tokens, 89,8 minutos) y un ajuste específico para tool calling con 20.013 ejemplos de petición-llamada (2,9 minutos). Su ámbito es el inglés y su alcance funcional está acotado a los conjuntos de herramientas con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, entrenado desde cero |
| Parametros totales | 29.893.120 (29,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye version GGUF; niveles concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de estilo Llama construido íntegramente desde cero, con pesos inicializados aleatoriamente, tokenizador SentencePiece propio y bucle de entrenamiento propio. No parte de ningún modelo preentrenado. El entrenamiento se realizó en dos etapas sobre una sola NVIDIA L4: primero un calentamiento en inglés sobre texto web educativo de FineWeb-Edu (0,66B tokens en 89,8 minutos) y después un ajuste para tool calling sobre 20.013 ejemplos de petición y llamada (2,9 minutos), con parada temprana tras cuatro épocas sin mejora y mejor época en la tercera de siete.

Los datos de la fase específica provienen de tres conjuntos: AmazonScience/massive (herramientas de asistente de voz), google/mobile-actions (funciones de teléfono) y clinc/clinc_oos (peticiones fuera de alcance que deben devolver `[]`). La tarea se formula como generación de una lista JSON de llamadas, con decodificación greedy y comparación de llamadas y argumentos ignorando orden, mayúsculas y espacios extra. No se documentan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de llamadas a herramienta en JSON a partir de una petición en inglés.
- Detección de intención y extracción de argumentos (slot filling) para las herramientas soportadas.
- Selección del conjunto de herramientas mediante el parámetro `Toolset`: `assistant` (herramientas de asistente de voz de MASSIVE) o `phone` (funciones de Mobile Actions).
- Devolución de lista vacía `[]` cuando ninguna herramienta encaja, aunque con tasa de acierto baja (ver benchmarks).
- Manejo de contexto temporal en las peticiones de Mobile Actions (fecha y hora inyectadas en el prompt).
- Soporte de tool calling y function calling como tarea principal del modelo.
- No se documentan capacidades de razonamiento multi-paso, agentes autónomos, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistentes de voz en dispositivo: Jarvis traduce peticiones como «wake me up at five am this week» en la llamada `alarm_set` con sus argumentos, sin salir del dispositivo y con un modelo de 30M.
- Automatización de funciones de teléfono: con el toolset `phone` resuelve crear contactos, enviar correos o similares a partir de instrucciones en lenguaje natural, incluyendo extracción de nombres, teléfonos y correos.
- Capa de enrutamiento detrás de un LLM conversacional: un modelo mayor gestiona el diálogo y delega en Jarvis la resolución determinista de la llamada, reduciendo coste y latencia en la parte estructurada.
- Integración en pipelines de function calling: al emitir JSON validado (97,7% de JSON válido en el peor conjunto de test) puede conectarse a ejecutores de acciones con validación previa.
- Prototipado y educación: al ser entrenado desde cero con código y bucle propios y licencia Apache-2.0, sirve como referencia reproducible de un modelo pequeño de tool calling.
- Despliegue en hardware embebido o móvil: su tamaño y la disponibilidad de GGUF permiten inferencia local en entornos sin GPU dedicada.
- Filtrado de peticiones fuera de alcance: puede usarse para descartar consultas que no corresponden a ninguna herramienta, aunque su tasa de rechazo correcto es muy baja y requiere un modelo complementario.

## Benchmarks y rendimiento

Resultados en conjuntos de test oficiales (MASSIVE: 2.974 peticiones; Mobile Actions: 961; clinc_oos: 1.000), comparados con dos modelos preentrenados ajustados con los mismos datos, formato de prompt y criterio de parada:

| Modelo | Parámetros | MASSIVE exact match | MASSIVE intent accuracy | MASSIVE argument F1 | Mobile Actions exact match | Fuera de alcance rechazado correctamente |
|---|---|---|---|---|---|---|
| Privoid Jarvis 30M | 29,9M | 52,6% | 79,6% | 61,7% | 78,6% | 5,5% |
| Google FunctionGemma 270M | 268,1M | 67,3% | 86,3% | 76,1% | 88,4% | 19,4% |
| Qwen3-0.6B-Base | 596,0M | 69,5% | 87,0% | 79,3% | 93,1% | 41,4% |

| Modelo | MASSIVE: `[]` devuelto por error (menor es mejor) | Mobile Actions: nombres de herramienta correctos | JSON válido (peor conjunto) |
|---|---|---|---|
| Privoid Jarvis 30M | 0,6% | 97,3% | 97,7% |
| Google FunctionGemma 270M | 0,4% | 99,1% | 99,7% |
| Qwen3-0.6B-Base | 1,8% | 99,9% | 100,0% |

Notas de medición: decodificación greedy, salida válida en JSON y comparación de llamadas y argumentos ignorando orden, mayúsculas y espacios. El argument F1 se calcula sobre pares nombre-valor y no es el F1 de slots del paper de MASSIVE, por lo que no es directamente comparable con él. La cifra de FunctionGemma corresponde a un ajuste propio bajo el mismo criterio, no a la reportada por Google (85% en Mobile Actions con su propia puntuación).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,9M parámetros); en torno a 30-60 MB en cuantizaciones de 4-8 bits, según el nivel elegido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una NVIDIA L4, y para inferencia basta una RTX 3060 o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, y también en CPU y dispositivos móviles.
- Opciones de despliegue: transformers, llama.cpp y Ollama mediante los pesos GGUF publicados; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MASSIVE exact match | Mobile Actions EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Privoid Jarvis 30M | 29,9M | no disponible | 52,6% | 78,6% | Apache-2.0 | Hugging Face, GGUF |
| Google FunctionGemma 270M | 268,1M | no disponible | 67,3% | 88,4% | no disponible en la información | Hugging Face |
| Qwen3-0.6B-Base | 596,0M | no disponible | 69,5% | 93,1% | no disponible en la información | Hugging Face |

Jarvis es entre 9 y 20 veces más pequeño que las alternativas, con una precisión inferior en todas las métricas, especialmente en el rechazo de peticiones fuera de alcance (5,5% frente a 19,4% y 41,4%). Su ventaja es el coste de despliegue y la ejecución en dispositivo.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte de otros idiomas.
- Ámbito funcional cerrado: únicamente resuelve las herramientas de los conjuntos `assistant` y `phone`; fuera de ellas su comportamiento no está garantizado.
- Rechazo de peticiones fuera de alcance muy débil (5,5% correcto), con ejemplos de la model card en los que inventa llamadas como `qa_stock` o `qa_factoid` ante consultas que deberían devolver `[]`.
- Riesgo de alucinación en argumentos y nombres de herramienta; el 97,3% de nombres correctos en Mobile Actions implica un 2,7% de fallo.
- Precisión global inferior a modelos mayores: 52,6% de exact match en MASSIVE frente a 67-69% de las alternativas.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero conviene validar el modelo en el dominio concreto antes de producción, dado su bajo rendimiento en rechazo.
- No dispone de capacidades de razonamiento multi-paso ni de agente autónomo; debe combinarse con un modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Jarvis-30M
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Mobile Actions: https://huggingface.co/datasets/google/mobile-actions
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
