# pgarba/kraftwerk-re-oss-embed-0.6b-v1-gguf

## Resumen

Kraftwerk RE Model B es un encoder de funciones especializado en ingeniería inversa de binarios, publicado por el usuario pgarba como un fine-tuning LoRA del modelo Qwen/Qwen3-Embedding-0.6B. Su propósito es generar embeddings de funciones extraídas de código pseudo-C canónico para identificar funciones de código abierto dentro de binarios compilados, incluso cuando estos han sido compilados con distintos compiladores, niveles de optimización o versiones de librería, o cuando han sido "stripped" (sin símbolos). Se enmarca dentro del proyecto Kraftwerk, una herramienta de análisis de binarios que combina este encoder con un LLM de nomenclatura (Model A) y un índice SQLite local de firmas OSS.

El modelo se distribuye en formato GGUF (cuantización Q8_0) junto con un índice preconstruido `oss-index.db` de embeddings int8 de 1024 dimensiones. Está pensado para servirse localmente mediante `llama-server` con `--embedding --pooling last` y se integra en los flujos `oss_identify` y `cve_match` de kraftwerk-server. Su relevancia radica en que mejora sustancialmente la recuperación cross-compiler respecto al modelo base (Recall@1 de 33,8% a 58,4% en un conjunto held-out de librerías no vistas) con un modelo de tan solo ~596M parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base Qwen3-Embedding-0.6B) con fine-tuning LoRA (r=32, alpha=64) |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32768 tokens (configurado en el ejemplo de uso con `--ctx-size 32768`) |
| Tipos de cuantizacion | Q8_0 (GGUF); el índice adjunto usa embeddings int8 de 1024 dimensiones |
| Idiomas soportados | No disponible (el modelo opera sobre pseudo-C canónico, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kraftwerk-re-oss-embed-0.6b-v1-q8_0.gguf`, 610 MB) + `oss-index.db` (SQLite) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un encoder de la familia Qwen3 con pooling de última capa (`--pooling last`), y se adapta mediante LoRA con rango 32 y alpha 64 durante 1 epoch. El entrenamiento se realizó sobre 54.238 tripletes contrastivos agrupados por longitud ("length-bucketed"), construidos a partir de salida pseudo-C canónica generada por Kraftwerk para funciones compiladas con distintos compiladores y niveles de optimización, empleando hard negatives de la misma librería.

El objetivo del entrenamiento es que funciones semánticamente equivalentes (misma función fuente compilada de distintas formas) queden próximas en el espacio de embeddings, mientras que funciones distintas de la misma librería se separen. No se reporta información sobre RLHF/DPO ni sobre el número exacto de tokens de entrenamiento; la información disponible describe únicamente el régimen de fine-tuning contrastivo supervisado con tripletes.

## Capacidades

- Generación de embeddings de funciones a partir de pseudo-C canónico para tareas de recuperación y similitud.
- Identificación de funciones de código abierto en binarios compilados (cross-compiler y cross-optimization).
- "Library version spotting": detección de la versión de una librería OSS presente en un binario.
- Emparejamiento de CVEs en binarios stripped mediante resolución de candidatos sobre el índice OSS y verificación posterior con Z3 (según la model card, `lib/Service/CVE.cpp`).
- Recuperación sobre un índice local SQLite (`oss-index.db`) con embeddings int8 de 1024 dimensiones.
- Integración con `llama-server` en modo embedding (`--embedding --pooling last`) y exposición de un endpoint compatible con `/v1`.
- Soporte de contexto largo (hasta 32768 tokens según la configuración de ejemplo), útil para funciones o unidades de compilación extensas.
- No es un modelo generativo de texto ni un modelo conversacional; no se documentan capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- Identificación de funciones OSS en binarios propietarios: servir el modelo con `llama-server --embedding --pooling last` y consultar el endpoint `/v1` desde `kraftwerk-server --tool=oss_identify` para localizar funciones de librerías conocidas (por ejemplo, `cjson`, `libwebp`, `zlib`) dentro de un ejecutable sin símbolos.
- Detección de componentes y versiones para cumplimiento de licencias (SBOM): usar el índice multi-versión `oss-index.db` para asociar funciones recuperadas con versiones concretas de librerías y generar un inventario de componentes OSS presentes en el binario.
- Triaje de vulnerabilidades en binarios stripped: ejecutar `kraftwerk-server --tool=cve_match` con un identificador como `CVE-2023-4863` para recuperar funciones candidatas mediante embeddings y confirmar la coincidencia con la prueba Z3 incluida en el pipeline.
- Análisis forense de malware: comparar funciones de un binario sospechoso contra el índice OSS para separar código de terceros (librerías estándar, parsers, compresores) del código propio del atacante, reduciendo el volumen a revisar manualmente.
- Auditoría de cadena de suministro en firmware: indexar funciones extraídas de firmware y recuperar coincidencias contra librerías OSS conocidas para detectar versiones vulnerables embebidas por el fabricante.
- Investigación en similitud binaria: emplear los embeddings como representación de funciones para entrenar o evaluar clasificadores de similitud cross-compiler, agrupamiento de funciones o detección de reutilización de código.
- Enriquecimiento de pipelines de descompilación: alimentar herramientas de análisis con nombres probables de funciones recuperadas del índice OSS antes de pasar el binario al LLM de nomenclatura (Model A).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto held-out de librerías no vistas (`cjson`, `libwebp`, `zlib`; 1.329 funciones), comparando el modelo base zero-shot con el LoRA v1:

| Metrica | Qwen3-Embedding-0.6B zero-shot | Model B (LoRA v1) | Delta |
|---|---:|---:|---:|
| Recall@1 | 33,8% | 58,4% | +24,6 pts (1,73x) |
| Recall@5 | 53,0% | 78,2% | +25,2 pts |
| Recall@10 | 58,4% | 85,4% | +27,0 pts |
| MRR | 0,427 | 0,677 | +0,250 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 610 MB; con overhead de contexto (hasta 32768 tokens) y buffers de batch, se estima un consumo en torno a 1-2 GB de VRAM, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre; el ejemplo de la model card usa `-ngl 99` con backend Vulkan (`GGML_VK_VISIBLE_DEVICES`), por lo que funciona en GPUs consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin requisitos especiales.
- Cabe en GPU consumer: sí, con holgura; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: `llama-server` (llama.cpp) en modo embedding con `--embedding --pooling last`; el endpoint expuesto es compatible con `/v1`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput estimados: no disponibles. La configuración de ejemplo usa `--ctx-size 32768 --batch-size 16384 --ubatch-size 16384 --parallel 1`, lo que sugiere procesamiento de lotes grandes de funciones por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Recall@1 held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kraftwerk RE Model B (este) | ~0,6B | 32768 | 58,4% | Apache 2.0 | GGUF en HF + `oss-index.db` |
| Qwen3-Embedding-0.6B (base) | ~0,6B | 32768 | 33,8% (zero-shot) | Apache 2.0 | HF (safetensors, GGUF) |
| Kraftwerk RE Model A (Qwen3-8B) | ~8B | No disponible | No disponible (es LLM de nomenclatura, no encoder) | No disponible en la información | GGUF en HF (`pgarba/kraftwerk-re-qwen3-8b-v1-gguf`) |

No se dispone de datos de otros encoders de funciones binarias comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en pseudo-C canónico generado por Kraftwerk; su rendimiento fuera de ese formato de entrada no está documentado.
- Los benchmarks publicados cubren solo tres librerías held-out (`cjson`, `libwebp`, `zlib`) y 1.329 funciones; la generalización a otras librerías, arquitecturas o cadenas de compilación no está verificada.
- El modelo no es generativo: no produce texto, nombres ni explicaciones; para nomenclatura se requiere el Model A del mismo proyecto.
- La recuperación depende del índice `oss-index.db` adjunto; si la librería objetivo no está indexada, el modelo no podrá identificarla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto reciente sin validación externa conocida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez frente a ofuscación de binarios (por ejemplo, compiladores poco comunes, ofuscadores o binarios empaquetados).
- El uso de `--pooling last` es obligatorio para que los embeddings sean compatibles con el índice; usar otro pooling invalidaría las comparaciones.

## Enlaces

- Hugging Face: https://huggingface.co/pgarba/kraftwerk-re-oss-embed-0.6b-v1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo A (LLM de nomenclatura): https://huggingface.co/pgarba/kraftwerk-re-qwen3-8b-v1-gguf
- Repositorio de código y scripts de entrenamiento: https://github.com/pgarba/kraftwerk
