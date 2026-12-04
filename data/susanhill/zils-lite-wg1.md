# SusanHill/zils-lite-wg1

## Resumen

zils-lite-wg1 es un ajuste fino mediante LoRA del modelo wenxingwang/lite-decision-v6, que a su vez es un fine-tune de Qwen/Qwen3.5-0.8B. Lo publica el usuario SusanHill bajo licencia Apache-2.0 y esta orientado a tareas de decisión: clasificación, razonamiento de opción múltiple, análisis de sentimiento y emoción, inferencia de lenguaje natural y enrutamiento de consultas.

El modelo cuenta con 852.985.920 parámetros (aproximadamente 0,85 mil millones) en formato safetensors, con un repositorio de 1,7 GB. Su propósito es actuar como un "cuerpo soup" ligero especializado en decisiones, es decir, un modelo pequeño que recibe una entrada y produce una salida categórica o una elección razonada, en lugar de generación abierta de texto largo.

Es relevante por su tamaño reducido, que permite desplegarlo en hardware de consumo, y por su especialización en tareas de clasificación y razonamiento acotado, lo que lo hace útil como componente de enrutamiento o filtrado dentro de pipelines más grandes. La información pública disponible es escasa: no se detallan idiomas soportados, benchmarks ni configuración de entrenamiento más allá de la lista de datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B; tag qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre wenxingwang/lite-decision-v6, que a su vez deriva de Qwen/Qwen3.5-0.8B. La arquitectura subyacente es un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. El repositorio incluye código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en la implementación del autor o revisar dicho código.

El entrenamiento se realizó sobre ítems de decisión del split de entrenamiento público, cubriendo cinco familias de tareas: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La innovación principal es la especialización mediante LoRA en un abanico amplio de tareas de decisión con un modelo base pequeño.

## Capacidades

- Clasificación y decisión sobre entradas de texto: selección entre opciones, etiquetado y enrutamiento.
- Razonamiento de opción múltiple en dominios como sentido común (SIQA, PIQA, CSQA) y matemáticas básicas (GSM8K).
- Tool calling y function calling, entrenado con datos de Glaive.
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Inferencia de lenguaje natural (MNLI, ANLI, RTE) y similitud semántica (STS-B).
- Clasificación de temas y de intenciones (20 Newsgroups, Banking77, CLINC, QNLI).
- Capacidades multilingües: no disponibles según la información pública.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica la intención del usuario (CLINC, Banking77) para derivar la conversación al agente o flujo adecuado, aprovechando su entrenamiento específico en clasificación de intenciones.
- Filtrado de sentimiento y emoción en redes sociales: permite etiquetar grandes volúmenes de texto con polaridad y emoción, útil para monitorización de marca, dado su tamaño reducido y bajo coste por inferencia.
- Detección de sarcasmo e ironía en moderación de comunidades: el modelo se entrenó con datos de artes (ironía, sarcasmo), por lo que puede integrarse en pipelines de moderación para priorizar revisiones humanas.
- Selección de herramientas en agentes: con soporte de tool calling (Glaive), puede decidir qué función invocar en un agente multi-herramienta antes de delegar en un modelo mayor.
- Clasificación temática de documentos: con datos de 20 Newsgroups y QNLI, sirve para etiquetar tickets, artículos o correos en categorías predefinidas dentro de un sistema de gestión documental.
- Razonamiento de opción múltiple en evaluación educativa: puede responder preguntas de sentido común y matemáticas básicas (GSM8K, PIQA), útil para generar respuestas candidatas o como componente de un sistema de tutoría.
- Inferencia de relación entre frases: con MNLI, ANLI, RTE y STS-B, puede emplearse para detectar duplicados, contradicciones o implicaciones en bases de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,7 GB en FP16 (tamaño del repositorio); en cuantización de 8 bits aproximadamente 0,9 GB y en 4 bits alrededor de 0,5 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al incluir custom_code, es necesario cargar con `trust_remote_code=True` en Transformers; vLLM, TGI o llama.cpp requerirían conversión y validación previa, no confirmadas.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-wg1 | 0,85 B | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Hugging Face |
| wenxingwang/lite-decision-v6 | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets públicos (Glaive, BIG-bench, MNLI, etc.) puede heredar sesgos de dichos corpus.
- Riesgo de alucinación: presente, especialmente si se usa para generación abierta en lugar de clasificación; su especialización es en decisiones acotadas.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (Qwen3.5-0.8B) y el intermedio (lite-decision-v6) deben verificarse para confirmar compatibilidad.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica revisar el código del repositorio antes de usarlo en producción.
- Madurez: 27 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni benchmarks publicados.
- Uso en producción: sin datos de evaluación, conviene tratarlo como componente experimental y validar con un conjunto propio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-wg1
- Modelo base intermedio: https://huggingface.co/wenxingwang/lite-decision-v6
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
