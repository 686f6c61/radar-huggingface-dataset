# Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-1.3-BCQ-M es una cuantización en formato BCQ-M (formato nativo de pesos para GPU AMD BC-250, no GGUF) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura de Qwen4-35B-A3B. Lo publica el usuario Trecto y solo es ejecutable con el runtime PreonStar (p36), herramienta del mismo autor. El modelo mantiene la arquitectura MoE de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos, y añade capacidades de visión mediante un proyector multimodal opcional.

La relevancia de esta ficha radica en que demuestra una vía de despliegue de un MoE de 35B en una GPU de gama baja con 16 GB de memoria (AMD BC-250), con 12,43 GiB residentes y velocidades de decodificación de 99-141 tokens por segundo según se active la decodificación especulativa MTP. El modelo conserva el ajuste multilingüe de Unbound (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y la licencia Apache 2.0 del modelo base.

Es un caso atípico: no es un checkpoint estándar de Hugging Face, sino un paquete de pesos especializado con manifiesto propio, tabla PLE en memoria mapeada del host y cabecera de salida con filas calientes y frías. Su utilidad práctica queda limitada al ecosistema PreonStar y a hardware BC-250 o Vulkan compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GDN, hyper-connection, router y MTP (multi-token prediction); proyector de visión opcional |
| Parametros totales | 20.480.458.752 según metadatos del Hub (etiquetado como 35B-A3B en el nombre) |
| Parametros activos | 3.000 millones (según nomenclatura A3B; no confirmado en la información proporcionada) |
| Longitud de contexto | Hasta ~131K con Q4/Q4 (MTP off), ~160K con SealKV K4V2 y ~214K con K2V2 en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ-M nativo: q8r/q6r en trunk, expertos en códigos XCOAL con escalas u8 y super-escalas f16, cabecera con 72.700 filas calientes q8r y 175.620 frías nf4b; PLE en Q4 y Q8_0 |
| Idiomas soportados | Inglés, chino, portugués, español, japonés, coreano, ruso, árabe y multilingüe |
| Licencia | Apache 2.0 (con NOTICE de nokeep aplicable) |
| Formato de pesos | BCQ-M nativo (safetensors por capa, manifiesto bcq.json); no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con atención estándar combinada con GDN (gate delta network), hyper-connections y un router de expertos por capa. El paquete BCQ-M distribuye los expertos enrutados en 40 ficheros `experts/experts_00..39.safetensors`, con códigos XCOAL, escalas de grupo u8 y super-escalas de fila en f16. El trunk (`trunk.safetensors`) agrupa atención, GDN, hyper-connections y router en q8r/q6r; la cabecera (`head.safetensors`) usa un esquema bucketed con 72.700 filas calientes en q8r y 175.620 filas frías en nf4b, más `embed_tokens` en BF16. La tabla PLE (positional language embeddings) se mapea desde el host en `ple/ple_ngram.bin` (Q4) o `ple/ple_ngram_q8_0.gguf` (Q8_0, 20,27 GiB de mmap).

El fine-tune Unbound de nokeepai elimina las capas de seguridad del Qwen4 original y conserva los tensores MTP actualizados al 7 de diciembre de 2026, idénticos byte a byte a los de Qwen4-35B-A3B. La cuantización BCQ-M se evalúa contra el profesor BF16 de Unbound v1.3 con el evaluador `bcq_eval6.py`: perdida de perplejidad mínima (2,278 BF16 frente a 2,283 BCQ-M en todos los tokens del asistente) y KL de 0,0419, con top-1 del 94,41 % y top-5 del 99,87 %. El autor indica que la comprobación GPTQ comparable da un KLD de 0,1167 y top-1 del 89,3 %, y que la evaluación sobre el runtime `p36` no se ha medido en este build.

## Capacidades

- Generación de texto conversacional multilingüe (8 idiomas y tag multilingüe).
- Razonamiento matemático y generación de código, con evaluación en los dominios math, agentic_code y tools.
- Soporte de tool calling y function calling, con KL de 0,0159 en el dominio de herramientas.
- Uso en agentes y razonamiento multi-paso (dominio agentic_code con top-1 del 94 %).
- Capacidades de visión entrada imagen-texto mediante proyector mmproj Qwen4 opcional (q6r o q8r, safetensors BCQ o GGUF).
- Modo de decodificación especulativa con MTP (multi-token prediction) configurable con `--mtp-draft` y `--mtp-margin`.
- Modelo sin censura: sigue instrucciones que el Qwen4 stock rechaza, sin capa de seguridad adicional.

## Casos de uso

- Asistente local de código en una estación BC-250: el modelo ejecuta tool calling y generación de código en 12,43 GiB, encajando en mercados de segunda mano con GPU de 16 GB donde un MoE de 35B sería inviable.
- Atención al cliente multilingüe en un entorno cerrado: la ventana efectiva de 131K-214K tokens permite conversaciones con historial largo y base de conocimiento extensa, siempre que se añada una capa de moderación propia.
- Generación de imágenes descritas mediante el proyector de visión: tareas de subtitulado, extracción de información de capturas y análisis de documentos escaneados con el mmproj q6r (338 MiB).
- Investigación sobre cuantización de MoE: el formato BCQ-M y sus métricas eval6 permiten comparar estrategias de preservación de calidad en expertos enrutados.
- Evaluación de agentes multi-paso en local: el modelo mantiene 94 % de top-1 en agentic_code, adecuado para prototipar flujos de agentes antes de escalar a un servidor.
- Generación de documentación técnica y resúmenes de código en inglés, chino y español, aprovechando la cabecera multilingüe de Unbound.
- Experimentación con decodificación especulativa MTP: el modo MTP eleva la velocidad de 99 a 140 t/s, útil para pruebas de latencia en tiempo real.

## Benchmarks y rendimiento

Evaluación eval6 contra el profesor BF16 de Unbound v1.3 (top-4096, sin cuantización KV):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 | BCQ-S KL |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % | 0,0400 |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % | 0,0470 |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % | 0,0714 |
| Todos los tokens del asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % | 0,0513 |

Velocidad de decodificación en AMD BC-250 (2K de contexto, 128 tokens, PreonStar b329f43, PLE Q8_0, 2026-12-17):

| Modo | Velocidad |
|---|---:|
| MTP off | 99,2-100,4 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9-141,2 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM residente: 12,43 GiB con pesos BCQ-M y PLE Q4; el PLE Q8_0 añade 20,27 GiB de mmap en el host.
- GPU objetivo: AMD BC-250 (16 GB), con Vulkan. No se documenta soporte para A100, H100 ni RTX 4090, ya que el runtime PreonStar es específico para BC-250 y Vulkan.
- Contexto seguro en BC-250: ~131K con Q4/Q4 (MTP off), ~160K con SealKV K4V2 y ~214K con SealKV K2V2.
- Opciones de despliegue: exclusivamente el servidor `p36-server` de PreonStar (build mínimo `4882b3d` para head bucketed, `9c7d94e` para PLE Q8_0); no compatible con vLLM, llama.cpp ni Ollama por no ser GGUF.
- Visión: proyector mmproj Qwen4 en q6r (338 MiB, ~2x más rápido que el GGUF de 586 MiB) o q8r (444 MiB, 8 bits casi sin pérdida).
- Rendimiento estimado: 99-100 t/s en decodificación sin MTP; 140-141 t/s con MTP d5/m1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-1.3-BCQ-M (este) | 20,48B según Hub (35B-A3B nominal) | ~131K-214K en BC-250 | BCQ-M nativo / Apache 2.0 | KL 0,0419 en eval6; 99-141 t/s en BC-250 | Solo PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-M | Mismo backbone | No disponible | BCQ-M / Apache 2.0 | No disponible en la información | PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ-S v3.0 | Mismo backbone | No disponible | BCQ-S / Apache 2.0 | KL 0,0513 en eval6; 146,5-148,4 t/s con MTP en build anterior | PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B-A3B | No disponible | safetensors BF16 / Apache 2.0 | Perplejidad 2,278 en todos los tokens del asistente | Hugging Face |

## Limitaciones y advertencias

- El modelo no tiene capa de seguridad: sigue instrucciones dañinas que el Qwen4 stock rechaza. No debe exponerse directamente a usuarios finales sin moderación propia.
- Formato propietario BCQ-M: no funciona con vLLM, llama.cpp, Ollama ni TGI; requiere PreonStar (p36) de Trecto34.
- Hardware limitado a Vulkan; no hay cifras de rendimiento en GPUs NVIDIA ni en datacenter.
- El modelo está etiquetado como 35B-A3B, pero los metadatos del Hub reportan 20,48B parámetros totales: hay ambigüedad que conviene verificar antes de dimensionar despliegues.
- La comprobación multilingüe de la cabecera y la evaluación eval6 sobre el runtime p36 no se han medido en este build (el autor cita 0,0539 en p36 frente a 0,0531 en torch sobre el modelo base).
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; el único conjunto de métricas es eval6 interno.
- El repositorio ocupa 48,1 GB y hay que excluir `ple/*` o `vision/*` para reutilizar ficheros idénticos entre paquetes Qwen4 BCQ.
- La licencia Apache 2.0 del modelo base se acompaña del NOTICE de nokeep, cuyos términos de atribución aplican.
- Riesgo de alucinación no mitigado por RLHF adicional; conviene aplicar validación de salida en producción.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M)
- [Modelo base: nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Runtime PreonStar (Trecto34)](https://github.com/Trecto34/PreonStar)
- [Sitio de nokeep](https://nokeep.ai)
- [Paquete relacionado: Trecto/Qwen4-35B-A3B-BCQ-M](https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M)
