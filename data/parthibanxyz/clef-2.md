# PARTHIBANXYZ/clef-2

## Resumen

Clef-2 es un modelo de decisión multimodal desarrollado por PARTHIBANXYZ (con referencias en la model card a Cloudflare y al proyecto SystemOne). A diferencia de un LLM generativo convencional, Clef-2 no produce texto libre: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, logits por cada opción permitida que se convierten en probabilidades mediante softmax por pregunta.

El modelo se construye sobre el backbone Qwen4-35B-A3B en BF16, incluyendo su codificador visual, y añade una cabeza denominada joint schema head que lee los estados ocultos finales del backbone y puntúa conjuntamente las opciones de todas las preguntas del esquema. Con 56.823.261.843 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 113,9 GB, está pensado para tareas de clasificación, enrutamiento y evaluación estructurada donde se requiere una salida tipada y probabilística en lugar de generación abierta.

Su relevancia actual radica en que propone una interfaz de decisión determinista y parseable (tipos `noul`, `choice` y `score`) con soporte multimodal y compatibilidad con la API Jev/SystemOne, lo que facilita integrar el modelo en pipelines de producción que necesitan probabilidades calibradas por opción sin postprocesado de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen4-35B-A3B (MoE multimodal con codificador visual) + joint schema head tipo transformer |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | No disponible (el backbone se denomina 35B-A3B, pero la card no detalla el reparto exacto) |
| Longitud de contexto | 16.384 tokens por defecto en `encode_record` (configurable con `max_length` y `max_state_tokens`) |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors`, `joint_head.safetensors`) |

## Arquitectura y entrenamiento

Clef-2 combina dos componentes: un backbone Qwen4-35B-A3B en BF16 que incluye codificador visual y procesador para imágenes y vídeo, y una joint schema head que es un transformer que lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas del esquema. La salida es un logit por opción permitida; aplicando softmax por pregunta se obtienen probabilidades. El modelo no genera texto libre ni requiere parseo de salida.

La card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí describe el formato de entrada: un campo `state` (cadena o JSON), listas opcionales `images` y `videos`, `media_kwargs` para el procesador Qwen4 y un mapa `questions` con preguntas de tipo `noul` (probabilidad de verdadero), `choice` (opciones con criterios) o `score` (lista ordenada de descripciones con nivel y leyenda). El código de codificación, batching y carga se distribuye en `joint_schema_model.py`, que también expone la función `systemone` para la API Jev/SystemOne. La card indica que el soporte para SGLang está "coming soon".

## Capacidades

- Decisión estructurada con salida tipada: preguntas `choice` (opción seleccionada, confianza y probabilidades por opción), `score` (puntuación esperada, confianza, leyenda y probabilidades por nivel) y `noul` (probabilidad de verdadero).
- Evaluación conjunta de múltiples preguntas en un único forward pass mediante la joint schema head.
- Entrada multimodal: texto, JSON, imágenes (PIL) y vídeo (arrays de frames), con posibilidad de mezclar registros solo-texto y visuales en el mismo batch.
- Procesamiento con el tokenizador nativo Qwen4 (`tiktoken.model`, `tokenization_qwen4.py`, `encoding_qwen4.py`) y el procesador Qwen4 para imágenes y vídeo.
- Interfaz Jev/SystemOne compatible con `POST /v1/systemone`, devolviendo `model`, `answers` por ID de pregunta y `usage`.
- No dispone de generación de texto libre, tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional; su función es la clasificación y puntuación probabilística.

## Casos de uso

- Enrutamiento de tickets de soporte: a partir del texto del mensaje se definen preguntas `choice` (departamento) y `score` (urgencia), y el modelo devuelve probabilidades por opción en un solo paso, lo que permite umbralizar y derivar automáticamente sin parseo de texto.
- Validación de facturas y recibos: combinando `state` en JSON con una imagen del documento, se formulan preguntas `noul` (por ejemplo, si el total es legible) y `choice` sobre el estado del pago, aprovechando el codificador visual del backbone.
- Clasificación de intenciones en atención al cliente: con preguntas `choice` sobre categorías predefinidas y `score` para prioridad, el modelo produce distribuciones de probabilidad utilizables directamente en un sistema de triaje.
- Selección de herramientas o APIs: el esquema `choice` permite puntuar un conjunto cerrado de herramientas o endpoints candidatos para un estado dado, integrándose en un router de agentes que consume las probabilidades en lugar de texto generado.
- Moderación y cumplimiento documental: preguntas `noul` sobre presencia de cláusulas o condiciones en contratos, con salida probabilística que facilita auditoría y trazabilidad.
- Enrutamiento de modelos (RouterBench): el modelo puede actuar como clasificador de calidad para decidir qué modelo o configuración usar ante una consulta, devolviendo una puntuación esperada por nivel.
- Evaluación de vídeo: con `videos` como arrays de frames y preguntas `noul` o `choice`, se pueden construir clasificadores de eventos o escenas sobre clips cortos acotados por `max_length`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark interno Decision Index (espacio público en Hugging Face). La card advierte que los resultados de replay no miden la calidad multimodal.

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99.4 | 98.5 | 98.1 | 97.6 |
| ToolRet (nDCG@10) | 65.3 | 69.1 | 72.9 | 69.3 |
| API-Bank (accuracy) | 94.9 | 91.9 | 89.2 | 87.8 |
| BANKING77 (macro-F1) | 96.0 | 94.1 | 92.4 | 92.1 |
| CLINC150+OOS (macro-F1) | 99.0 | 97.4 | 97.5 | 94.4 |
| RouterBench (selected quality) | 80.0 | 79.7 | 79.8 | 79.5 |
| Home appliance simulator (case exact accuracy) | 87.5 | 80.7 | 100.0 | 84.1 |
| SGD/SGD-X (macro-F1) | 44.7 | 43.8 | 73.4 | 73.0 |
| ContractNLI (macro-F1) | 84.5 | 81.4 | 86.2 | 84.7 |
| ANLI | No disponible (dato truncado en la información) | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en BF16 con 56.823.261.843 parámetros, lo que implica del orden de 110 GB solo en pesos; el repositorio ocupa 113,9 GB. La card no publica cifras de VRAM medidas ni cuantizaciones oficiales.
- GPU recomendadas: no disponible en la card; por el tamaño en BF16, el despliegue requiere GPUs de clase servidor (A100/H100 de 80 GB en configuraciones multi-GPU o con offloading). La función `load_release_model` admite `offload_ngram_to_cpu=True`, lo que sugiere que se espera offloading parcial a CPU.
- GPU de consumo: no disponible; el tamaño en BF16 no cabe en GPUs de consumo actuales sin cuantización, y la card no documenta cuantizaciones.
- Opciones de despliegue: `transformers` con el código personalizado `joint_schema_model.py` (`load_release_model`, `encode_record`, `collate_records`); la integración con SGLang figura como "coming soon"; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado (Decision Index) |
|---|---|---|---|---|---|
| Clef-2 | 56.823.261.843 (metadatos Hub) | 16.384 tokens por defecto | Apache-2.0 | Hugging Face, código custom | BFCL 99.4; API-Bank 94.9; BANKING77 96.0; CLINC150+OOS 99.0 |
| Clef | No disponible | No disponible | No disponible | Hugging Face (Cloudflare/clef) | BFCL 98.5; API-Bank 91.9; BANKING77 94.1; CLINC150+OOS 97.4 |
| Baseten Bison 1 | No disponible | No disponible | No disponible | No disponible | ToolRet 72.9; Home appliance simulator 100.0; SGD/SGD-X 73.4 |
| LiquidAI D1.3 Ultra | No disponible | No disponible | No disponible | No disponible | ToolRet 69.3; SGD/SGD-X 73.0; ContractNLI 84.7 |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada; la comparativa se limita a los resultados del Decision Index publicados en la card.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling en el sentido conversacional ni razonamiento multi-paso abierto. Cualquier tarea que requiera generación debe resolverse con otro modelo.
- La card advierte explícitamente que los resultados de replay del Decision Index no constituyen una medición de la calidad multimodal.
- El contexto de entrada está acotado por defecto a 16.384 tokens, configurable mediante `max_length` y `max_state_tokens`; estados o vídeos largos pueden truncarse.
- No se documentan idiomas soportados ni sesgos conocidos; la ausencia de esta información impide evaluar el comportamiento multilingüe y los posibles sesgos.
- La licencia Apache-2.0 permite uso comercial, pero el código de inferencia es personalizado (`joint_schema_model.py` con `custom-code`), por lo que conviene auditar la implementación antes de llevarla a producción.
- El soporte para SGLang está anunciado como "coming soon"; no hay despliegue estándar documentado con vLLM, llama.cpp, Ollama o TGI.
- El tamaño en BF16 (del orden de 110 GB en pesos) exige hardware de servidor y offloading, lo que condiciona la latencia y el coste de despliegue.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la fecha de creación indicada es 2026-12-19; la madurez y el soporte de la comunidad no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PARTHIBANXYZ/clef-2
- Clef (modelo predecesor): https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
