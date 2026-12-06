# Vishva007/clef-W4A16-AutoRound-GPTQ

## Resumen

Clef-W4A16-AutoRound-GPTQ es una cuantización de 4 bits del modelo Cloudflare/clef, un modelo multimodal de decisión de aproximadamente 9B parámetros (3.030 millones según los pesos safetensors publicados) post-entrenado a partir de Qwen3.5. A diferencia de un LLM generativo convencional, Clef evalúa esquemas estructurados (texto, JSON, imagen o vídeo) y devuelve distribuciones de probabilidad calibradas sobre preguntas tipadas en un único paso forward, sin generación autorregresiva de tokens. La versión que nos ocupa aplica Intel AutoRound en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con group_size=64 y simetría, preservando en BF16 la torre de visión, la cabeza de esquema conjunta y las convoluciones lineales de las capas de atención lineal de Qwen3.5.

El interés de esta ficha radica en que reduce el peso del checkpoint a aproximadamente 19,5 GB en el repositorio, manteniendo según el autor cero pérdida de precisión frente al checkpoint base en pruebas de texto, estado JSON y multimodal. Está pensada para despliegues en producción donde se necesita clasificación y enrutamiento tipado con confianza calibrada, no generación libre de texto. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

Es relevante ahora porque propone un patrón distinto al de los LLM de chat: salida estructurada y tipada en un solo forward, con confidencias explícitas, lo que encaja con sistemas de decisión (triage de incidentes, verificación documental, enrutamiento) donde la latencia y la calibración importan más que la fluidez del texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 con atención lineal, torre de visión y cabeza de esquema conjunta (joint schema head); salida tipada sin generación autorregresiva |
| Parametros totales | 3.029.765.360 (según safetensors); la model card describe el modelo base como de 9B |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 32k tokens (configuración de servicio recomendada con --max-model-len 32k) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), Intel AutoRound, sym=True, group_size=64; vision tower, joint head y convoluciones lineales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors, GPTQ/AutoRound; requiere custom code (joint_schema_model) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef se presenta como un modelo multimodal de decisión post-entrenado desde Qwen3.5. La arquitectura combina una torre de visión (mantenida en BF16 en esta cuantización para evitar degradación OCR), capas de atención lineal propias de Qwen3.5 (cuyas convoluciones lineales también se preservan en BF16 para evitar deriva numérica) y una cabeza de esquema conjunta (joint_head.safetensors) que produce distribuciones de probabilidad sobre preguntas tipadas. La inferencia no es autorregresiva: el modelo evalúa el estado y las preguntas en un único paso forward y devuelve elecciones, puntuaciones y respuestas booleanas con confianza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La cuantización se realizó con Intel AutoRound en modo W4A16 simétrico con group_size=64, y el autor declara cero pérdida de precisión frente al checkpoint base en las suites de texto, JSON y multimodal evaluadas.

## Capacidades

- Evaluación de esquemas estructurados: recibe un estado (texto o JSON) y un conjunto de preguntas tipadas (choice, score, noul/booleana) y devuelve respuestas con confianza calibrada.
- Salida tipada en un solo paso forward, sin generación autorregresiva de tokens.
- Procesamiento multimodal de imagen: evaluación de documentos, recibos y capturas con preguntas booleanas o de elección.
- Procesamiento de vídeo según la descripción del modelo base (texto, JSON, imagen y vídeo).
- Clasificación y enrutamiento: asignación a categorías definidas por criterios con distribución de probabilidad.
- Soporte de preguntas de puntuación (score) sobre escalas definidas por el usuario.
- Integración con vLLM mediante endpoint compatible con OpenAI en /v1/systemone y con el SDK typesafe_sdk.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y razonamiento multi-paso: no disponibles como capacidades declaradas; el paradigma es de decisión en un solo paso.

## Casos de uso

- Triage de incidentes en producción: el modelo recibe el estado del incidente (latencia, errores 504) y devuelve severidad, equipo responsable y decisión de rollback con confianza, tal como muestra el ejemplo de la model card; encaja por su salida tipada y calibrada en un solo forward.
- Enrutamiento de tickets de soporte: clasificación de cada ticket en categorías predefinidas (SRE, facturación, pagos) con puntuación de confianza para priorizar la revisión humana cuando la confianza sea baja.
- Verificación documental con imagen: evaluación de recibos o facturas con preguntas booleanas (legibilidad, importe superior a un umbral) usando la torre de visión preservada en BF16.
- Moderación y cumplimiento: preguntas booleanas y de elección sobre contenido para decidir si requiere revisión, con distribución de probabilidad en lugar de texto libre.
- Automatización de aprobaciones: evaluación de solicitudes estructuradas en JSON contra criterios definidos, devolviendo decisión y confianza para integrarse en flujos de aprobación.
- Enrutamiento de agentes: selección de la siguiente acción o herramienta entre un conjunto de opciones tipadas, usando la confianza para escalar a un humano o a un modelo generativo cuando sea ambigua.
- Extracción de señales en pipelines de datos: clasificación por lotes de estados JSON con preguntas tipadas, aprovechando el modo de servicio con prefix caching y chunked prefill de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara cero pérdida de precisión frente al checkpoint base en las suites de texto, JSON y multimodal, pero no se aportan cifras concretas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,5 GB; con pesos W4A16 y vision tower, joint head y convoluciones lineales en BF16, se recomienda al menos 24 GB de VRAM para el checkpoint y la caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) es el mínimo razonable para el checkpoint completo con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 y GPUs con 24 GB o más, con contexto reducido; para 32k de contexto conviene una GPU profesional.
- Opciones de despliegue: vLLM (versión > 0.31.0 o imagen nightly vllm/vllm-openai:nightly) con --trust-remote-code, --kv-cache-dtype fp8, --enable-prefix-caching y --enable-chunked-prefill; también carga directa con transformers y el módulo joint_schema_model. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la arquitectura de un solo forward sugiere menor latencia que la generación autorregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-W4A16-AutoRound-GPTQ (este) | 3.030 M según safetensors; base descrito como 9B | 32k | Decisión multimodal tipada en un forward | Apache 2.0 | Hugging Face, vLLM |
| Cloudflare/clef (base) | Descrito como 9B | no disponible | Decisión multimodal tipada en un forward | Apache 2.0 | Hugging Face |
| LLM generativos multimodales de ~7-9B (p. ej. Qwen2.5-VL, Llama 3.2 Vision) | ~7-11B | 32k-128k | Generación autorregresiva y chat | Licencias variables | Hugging Face, vLLM, Ollama |

La comparación directa con alternativas de la misma categoría (modelos de decisión tipada) no está disponible en la información proporcionada. Frente a LLM generativos del mismo rango, la diferencia clave es la salida tipada con confianza calibrada y la ausencia de generación autorregresiva.

## Limitaciones y advertencias

- El modelo no es un LLM de chat: no genera texto libre ni mantiene conversaciones multi-turno; su uso previsto es la evaluación de esquemas tipados.
- Requiere código personalizado (joint_schema_model) y --trust-remote-code en vLLM; no es un checkpoint estándar de transformers.
- La cuantización W4A16 puede introducir deriva en capas no preservadas; el autor solo declara cero pérdida en las suites evaluadas, sin cifras públicas.
- Idiomas soportados no declarados; el rendimiento multilingüe es incierto.
- Riesgo de alucinación en las confidencias: no se documenta calibración fuera de los conjuntos de prueba del autor.
- La discrepancia entre los 3.030 M de safetensors y los 9B descritos en la model card debe verificarse antes de dimensionar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Cloudflare/clef y de Qwen3.5.
- El repositorio tiene 97 descargas y 2 likes, con poca validación comunitaria; no se han publicado benchmarks independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Vishva007/clef-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio alternativo citado en la model card: https://huggingface.co/OpenTensorLab/clef-W4A16-AutoRound
- SDK de cliente: https://pypi.org/project/typesafe_sdk/
- vLLM: https://github.com/vllm-project/vllm
- Intel AutoRound: https://github.com/intel/auto-round
