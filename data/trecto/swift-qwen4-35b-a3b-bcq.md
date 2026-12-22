# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantización en formato propietario BCQ v3.0 del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino del Qwen4-35B-A3B de arquitectura MoE. El paquete lo publica Trecto y está específicamente optimizado para ejecutarse en una GPU AMD BC-250 de 16 GB mediante el runtime PreonStar (p36). No es un GGUF estándar: solo funciona en ese runtime, lo que limita su portabilidad pero permite un consumo de VRAM de 11,98 GiB en residente.

El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token (MoE), y esta versión cuantizada ocupa 20.480.458.752 parámetros en pesos según los metadatos del Hub. La relevancia de esta ficha radica en que documenta un caso de cuantización extrema orientada a hardware de consumo con validación de calidad frente al profesor BF16, incluyendo evaluación por dominio (herramientas, código agéntico, matemáticas y chat) y comparación de velocidad de decodificación con y sin decodificación especulativa (MTP).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con GatedDeltaNet y atención; basada en Qwen4-35B-A3B |
| Parámetros totales | 35B en el modelo base; 20.480.458.752 en pesos del paquete cuantizado |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | ~128K seguros con Q8/Q4; ~180K seguros con Q4/Q4 (MTP desactivado) en BC-250 de 16 GB |
| Tipos de cuantización | BCQ v3.0 (formato nativo, no GGUF); codecs por tensor, escala de grupo 128, `expert_scales: "u8"`, cabeza con `head_bucket` (filas calientes q8r, frías nf4b) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ v3.0 nativo (safetensors por capa en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, tabla PLE en `ple/`); visión opcional en safetensors q6r/q8r |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos, perteneciente a la familia Qwen4. Incluye proyecciones GatedDeltaNet, expertos enrutados y compartidos, y una cabeza MTP (multi-token prediction) para decodificación especulativa. El ajuste fino Swift modifica las capas 11 a 33 (expertos enrutados, routers, expertos compartidos, atención, proyecciones GatedDeltaNet y cabeza MTP), mientras que `lm_head`, `embed_tokens` y las tablas PLE n-gram permanecen idénticas al modelo base.

La cuantización BCQ v3.0 aplica codecs por tensor con escala de grupo 128 y escalas de experto en u8. La cabeza de salida usa un esquema de bucket: 73.005 filas calientes permanecen en q8r (28.716 filas que concentran el 99,5 % de la masa de evaluación de Swift, más las necesarias para el 99,5 % en un conjunto de calibración Wikipedia de 20 idiomas) y el resto pasa a nf4b con error de fila fría de 0,093. La tabla PLE se ofrece opcionalmente en Q8_0 con mmap de host de 20,27 GiB. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset de ajuste fino.

## Capacidades

- Generación de texto y razonamiento en modo chat multi-turno.
- Capacidad de código y razonamiento agéntico (evaluado en el dominio `agentic_code`).
- Matemáticas (evaluado en el dominio `math`).
- Uso de herramientas y function calling (evaluado en el dominio `tools`).
- Capacidades multimodales opcionales mediante proyector de visión BCQ (q6r de 338 MiB o q8r de 444 MiB).
- Soporte multilingüe en al menos 8 idiomas declarados (en, zh, pt, es, ja, ko, ru, ar).
- Decodificación especulativa con cabeza MTP (`--mtp-draft 5 --mtp-margin 1.0`).
- Modo de razonamiento con emisión reducida de tokens de pensamiento respecto al modelo base (según la model card del autor del ajuste).

## Casos de uso

- Asistente de código en local sobre GPU AMD BC-250: el modelo cabe en 11,98 GiB de VRAM y alcanza 97-155 t/s de decodificación, lo que permite un flujo interactivo de edición y generación de código sin depender de la nube.
- Agente con tool calling en entornos de recursos limitados: el dominio `tools` mantiene KL de 0,0274 frente al profesor BF16 y top-1 del 97,11 %, adecuado para pipelines de llamadas a funciones con contexto de hasta 128K tokens.
- Procesamiento de documentos largos con contexto extendido: con configuración Q4/Q4 y MTP desactivado se alcanzan ~180K tokens seguros en 16 GB, útil para resumen y extracción sobre contratos o informes extensos.
- Atención al cliente multilingüe: soporte declarado de 8 idiomas con KL multilingüe entre 0,0010 y 0,0037 en el conjunto de calibración, adecuado para conversaciones multi-turno en español, portugués, chino, japonés, ruso, árabe y coreano.
- Análisis de imágenes en local: con el proyector de visión q6r (338 MiB) se puede añadir entrada visual a un asistente de escritorio o de inspección de documentos escaneados.
- Evaluación de cuantizaciones y reproducibilidad de investigación: el paquete incluye manifiesto `bcq.json`, evaluación eval6 y comparativas de velocidad, lo que lo convierte en referencia para estudiar el impacto de BCQ v3.0 frente a BF16.
- Despliegue de servidor HTTP local: `p36-server` expone la inferencia en `127.0.0.1:8080` con Vulkan, apto para integrar en herramientas internas sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Evaluación eval6 con evaluador Torch (`bcq_eval6.py`, sin cuantización de KV en runtime), tokens de turno de asistente, profesor BF16 de Swift, top-4096:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos los tokens de asistente | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

Comparativa de KL global:

| Modelo | KL todos-asistente | Top-1 |
|---|---:|---:|
| Swift BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Verificación GPTQ: 0,1440 KLD y 87,4 % top-1 (base: 0,1525 y 87,6 %). La cabeza con bucket mantiene KL de 0,0021 y acuerdo top-1 del 99,13 % frente al paquete con cabeza completa en un conjunto de 7 idiomas (pt 0,0015; es 0,0010; zh 0,0037; ja 0,0018; ru 0,0015; ar 0,0018; ko 0,0034).

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `de9ae39`, 2026-12-12, 3 repeticiones intercaladas):

| Decodificación | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP desactivado | 96,8–97,6 t/s | 97,1–97,3 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 163,3–164,0 t/s | 153,2–155,0 t/s |

MTP añade aproximadamente un 59 % sobre la decodificación simple en Swift, algo menos que en el paquete base porque el cuerpo ajustado selecciona los tokens de la cabeza borrador con menor frecuencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,98 GiB residentes en el formato BCQ v3.0; la tabla PLE Q8_0 opcional requiere 20,27 GiB de mmap en host.
- GPU objetivo: AMD BC-250 de 16 GB con backend Vulkan; no se documentan pruebas en otras GPU.
- No cabe en GPU de consumo NVIDIA estándar mediante este formato, ya que BCQ v3.0 solo se ejecuta en PreonStar (`p36`).
- Contexto: ~128K seguros con Q8/Q4 y ~180K con Q4/Q4 y MTP desactivado en la BC-250 de 16 GB.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con `--vulkan`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Versión mínima de PreonStar: commit `4882b3d` o superior para cabeza con bucket, y `9c7d94e` o superior para PLE Q8_0.
- Latencia y throughput: 97,1–97,3 t/s con MTP desactivado y 153,2–155,0 t/s con MTP activado en BC-250 con contexto 2K.
- Visión opcional: proyector q6r de 338 MiB (42 % menos que el GGUF de 586 MiB y ~2x más rápido en codificación de imagen) o q8r de 444 MiB casi sin pérdida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ | 35B totales / 3B activos | ~128K–180K seguros en 16 GB | KL 0,0576, top-1 93,16 % frente a profesor BF16; 97-155 t/s en BC-250 | apache-2.0 | Solo PreonStar (BCQ v3.0) |
| Qwen4-35B-A3B-BCQ v3.0 | 35B totales / 3B activos | ~128K–180K seguros en 16 GB | KL 0,0671, top-1 92,79 %; 96,8–164 t/s en BC-250 | apache-2.0 | Solo PreonStar (BCQ v3.0) |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Profesor de referencia | No disponible en la información | Hugging Face, pesos BF16 |

## Limitaciones y advertencias

- El formato BCQ v3.0 no es GGUF y solo funciona en PreonStar (`p36`); no hay portabilidad a llama.cpp, vLLM, Ollama ni TGI.
- Requiere una GPU AMD BC-250 de 16 GB con Vulkan; no se documenta funcionamiento en otras GPU.
- La evaluación eval6 no se repitió en el runtime `p36` y la cabeza con bucket no se volvió a puntuar en eval6, solo en el conjunto multilingüe de 7 idiomas y mediante filas calientes bit-idénticas.
- El modelo es un ajuste fino de terceros sobre Qwen4-35B-A3B; los datos de entrenamiento del ajuste y del modelo base no están disponibles en la información proporcionada.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la información disponible.
- La decodificación especulativa MTP rinde algo menos que en el paquete base (153-155 t/s frente a 163-164 t/s) porque el cuerpo ajustado selecciona con menor frecuencia los tokens del borrador.
- La tabla PLE Q8_0 opcional exige 20,27 GiB de mmap en host, lo que puede superar la RAM disponible en equipos modestos.
- La licencia apache-2.0 se declara en el paquete cuantizado; no se detallan restricciones adicionales del modelo base en la información disponible.
- La model card del autor del ajuste menciona una emisión reducida de tokens de pensamiento, pero el tiempo hasta la respuesta no se midió en esta evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base del ajuste: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen4-35B-A3B
