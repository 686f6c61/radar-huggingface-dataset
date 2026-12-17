# Trecto/Qwen4-35B-A3B-Unbound-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-BCQ-M es una cuantización en formato BCQ-M (variante media del formato BCQ v3) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura del Qwen4-35B-A3B de Alibaba. Lo publica el usuario Trecto, que no modifica los pesos en sí sino el formato de almacenamiento: el trabajo de ajuste y atribución corresponde a nokeep labs, y el repositorio incluye su aviso `NOTICE`.

El modelo base es un transformer MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token (de ahí "35B-A3B"). Esta build BCQ-M ocupa 12,43 GiB de pesos residentes en GPU, con los expertos enrutados a 2,836 bits por peso (bpw), y está pensada para ejecutarse en la placa AMD BC-250 mediante el runtime PreonStar (`p36`), no en llama.cpp ni en vLLM. Es relevante porque demuestra que un MoE de 35B puede correr a ~100 tokens/s (hasta ~141 con MTP) en hardware de consumo modesto, manteniendo una fidelidad alta frente al profesor BF16 (KL 0,0419 en tokens de asistente).

La licencia declarada es Apache 2.0, con soporte multilingüe en ocho idiomas (inglés, chino, portugués, español, japonés, coreano, ruso y árabe) y una ventana de contexto de la que no se proporciona dato explícito en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con atención, GDN, hyper-connection y router en el trunk; MTP opcional) |
| Parametros totales | 20.480.458.752 (según metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | ~3B (denominación A3B; no se detalla cifra exacta) |
| Longitud de contexto | no disponible (los benchmarks usan 2K de contexto) |
| Tipos de cuantizacion | BCQ-M: expertos enrutados a 2,836 bpw (XCOAL + escalas u8 + super-escalas f16); trunk q8r/q6r; head con 72.700 filas calientes q8r + 175.620 filas frías nf4b; PLE en q4 o Q8_0 |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingüe) |
| Licencia | apache-2.0 (con términos de atribución de nokeep en `NOTICE`) |
| Formato de pesos | BCQ v3 (safetensors por capa + `ple_ngram.bin` / `.gguf` + `mtp.safetensors`); no es GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: cada token activa una fracción pequeña de los parámetros totales (unos 3B de 35B), lo que reduce el coste de cómputo por token. El trunk incluye capas de atención, GDN (gated delta network), hyper-connection y router, según la descripción de ficheros del repositorio. El modelo base original de Qwen incorpora una actualización de MTP (multi-token prediction) del 7 de diciembre de 2026, que Unbound v1.3 conserva sin cambios (los 31 tensores MTP son idénticos byte a byte), y que se incluye aquí como `mtp.safetensors` para decodificación especulativa.

Sobre entrenamiento no hay datos en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO en el fine-tune de Unbound. Lo que sí se documenta es el proceso de cuantización: la build BCQ-M destina hasta 12,43 GiB a los expertos enrutados con un esquema XCOAL de códigos, escalas de grupo u8 y super-escalas f16 por fila, y un `lm_head` "bucketed" con 72.700 filas calientes en q8r (seleccionadas para cubrir el 99,5 % de la masa de eval6 y el 99,5 % de una muestra de Wikipedia en 20 idiomas) y 175.620 filas frías en nf4b. La tabla PLE n-gram está en host mmap, en versión q4 (10,13 GiB) o Q8_0 (20,27 GiB).

## Capacidades

- Generación de texto en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar) con head multilingüe propio de Unbound.
- Razonamiento, matemáticas y código: los benchmarks eval6 cubren dominios de tools, agentic_code, math y chat.
- Soporte de tool calling y function calling: el dominio "tools" obtiene KL 0,0159 y top-1 97,49 % frente al profesor BF16.
- Agentes y razonamiento multi-paso: el dominio "agentic_code" obtiene KL 0,0347 y top-1 94,00 %.
- Decodificación especulativa mediante MTP opcional (`--mtp-draft 5 --mtp-margin 1.0`), que eleva el throughput de ~100 a ~141 tokens/s en BC-250.
- Modo sin censura ("uncensored"/"unbound"): sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU de consumo: el modelo mantiene KL 0,0347 en el dominio agentic_code y soporta tool calling, por lo que puede integrarse en flujos de edición de código y ejecución de herramientas sin depender de la nube.
- Atención al cliente multilingüe en entornos controlados: con soporte para ocho idiomas y un head multilingüe específico, puede gestionar conversaciones multi-turno en español, portugués, chino o árabe; requiere una capa de moderación propia por su carácter sin censura.
- Generación de documentación técnica y resúmenes: el dominio chat obtiene KL 0,0566 y top-1 92,13 %, suficiente para tareas de redacción y resumen con revisión humana.
- Evaluación de modelos y experimentación en investigación: al ser una cuantización de 2,836 bpw con métricas de fidelidad frente al profesor BF16 publicadas (KL 0,0419 global, top-1 94,41 %), sirve para estudiar el impacto de la cuantización en MoE.
- Despliegue en hardware de bajo coste (AMD BC-250): el formato BCQ está optimizado para esta placa con Vulkan y el runtime PreonStar, alcanzando ~100 tokens/s sin MTP y ~141 con MTP en contexto de 2K.
- Automatización de tareas matemáticas y razonamiento: el dominio math obtiene KL 0,0394 y top-1 96,19 %, adecuado para resolución de problemas con verificación posterior.
- Prototipado de agentes con herramientas: el dominio tools (KL 0,0159) indica que el modelo conserva bien el comportamiento de llamada a funciones tras la cuantización, útil para pipelines de agentes en local.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de asistente frente al profesor BF16 de Unbound v1.3 (evaluador torch `bcq_eval6.py`, sin cuantización de KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,427 | 1,433 | 0,0159 | 97,49 % | 99,98 % |
| agentic_code | 10.013 | 2,382 | 2,397 | 0,0347 | 94,00 % | 99,75 % |
| math | 14.916 | 1,803 | 1,792 | 0,0394 | 96,19 % | 99,91 % |
| chat | 17.080 | 3,157 | 3,177 | 0,0566 | 92,13 % | 99,87 % |
| Todos los tokens de asistente | 47.398 | 2,278 | 2,283 | 0,0419 | 94,41 % | 99,87 % |

Comparación con BCQ-S v3.0 del mismo modelo: KL global 0,0513 frente a 0,0419 en BCQ-M (mejora con IC 95 % emparejado [+0,0077, +0,0111]); top-1 93,87 % frente a 94,41 %; PPL de prosa 6,832 frente a 6,775 (BF16: 6,619). El chequeo GPTQ da 0,1167 KLD y 89,3 % top-1, peor que BCQ-M. Pass@1 en BC-250: 1,0 / 1,0 en 6 tareas de QA, 5 de código y 5 de herramientas, con 0 bucles. No medido en esta build: eval6 en el runtime `p36` (en el modelo base dio 0,0539 frente a 0,0531 en torch) ni el chequeo del head multilingüe.

Rendimiento en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0):

| Decodificación | Unbound BCQ-M (2 repeticiones) |
|---|---:|
| MTP desactivado | 99,2–100,4 t/s |
| MTP activado (`--mtp-draft 5 --mtp-margin 1.0`) | 139,9–141,2 t/s |

## Requisitos de hardware

- VRAM estimada: 12,43 GiB (13.351.920.920 bytes) de pesos residentes en GPU para los expertos enrutados y el trunk/head; la tabla PLE n-gram va en host mmap (10,13 GiB en q4 o 20,27 GiB en Q8_0).
- GPU objetivo: AMD BC-250 con Vulkan y el runtime PreonStar (`p36`), commit `4882b3d` o posterior (y `9c7d94e` o posterior para la tabla PLE Q8_0).
- GPU de consumo: el formato BCQ no es GGUF, por lo que no se ejecuta en llama.cpp, Ollama, vLLM ni TGI; no hay datos de compatibilidad con RTX 4090 u otras GPU consumer en la información disponible.
- Despliegue: exclusivamente PreonStar (`p36`), con opción de MTP para decodificación especulativa.
- Latencia y throughput: ~99,2–100,4 tokens/s sin MTP y ~139,9–141,2 tokens/s con MTP en BC-250 a 2K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-BCQ-M (este) | 35B totales / ~3B activos | no disponible | KL 0,0419, top-1 94,41 % (eval6); ~100–141 t/s en BC-250 | apache-2.0 | Hugging Face (BCQ, solo PreonStar) |
| Qwen4-35B-A3B-Unbound-BCQ (BCQ-S v3.0) | 35B / ~3B | no disponible | KL 0,0513, top-1 93,87 %; 11,80 GiB GPU | apache-2.0 | Hugging Face (BCQ) |
| Qwen4-35B-A3B-BCQ-M | 35B / ~3B | no disponible | misma receta BCQ-M sobre Qwen4 base | apache-2.0 | Hugging Face (BCQ) |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B / ~3B | no disponible | profesor de referencia (PPL 2,278 en eval6) | apache-2.0 | Hugging Face (safetensors BF16) |

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no añade capa de seguridad; no debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; las métricas disponibles miden fidelidad frente al profesor BF16, no corrección de las respuestas.
- Restricción de runtime: BCQ no es GGUF y solo funciona en PreonStar (`p36`); no es portable a llama.cpp, Ollama, vLLM o TGI.
- Longitud de contexto no documentada; los benchmarks se hicieron con 2K de contexto.
- El head multilingüe no se ha verificado en esta build (el chequeo multilingüe no se ejecutó).
- eval6 no se ha medido en el runtime `p36` para esta build (solo en torch).
- Atribución: el modelo base es de nokeep labs y sus términos de atribución (`NOTICE`) aplican a esta build.
- La build se mantiene en Unbound v1.3 y no en v1.4 para poder compararse con BCQ-S v3.0; puede quedar desactualizada respecto a revisiones posteriores del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Build BCQ-S del mismo modelo: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Build BCQ-M sobre Qwen4 base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Web de nokeep: https://nokeep.ai
