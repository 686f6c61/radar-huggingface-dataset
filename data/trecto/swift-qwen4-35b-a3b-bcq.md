# Trecto/Swift-Qwen4-35B-A3B-BCQ

## Resumen

Swift-Qwen4-35B-A3B-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de razonamiento eficiente de Qwen4-35B-A3B desarrollado por UkisAI. El modelo original es un transformer MoE (Mixture of Experts) de arquitectura híbrida con GatedDeltaNet, y esta versión BCQ solo cambia el formato de los pesos para hacerlo ejecutable en la GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada).

La relevancia de este paquete radica en que comprime un modelo MoE de 35B parámetros totales (20.480.458.752 parámetros en los pesos según metadatos del Hub) a 11,98 GiB de pesos residentes en GPU, con una tabla PLE n-gram de 10,13 GiB mapeada desde host en cuantización q4. El repositorio ocupa 46,6 GB e incluye cuantizaciones selectivas por tensor (q8r, q6r, nf4b, u8) y una cabeza de borrador MTP opcional de 259,7 MiB.

El modelo no es un GGUF estándar: requiere el runtime PreonStar (`p36`), commit `4882b3d` o superior (etiqueta `bcq-v3.0`). Su licencia es Apache 2.0 y soporta ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar) más etiqueta multilingual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GatedDeltaNet y hyper-connection trunk |
| Parámetros totales | 20.480.458.752 (según metadatos del Hub; el nombre indica 35B-A3B) |
| Parámetros activos | No disponible explícitamente (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | No disponible (benchmarks medidos a 2K de contexto) |
| Tipos de cuantización | BCQ v3.0: routed experts 2.670 bpw, trunk q8r/q6r, cabeza lm_head con filas calientes q8r y frías nf4b, escalas de grupo u8, super-escalas f16; tabla PLE n-gram q4 (opcional Q8_0) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ propietario (archivos safetensors por capa + `ple_ngram.bin` + `mtp.safetensors`); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina atención con proyecciones GatedDeltaNet y un trunk con hyper-connection. Swift, el fine-tune de UkisAI, modifica las capas de expertos enrutados, routers, expertos compartidos, atención, proyecciones GatedDeltaNet y la cabeza MTP, mientras mantiene idénticos `lm_head`, `embed_tokens` y las tablas PLE n-gram respecto al Qwen4-35B-A3B original. La tabla PLE n-gram tiene 160.003.584 filas por 128 columnas.

La cuantización BCQ v3.0 se calibró regenerando todas las referencias desde los propios pesos BF16 de Swift. Los shards 1-10 son idénticos byte a byte al modelo base; los shards 11-33 difieren. La cabeza lm_head usa 73.005 filas calientes en q8r (28.716 filas concentran el 99,5 % de la masa en eval6, más filas para cubrir el 99,5 % en un conjunto de calibración de Wikipedia en 20 idiomas) y el resto en nf4b. Incluye una cabeza MTP opcional para decodificación especulativa y una tabla PLE n-gram en host mmap (q4 por defecto, Q8_0 opcional).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (Swift emite menos tokens de razonamiento que el modelo base, según la tarjeta de UkisAI).
- Generación de código y tareas agénticas: los benchmarks eval6 incluyen dominios `agentic_code` y `tools`.
- Matemáticas: dominio `math` evaluado en eval6.
- Soporte multilingüe en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Soporte de tool calling y function calling (dominio `tools` evaluado).
- Capacidades de agente y razonamiento multi-paso (dominio `agentic_code`).
- Decodificación especulativa mediante cabeza MTP opcional (`--mtp-draft 5 --mtp-margin 1.0`).
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con soporte de tool calling y ocho idiomas, adecuado para despliegues multilingües en entornos con memoria unificada limitada.
- Generación de código en producción: el dominio `agentic_code` evaluado sugiere capacidad para tareas de programación agéntica; se integraría en pipelines que requieran function calling.
- Razonamiento matemático asistido: el dominio `math` con PPL BCQ de 1,803 frente a 1,819 en BF16 indica degradación mínima, apto para resolver problemas paso a paso.
- Despliegue en hardware AMD BC-250: el formato BCQ está diseñado específicamente para esta GPU (15,34 GiB de memoria unificada), permitiendo ejecutar un MoE de 35B en un único dispositivo de gama baja.
- Inferencia de baja latencia con MTP: la decodificación especulativa añade aproximadamente un 59 % sobre la decodificación plana (153-155 t/s frente a 97 t/s), útil en aplicaciones interactivas.
- Servicio multilingüe en edge: la tabla PLE n-gram en host mmap permite mantener el modelo en GPU con 11,98 GiB residentes, dejando margen para el contexto y el KV cache.
- Evaluación de cuantizaciones: el paquete sirve como referencia para comparar recetas BCQ frente a otras cuantizaciones (GSQ-RCO-GGUF, GPTQ) en modelos MoE.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor BF16 de Swift, top-4096, evaluador Torch `bcq_eval6.py` sin cuantización de KV en runtime, antes de agrupar la cabeza):

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,419 | 1,426 | 0,0274 | 97,11 % | 99,94 % |
| agentic_code | 10.013 | 2,340 | 2,341 | 0,0470 | 93,00 % | 99,71 % |
| math | 14.916 | 1,819 | 1,803 | 0,0562 | 95,22 % | 99,91 % |
| chat | 17.080 | 2,992 | 3,022 | 0,0747 | 90,20 % | 99,79 % |
| Todos los tokens de asistente | 47.398 | 2,232 | 2,234 | 0,0576 | 93,16 % | 99,83 % |

| Comparativa | KL todos-asistente | Top-1 |
|---|---:|---:|
| Swift BCQ | 0,0576 | 93,16 % |
| Qwen4-35B-A3B BCQ v2.0/v3.0 (misma receta, profesor propio) | 0,0671 | 92,79 % |

Verificación GPTQ: 0,1440 KLD y 87,4 % top-1 (base: 0,1525 y 87,6 %). La cabeza agrupada se verificó con KL de 0,0021 y acuerdo top-1 del 99,13 % en un conjunto de siete idiomas (pt 0,0015; es 0,0010; zh 0,0037; ja 0,0018; ru 0,0015; ar 0,0018; ko 0,0034). La tabla PLE Q8_0 frente a q4 midió KL de 0,0647 frente a 0,0655 (-0,0008, IC 95 % [+0,0000, +0,0017]).

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `de9ae39`, tres repeticiones intercaladas):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Swift BCQ |
|---|---:|---:|
| MTP off | 96,8-97,6 t/s | 97,1-97,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 163,3-164,0 t/s | 153,2-155,0 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) es el objetivo nativo del formato BCQ.
- VRAM de pesos en GPU: 11,98 GiB residentes (expertos enrutados 2.670 bpw, trunk 1,49 GiB, cabeza agrupada 0,48 GiB).
- Memoria host: 10,13 GiB para la tabla PLE n-gram q4 en mmap (20,27 GiB si se usa la variante Q8_0).
- Cabeza MTP opcional: 259,7 MiB.
- Disco: repositorio de 46,6 GB; +10 GiB adicionales si se añade la tabla Q8_0.
- Runtime: exclusivamente PreonStar (`p36`), commit `4882b3d` o superior (etiqueta `bcq-v3.0`); para Q8_0, commit `9c7d94e` o superior. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Throughput medido: 97,1-97,3 t/s sin MTP y 153,2-155,0 t/s con MTP en BC-250 a contexto 2K.
- No hay datos de despliegue en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato BCQ es específico de la arquitectura AMD BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-BCQ | 20.480.458.752 (metadatos) | No disponible | KL 0,0576, top-1 93,16 % (eval6); 97,1-97,3 t/s sin MTP en BC-250 | Apache 2.0 | Hugging Face, requiere PreonStar |
| Qwen4-35B-A3B-BCQ v3.0 | No disponible | No disponible | KL 0,0671, top-1 92,79 % (eval6); 96,8-97,6 t/s sin MTP en BC-250 | Apache 2.0 | Hugging Face, requiere PreonStar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | No disponible | Hugging Face (formato GGUF) |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | No disponible | No disponible | Profesor de referencia en eval6 (PPL 2,232 todos-asistente) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta de runtime: BCQ no es GGUF y solo funciona en PreonStar (`p36`); binarios anteriores rechazan la cabeza agrupada al cargar. No hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- Hardware restringido: el formato está optimizado para AMD BC-250; no se documenta funcionamiento en GPUs NVIDIA.
- La evaluación eval6 no se repitió en el runtime `p36` y la cabeza agrupada no se volvió a puntuar en eval6 (solo en el conjunto multilingüe de siete idiomas).
- La medición de velocidad se hizo a contexto 2K y 128 tokens; el rendimiento a contextos más largos no está documentado.
- El modelo base es un fine-tune de terceros (UkisAI) sobre Qwen4-35B-A3B; los sesgos y riesgos de alucinación heredan los del modelo original, no documentados en la información disponible.
- La longitud de contexto máxima no está especificada.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base ukisai/Swift-Qwen4-35B-A3B y de Qwen4-35B-A3B.
- La tabla PLE n-gram en q4 ocupa 10,13 GiB de host mmap; en entornos con poca RAM o page cache limitada puede degradar el rendimiento.
- El nombre del modelo indica 35B-A3B, pero los metadatos del Hub registran 20.480.458.752 parámetros en los pesos; la discrepancia no se explica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Swift-Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Paquete BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Tabla PLE Q8_0 de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
