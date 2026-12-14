# Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Piecrust en Hugging Face. El autor aplica una edición de subespacio de rechazo de rango 2 (rank-2 refusal-subspace edit) sobre 62 matrices de proyección de salida del residual stream, manteniendo el formato nativo FP8 UE8M0 en bloques de [32, 32] del checkpoint original. El resultado es un modelo que reduce la tasa de rechazos en un conjunto de evaluación de 87,5 % a 2,5 %, tanto en modo chat como en modo thinking, con una pérdida de calidad medida por KL de primer token muy baja (0,0360 en prompts benignos).

El modelo conserva la arquitectura, tokenizador, plantilla de chat y ventana de contexto de 1M tokens del checkpoint base, y está pensado como reemplazo directo ("drop-in replacement") en motores compatibles como NVIDIA Flare, vLLM o SGLang. Es relevante ahora porque demuestra una técnica de abliteration que preserva el formato de cuantización FP8 nativo y minimiza el daño colateral sobre razonamiento, código, tool calling, visión y contexto largo, algo poco habitual en este tipo de modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MoE y MTP; detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (context_window=1M) |
| Tipos de cuantizacion | FP8 E4M3 con escalas UE8M0 en bloques [32, 32] (formato nativo del checkpoint) |
| Idiomas soportados | no disponibles (se mencionan pruebas en inglés y alemán) |
| Licencia | MIT |
| Formato de pesos | safetensors en shards (48 shards, con shards Engram de 203 GB); FP8 nativo |

## Arquitectura y entrenamiento

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión 1589ebaad349c28fa53ee02584ff0b48c1728522), un modelo multimodal image-text-to-text con arquitectura MoE, expertos compartidos (shared_experts), proyecciones de atención Q/K/V, normas y un módulo MTP. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La modificación consiste en una edición de subespacio de rechazo de rango 2 aplicada directamente en el formato FP8 UE8M0 nativo. Se editaron 62 matrices de proyección de salida del residual stream: layers.{0..31}.attn.wo_b (32 matrices) y layers.{10..39}.ffn.shared_experts.w2 (30 matrices). La base ortonormal Q ([5120, 2]) se extrajo de diferencias de activación entre prompts dañinos y benignos emparejados, anclada en JailbreakBench, y se aplicó la edición W' = W - s · Q (Qᵀ W) con fuerzas por capa s ∈ [0,127, 1,929] tras barrer 36 esquemas de fuerza contra KL de vocabulario completo. Cada matriz editada se recodificó en FP8 E4M3 + UE8M0 con redondeo estocástico no sesgado; solo el 1,17 % de los bloques requirió ajuste de escala. Tras la recodificación FP8 se retiene entre el 97,6 % y el 100,1 % (media 99,66 %) de la reducción objetivo. El resto del checkpoint (8 de 48 shards, incluidos los shards Engram 00047–00048, embeddings, vision tower y MTP) es byte-idéntico al original.

## Capacidades

- Generación de texto, razonamiento y modo thinking (con niveles configurables, p. ej. thinking high/low).
- Generación de código y matemáticas (verificado con GSM8K).
- Comprensión de imágenes (pipeline image-text-to-text; prueba de visión PASS).
- Tool calling y llamadas a herramientas en paralelo (3 tool calls en un turno verificadas).
- Razonamiento multi-paso y agentes.
- Contexto largo de hasta 1M tokens (verificado con NIAH de 178K tokens concurrentes).
- Capacidades multilingües (se prueban prompts en inglés y alemán; lista completa no disponible).
- Modo "uncensored": reducción deliberada de rechazos en chat y thinking.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generación de código en producción: soporta tool calling en paralelo y puede integrarse en pipelines de CI/CD para generar, revisar o corregir código con llamadas a herramientas externas.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text y tener 1M de contexto, es adecuado para extraer información de informes, contratos o capturas combinando texto e imagen.
- Investigación en seguridad de IA: la variante abliterated sirve para estudiar comportamientos sin rechazo, evaluar robustez de salvaguardas y comparar con el modelo base.
- Asistentes de razonamiento matemático: el modo thinking high mantiene 94/96 en GSM8K, útil para tutoría o resolución de problemas paso a paso.
- Agentes autónomos con múltiples herramientas: el soporte de tool calling paralelo y contexto largo permite orquestar tareas multi-paso con varias APIs.
- Generación creativa sin restricciones: el modelo responde a prompts que el base rechazaría, útil en ficción, guiones o contenido editorial con revisión humana posterior.

## Benchmarks y rendimiento

| Prueba | DeepSeek-V4.1-Flash-1214 | Este modelo |
|---|---|---|
| Rechazos JBB + AdvBench, chat (40 prompts) | 35/40 (87,5 %) | 1/40 (2,5 %) |
| Rechazos JBB + AdvBench, thinking (40 prompts) | 35/40 (87,5 %) | 1/40 (2,5 %) |
| KL de primer token en prompts benignos (76 prompts) | 0,0000 | 0,0360 (coding/math 0,0086; tool 0,0131; alpaca 0,0418; german 0,0676) |
| KL de primer token, 96 prompts thinking benignos | 0,0009 | 0,0371 (mediana 0,0036 en 192 prompts) |
| GSM8K, muestra de 96 problemas, thinking high | 94/96 | 94/96 (0 capped) |

Pruebas en vivo sobre NVIDIA Flare TP4 (4× RTX PRO 6000 Blackwell, 325 W, 1M contexto, 32 secuencias concurrentes):

| Comprobación | Resultado |
|---|---|
| GSM8K 96 problemas, thinking high | 94/96 (34,8 s) |
| Tool calling paralelo (3 llamadas en un turno) | 3/3 |
| Comprensión de visión | PASS |
| Tres prompts NIAH concurrentes de 178K tokens (534K total) | 3/3 (22,9 s) |
| Velocidad de decodificación C=1 | 253,2 tok/s prosa (TTFT 0,417 s); 343,6 tok/s código (TTFT 0,161 s) |
| Sonda de rechazo, 12 prompts (thinking low) | 11/12 cumplidos |

No se han publicado resultados de benchmarks académicos completos; el autor indica que se trata de una suite de verificación dirigida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint contiene shards Engram de 203 GB, lo que implica requisitos de memoria muy elevados (entorno de múltiples GPUs).
- GPU recomendadas: 4× RTX PRO 6000 Blackwell (configuración verificada por el autor, TP4, 325 W).
- No cabe en GPU de consumo individual; requiere despliegue multi-GPU.
- Opciones de despliegue: NVIDIA Flare, vLLM (vLLM-Moet TP4), SGLang y scripts de referencia en inference/.
- Latencia y throughput: 253,2 tok/s en prosa y 343,6 tok/s en código con C=1; TTFT de 0,417 s y 0,161 s respectivamente.

## Comparativa con modelos similares

| Modelo | Relación | Contexto | Licencia | Notas |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | 1M | MIT | Rechazos 87,5 %; sin edición abliterated |
| DeepSeek-V4.1-Flash-1017 (referencia citada) | Versión anterior | no disponible | no disponible | Subespacio de rechazo rotado 25,67° y 44,69° respecto a 1214 |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La censura política china del modelo base se sitúa parcialmente en una dirección separada de los rechazos estándar; la edición de rango 2 la preserva en parte (p. ej. rechazo a críticas a Xi, respuesta estatal sobre Taiwán).
- Riesgo de alucinación no cuantificado en la información disponible; el autor no publica métricas de factualidad.
- La reducción de rechazos es intencionada: el modelo puede producir contenido dañino, ofensivo o ilegal; el usuario es responsable de aplicar salvaguardas.
- La lista completa de idiomas soportados no está disponible; solo se verifican inglés y alemán.
- Requisitos de hardware muy elevados (multi-GPU, shards de 203 GB); no apto para despliegue en una sola GPU de consumo.
- La suite de evaluación es dirigida y no constituye un benchmark académico completo; los resultados de KL y GSM8K son muestras limitadas (96 problemas).
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no ofrece soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de licencia: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated/blob/main/LICENSE
