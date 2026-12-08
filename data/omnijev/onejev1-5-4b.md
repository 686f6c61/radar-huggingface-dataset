# OmniJev/OneJev1.5-4B

## Resumen

OneJev1.5-4B es un modelo de decisión multimodal de tipo "System One" desarrollado por OmniJev. Se trata de un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-4B sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los conjuntos de entrenamiento de diversos dataset públicos de decisión. El modelo no genera texto libre: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con una serie de preguntas tipadas, y devuelve en un único forward pass una probabilidad calibrada para cada opción de respuesta.

Su propuesta es relevante porque ataca un problema distinto al de los modelos conversacionales habituales: en lugar de producir lenguaje, emite decisiones cuantificadas y calibradas, lo que lo hace apto para integrarse en bucles de agentes (por ejemplo, agentes de interfaz gráfica) donde se necesita una señal de confianza explícita. La arquitectura subyacente es la del transformer de Qwen3.5-4B, con un total de 5.174.964.736 parámetros reales según los pesos en safetensors.

Según la model card, el modelo obtiene 54,89 en la parte pública de Decision Index 0.3 (37 benchmarks, 140.178 peticiones), quedando a 0,01 puntos del mejor modelo de menos de 8B parámetros de ese tablero. Está publicado con licencia Apache 2.0 y se sirve mediante la librería Flide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune completo de Qwen/Qwen3.5-4B) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria de servicio | flide |
| Tamano del repo | 10,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 5.170 millones de parámetros, sobre el que se realiza un ajuste fino completo. La innovación principal no está en la arquitectura del backbone, sino en la formulación de la tarea: el modelo recibe un "estado" (por ejemplo, la tarea y la pantalla actual), un conjunto de medios (imágenes o vídeo) y una batería de preguntas tipadas (tipo `noul` para probabilidad de sí/no, tipo `choice` para distribución sobre opciones, tipo `score` para nivel esperado), y produce todas las respuestas en un solo forward pass. Esto lo distingue de los enfoques autoregresivos que generarían cada respuesta secuencialmente.

El entrenamiento se realizó sobre unas 320.000 preguntas provenientes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de dataset públicos de decisión. La model card no detalla la composición exacta del dataset, el número de tokens vistos, ni si se aplicó RLHF o DPO; esa información figura como no disponible. El énfasis declarado en la calibración de probabilidades sugiere un objetivo de entrenamiento orientado a la estimación de confianza, aunque no se especifica la función de pérdida empleada.

## Capacidades

- Decisión multimodal: acepta capturas de pantalla, fotos, vídeo y texto plano como entrada.
- Emisión de probabilidades calibradas por opción en un único forward pass, sin generación autoregresiva de texto.
- Soporte de preguntas tipadas: sí/no (`noul`), elección entre opciones (`choice`) y puntuación de nivel (`score`).
- Comprensión de lenguaje: según la model card, obtiene la mejor puntuación de Language Understanding entre los cinco modelos comparados en Decision Index 0.3.
- Herramientas y automatización: mejor puntuación en el área Tools & Automation de ese mismo grupo de comparación.
- Orientación a agentes de interfaz gráfica (gui-agent): pensado para decidir la siguiente acción sobre una pantalla.
- Procesamiento de vídeo como entrada multimodal.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes de interfaz gráfica: el modelo recibe una captura de pantalla y la tarea en curso, y devuelve la probabilidad de cada acción posible (clic, escribir, desplazar, parar). Es adecuado porque la señal calibrada permite al orquestador fijar umbrales de confianza antes de ejecutar una acción irreversible.
- Verificación de finalización de tareas: mediante preguntas de tipo `noul` ("¿se ha pagado la factura?"), un pipeline de automatización puede comprobar de forma probabilística si un objetivo se ha cumplido antes de cerrar el flujo.
- Seguimiento de progreso en flujos multi-paso: con preguntas de tipo `score`, el modelo estima en qué nivel de avance se encuentra una tarea, útil para sistemas que necesitan decidir si reintentar, escalar a un humano o continuar.
- Automatización de pruebas de interfaz: dado un vídeo o secuencia de capturas de una aplicación, el modelo puede puntuar si cada paso se ha ejecutado correctamente, integrándose en pipelines de QA visual.
- Moderación y enrutado con umbral de confianza: al devolver probabilidades en lugar de texto, puede usarse como clasificador de decisiones en sistemas donde se requiere una medida explícita de certeza para derivar casos ambiguos a revisión.
- Análisis de vídeo para decisión: la entrada de vídeo permite evaluar estados dinámicos (por ejemplo, si una animación o un proceso ha terminado) y emitir una decisión cuantificada.
- Enrutado de acciones en asistentes sobre escritorio: combinado con un modelo de lenguaje generativo que redacta, OneJev1.5-4B puede actuar como componente de decisión que valida o descarta las propuestas del generador.

## Benchmarks y rendimiento

La model card proporciona resultados en la parte pública de Decision Index 0.3 (37 benchmarks, 140.178 peticiones), con la puntuación global y por áreas frente a los modelos de 3B a 6B con mayor puntuación del tablero (datos a 12 de octubre de 2026):

| Modelo | Puntuacion global |
|---|---|
| vLLM-SR d3-mini | 54,90 |
| OneJev1.5-4B | 54,89 |
| CoCo-Decision-4B | 51,93 |
| RSI-Jev v6.1 VL 4B | 50,98 |
| ezjev 4B s2 | 50,82 |

Según la model card, OneJev1.5-4B obtiene la mejor puntuación en Language Understanding y en Tools & Automation entre estos cinco modelos, y la segunda mejor en las otras tres áreas. No se detallan en el texto proporcionado los valores numéricos por área ni los resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, por lo que esos datos figuran como no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.174.964.736 parámetros y pesos en safetensors (repo de 10,4 GB), en precisión de 16 bits se requieren aproximadamente 10,4 GB solo para pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs con al menos 16-24 GB de VRAM en 16 bits; para GPUs de 8-12 GB sería necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Cabe en GPU de consumo: previsiblemente en modelos con 16 GB o más en 16 bits (por ejemplo, RTX 4080/4090 o superiores), aunque el autor no lo confirma.
- Opciones de despliegue: el autor documenta `flide serve --model OmniJev/OneJev1.5-4B`, que expone una API compatible con System One de TypeSafe más un campo `media`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (parte publica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-4B | 5.174.964.736 | no disponible | 54,89 | Apache 2.0 | Hugging Face |
| vLLM-SR d3-mini | no disponible | no disponible | 54,90 | no disponible | tablero Decision Index |
| CoCo-Decision-4B | ~4B | no disponible | 51,93 | no disponible | tablero Decision Index |
| RSI-Jev v6.1 VL 4B | ~4B | no disponible | 50,98 | no disponible | tablero Decision Index |
| ezjev 4B s2 | ~4B | no disponible | 50,82 | no disponible | tablero Decision Index |

Los cuatro modelos de comparación son, según la model card, los de mayor puntuación del tablero en el rango de 3B a 6B parámetros. No se dispone de datos de parámetros, contexto ni licencia para ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: solo responde a preguntas tipadas y devuelve probabilidades; no sirve para conversación abierta ni redacción.
- Riesgo de calibración imperfecta: aunque el modelo se presenta como calibrado, las probabilidades pueden desviarse en dominios alejados de los datos de entrenamiento (ejecuciones de agentes, vídeo e imágenes de decisión).
- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe fuera del inglés.
- Longitud de contexto: no disponible; no se especifica el límite de tokens de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-4B.
- Dependencia de la librería Flide: el despliegue documentado requiere `flide`, lo que limita la portabilidad a otros servidores de inferencia habituales.
- Madurez del ecosistema: 227 descargas y 1 like en el momento de la consulta; comunidad pequeña y poca validación externa independiente.
- En producción, las decisiones con probabilidad cercana al umbral deben derivarse a revisión humana o a un componente de respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-4B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia en GitHub: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
