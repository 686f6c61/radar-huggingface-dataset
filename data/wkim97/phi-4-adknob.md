# wkim97/Phi-4-AdKnob

## Resumen

Phi-4-AdKnob es un adaptador LoRA sobre el modelo base microsoft/phi-4, desarrollado por wkim97 (Woo Jae Kim y colaboradores) en el contexto del trabajo "AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising", presentado en NeurIPS 2026. El modelo no es un LLM generalista, sino un checkpoint especializado que permite controlar la intensidad publicitaria en las respuestas generadas por un LLM y etiquetar qué fragmentos de una respuesta constituyen contenido publicitario.

El problema que resuelve es el de la publicidad nativa generada por modelos de lenguaje: integrar mensajes de marca dentro de respuestas conversacionales de forma controlada y medible. Para ello, el adaptador se entrena mediante DPO (Direct Preference Optimization) sobre el corpus MI-KnobSet, permitiendo condicionar la generación a un nivel de intensidad publicitaria (parámetro `level`) y, posteriormente, identificar las frases con carga publicitaria mediante una función de etiquetado (`label_response`).

El modelo hereda la arquitectura y el contexto de microsoft/phi-4 (transformer denso de 14.700 millones de parámetros y 16.384 tokens de contexto), pero su uso está ligado a la librería `adknob`, que proporciona utilidades de codificación de prompt, carga del modelo y etiquetado. Su relevancia es acotada: es una pieza de investigación para estudiar y auditar publicidad nativa en LLMs, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre microsoft/phi-4) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base phi-4 tiene 14.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base phi-4 soporta 16.384 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (librería PEFT) que se aplica sobre microsoft/phi-4, un transformer denso de 14.700 millones de parámetros. El adaptador se entrena con DPO (Direct Preference Optimization) sobre el dataset wkim97/MI-KnobSet, tal como indican las etiquetas del repositorio y la model card. El objetivo del entrenamiento es doble: por un lado, condicionar la generación de respuestas a un nivel de intensidad publicitaria (`level`) dado un nombre de marca y un texto publicitario; por otro, permitir el etiquetado posterior de las frases generadas que contienen carga publicitaria, mediante una función `label_response` que devuelve spans y puntuaciones comparadas con un umbral `TAU`.

La innovación principal no reside en la arquitectura del modelo, sino en el procedimiento de control y etiquetado de publicidad nativa descrito en el paper. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset MI-KnobSet ni detalles adicionales del pipeline de preferencias en la información proporcionada.

## Capacidades

- Generación de texto condicionada a un nivel de intensidad publicitaria configurable (`level`).
- Inserción controlada de contenido de marca (nombre de marca y copy publicitario) en respuestas a preguntas del usuario.
- Etiquetado de respuestas: identificación de spans (fragmentos) con carga publicitaria y puntuación asociada.
- Ajuste fino mediante LoRA sobre phi-4, por lo que hereda las capacidades generales de generación del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre publicidad nativa en LLMs: el modelo permite generar respuestas con distintos niveles de intensidad publicitaria y medir cómo varía la presencia de marca, lo que facilita estudios académicos sobre monetización de asistentes conversacionales.
- Auditoría y detección de publicidad encubierta: la función `label_response` permite etiquetar qué frases de una respuesta contienen carga publicitaria, útil para construir clasificadores o filtros de contenido patrocinado.
- Generación de datasets sintéticos de publicidad: se pueden producir pares (pregunta, respuesta con nivel de marca) para entrenar o evaluar otros modelos en la tarea de inserción controlada de anuncios.
- Evaluación de robustez de modelos base: comparar cómo phi-4 responde con y sin el adaptador ante las mismas preguntas permite analizar el efecto del ajuste DPO sobre el estilo y el contenido.
- Prototipado de asistentes con inserción de recomendaciones: en un entorno controlado, el modelo puede servir para experimentar con la inclusión de sugerencias de productos o servicios dentro de respuestas informativas.
- Estudio de alineación y sesgos comerciales: analizar cómo el nivel de intensidad publicitaria afecta a la veracidad y utilidad de las respuestas, un aspecto relevante para políticas de uso de LLM en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base phi-4 completo (14.700 millones de parámetros).
- VRAM estimada para el modelo base en precisión completa (bf16/fp16): en torno a 28-30 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización.
- Con cuantización de 8 bits: aproximadamente 15-16 GB de VRAM; con 4 bits: en torno a 8-9 GB, lo que permitiría su uso en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- GPUs recomendadas para inferencia sin cuantizar: A100 (40/80 GB), H100 (80 GB), o varias RTX 4090 en paralelo.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería `adknob` (funciones `load_model`, `encode_prompt`, `label_response`), que a su vez emplea PyTorch y PEFT. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-AdKnob | Adaptador LoRA sobre phi-4 (14.700 M base) | No disponible (16.384 en phi-4) | Adaptador DPO para publicidad nativa | MIT | Hugging Face (21 descargas) |
| microsoft/phi-4 | 14.700 M | 16.384 | LLM generalista | MIT | Hugging Face |
| Phi-4-mini | No disponible | No disponible | LLM generalista | MIT | Hugging Face |

No se conocen en la información proporcionada otros adaptadores o modelos especializados en control de intensidad publicitaria para LLM, por lo que la comparativa con alternativas de la misma tarea no está disponible.

## Limitaciones y advertencias

- Modelo de investigación: está diseñado para estudiar publicidad nativa, no para uso comercial directo como asistente conversacional.
- Riesgo de alucinación: al estar basado en phi-4 y ajustado con DPO para insertar contenido de marca, puede generar afirmaciones sobre productos o servicios que no sean veraces.
- Sesgos comerciales: el adaptador está entrenado para favorecer la inclusión de contenido publicitario, lo que puede sesgar las respuestas hacia las marcas y copys proporcionados.
- Idiomas soportados no documentados: se desconoce si el ajuste conserva el multilingüismo del modelo base.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base phi-4 tiene su propia licencia MIT; conviene revisar ambas.
- Dependencia de la librería `adknob`: el uso correcto requiere las funciones de codificación y etiquetado del repositorio, no disponible como pipeline estándar en Hugging Face.
- Contexto y cuantización no documentados: no se especifica el comportamiento del adaptador bajo cuantización ni su ventana efectiva.
- Popularidad muy baja (21 descargas, 0 likes): no hay evidencia comunitaria de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wkim97/Phi-4-AdKnob
- Modelo base: https://huggingface.co/microsoft/phi-4
- Paper (arXiv): https://arxiv.org/abs/2611.00822
- Código: https://github.com/wkim97/AdKnob
- Dataset: https://huggingface.co/datasets/wkim97/MI-KnobSet
