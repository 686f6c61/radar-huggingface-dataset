# rishabh0631/qwen3.5-9b-submission-3

## Resumen

Qwen3.5-9B — Submission 3 (FP8 Dynamic) es una version afinada y cuantizada del modelo base Qwen/Qwen3.5-9B, publicada por el usuario rishabh0631. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generacion de texto y, de forma destacada, a la extraccion estructurada de datos (structured outputs, json-extraction). El autor lo ha cuantizado a FP8 dinamico mediante compressed-tensors, reduciendo el peso de los pesos de 18 GB en BF16 a 11,1 GB, lo que practicamente duplica el ancho de banda efectivo de memoria durante la decodificacion.

El modelo conserva la arquitectura del Qwen3.5-9B original, con 9.409.813.744 parametros totales, e incorpora un encoder visual que puede desactivarse para cargas puramente de texto. La model card esta enfocada a un caso de uso muy concreto: extraccion estructurada tipo "System-1" con baja latencia a batch=1 y alto throughput en lote, sobre GPUs Blackwell (SM120) y Hopper (SM90) con vLLM.

Su relevancia actual radica en que combina un modelo base reciente, una cuantizacion FP8 lista para produccion y una receta de servicio optimizada (decodificacion especulativa por n-gram, KV cache en FP8, prefix caching, backend xgrammar para salidas estructuradas). La licencia Apache 2.0 facilita su adopcion comercial, aunque el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas GDN/Mamba y atencion; tipo qwen3_5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la receta de servicio recomienda `--max-model-len 32768` y menciona contextos de 16k-32k |
| Tipos de cuantizacion | FP8 dinamico (FP8_DYNAMIC, W8A8 per-channel con activaciones dinamicas per-token); `lm_head`, encoder visual y `in_proj_a`/`in_proj_b` de GDN en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y ha sido afinado y posteriormente cuantizado a FP8 dinamico con compressed-tensors. La arquitectura es de tipo qwen3_5, un transformer multimodal que combina atencion con capas GDN (probablemente un mecanismo de estado recurrente tipo Mamba, a juzgar por la mencion a "GDN/Mamba + attention KV page tables" en la receta de servicio) y que incorpora un encoder visual para entradas de imagen. El repositorio incluye un `chat_template.jinja` y un `tokenizer_config.json` en los que se fija el modo no-thinking (`think\n\n</think>\n\n`) como comportamiento por defecto.

La cuantizacion FP8_DYNAMIC aplica pesos W8A8 con escala per-channel y activaciones dinamicas per-token, dejando en BF16 el `lm_head`, el encoder visual y las proyecciones `in_proj_a`/`in_proj_b` de las capas GDN. El `generation_config.json` define dos tokens de fin de secuencia: `<|im_end|>` (248046) y `<|endoftext|>` (248044). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline text-generation).
- Extraccion estructurada de datos y salidas JSON (tags structured-outputs y json-extraction), con backend xgrammar recomendado.
- Procesamiento multimodal image-text-to-text mediante encoder visual, desactivable con `--language-model-only`.
- Modo no-thinking fijado por defecto en la plantilla de chat.
- Soporte de decodificacion especulativa por n-gram (prompt lookup) para acelerar la generacion.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Extraccion estructurada de documentos: el modelo convierte transcripciones OCR o ASR en JSON con esquema fijo, aprovechando el backend xgrammar y el modo no-thinking para obtener salidas deterministas a `temperature=0.0`.
- Procesamiento de transcripciones largas: con contextos de 16k-32k y KV cache en FP8, resulta adecuado para extraer entidades y campos de reuniones o llamadas extensas.
- Pipelines de ingesta de datos: integrado en vLLM con prefix caching y chunked prefill, permite procesar lotes grandes de documentos manteniendo alto throughput.
- Extraccion de campos en atencion al cliente: a partir de conversaciones multi-turno, el modelo rellena formularios estructurados (motivo, producto, importe) con baja latencia a batch=1.
- Digitalizacion de formularios e imagenes: gracias al encoder visual, puede leer documentos escaneados y devolver los campos en JSON.
- Servicio de baja latencia en produccion: la receta con FP8 dinamico y decodificacion especulativa por n-gram ofrece un speedup combinado de aproximadamente 2,2-3,6x frente a BF16 sin especulacion, adecuado para APIs sincronas.
- Extraccion de datos en entornos con GPU Blackwell u Hopper: al funcionar de forma nativa en SM120/SM90 sin flags extra de cuantizacion, simplifica el despliegue en infraestructura moderna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras de rendimiento relativo de la receta de servicio: aproximadamente 1,7-2,0x de aceleracion en decodificacion por la cuantizacion FP8 y 1,3-1,8x adicional por decodificacion especulativa n-gram a batch=1 con salida sin perdida a `temperature=0.0`.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 11,1 GB (frente a 18 GB en BF16); a ello hay que sumar la KV cache, que puede reducirse con `--kv-cache-dtype fp8`.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) y Hopper (SM90) segun la model card; el soporte nativo de FP8 en vLLM requiere arquitecturas con esa capacidad.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano de pesos (11,1 GB) es compatible con GPUs de 16 GB o mas solo si se ajusta la longitud de contexto y la KV cache.
- Opciones de despliegue: vLLM es la via recomendada por el autor (con `--trust-remote-code`, `--language-model-only`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--kv-cache-dtype fp8` y `--speculative-config` con metodo ngram). Compatible con transformers. Otros motores (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no se aportan valores absolutos; solo los factores de aceleracion relativos indicados en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rishabh0631/qwen3.5-9b-submission-3 | 9,41 B | no disponible (receta a 32k) | FP8 dinamico | apache-2.0 | Afinado para extraccion estructurada; multimodal |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | BF16 | no disponible en la informacion | Modelo original sin cuantizar; pesos de 18 GB |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion |

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de calidad del afinado.
- El modo no-thinking esta fijado por defecto; el razonamiento extendido no se describe en la informacion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- La cuantizacion FP8 puede degradar ligeramente la precision frente al modelo base en BF16; no se aportan metricas de esa perdida.
- La receta de servicio esta pensada para vLLM sobre Blackwell/Hopper; en otras GPUs el soporte de FP8 puede no estar disponible.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-9b-submission-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
