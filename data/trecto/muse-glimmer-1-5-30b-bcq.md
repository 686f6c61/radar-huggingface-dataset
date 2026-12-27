# Trecto/Muse-Glimmer-1.5-30B-BCQ

## Resumen
Muse-Glimmer-1.5-30B-BCQ es una cuantizacion no oficial del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Trecto bajo licencia Apache 2.0. El objetivo del repositorio es ejecutar un modelo de 30.000 millones de parametros en una GPU consumer AMD BC-250 con 16 GB de memoria, mediante el formato propietario BCQ (compatible unicamente con el runtime PreonStar o p36).

El modelo conserva las 52 capas densas del base, cuantizadas a una media de 3,49 bits por peso, con un peso total en memoria de 11,07 GiB y un repositorio de 14,6 GB. Se distribuye unicamente como modelo de generacion de texto: el encoder de vision del modelo original no esta incluido.

Es relevante porque demuestra la viabilidad de habilitar modelos de 30B en hardware de gama media con cuantizacion agresiva y un runtime especifico, con datos de calidad (KL 0,0370 frente a BF16) y de velocidad (hasta 24,3 t/s de decodificacion) publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, segun los ficheros layer_00..51.safetensors) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Variable en el servidor (ejemplo documentado: 8192 tokens); soporta KV cache en disco y sliding-window KV cache |
| Tipos de cuantizacion | BCQ (formatos internos pv3, nf4b, q6r, q8r), con una media de 3,49 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (ademas de la usage policy del modelo base) |
| Formato de pesos | safetensors (manifest bcq.json + 52 ficheros de capa + head.safetensors + trunk.safetensors); no es GGUF |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion post-entrenamiento del modelo Muse-Glimmer-1.5-30B (meta-models). La arquitectura subyacente es un transformer denso de 30B con 52 capas y un `lm_head` de 201.728 filas (65.536 filas "hot" cuantizadas en q8r y 136.512 filas "cold" en nf4b) junto con `embed_tokens` almacenado en BF16 y leido desde disco.

Cada capa se cuantiza con una combinacion de esquemas propietarios BCQ (pv3, nf4b, q6r, q8r) que producen una media de 3,49 bits por peso y un total de 11,07 GiB en memoria. Se publican medidas de fidelidad frente al modelo BF16: divergencia KL de 0,0370 y acuerdo top-1 del 93,36 %. El autor no documenta el proceso de entrenamiento del modelo base ni datos de dataset o RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto en modo conversacional (pipeline_tag: text-generation).
- Modo de razonamiento (el servidor p36 documenta soporte de chat, reasoning y etiquetas think del modelo base).
- Llamada a herramientas en paralelo (parallel tool calls).
- Salidas con esquemas JSON estrictos (strict JSON schemas).
- Uso de KV cache en disco y sliding-window KV cache para contextos largos.
- Capacidades multilingues: no disponible.
- Vision: no incluida (el encoder de vision del base no forma parte del repositorio).

## Casos de uso
- Asistente conversacional local en una AMD BC-250: el modelo cabe en 11,07 GiB de pesos y puede servir chats multi-turno con mosqueo de 8.192 tokens en una unica GPU de 16 GB.
- Automatizacion de agentes con tool calling: el servidor p36 soporta llamadas a herramientas en paralelo, lo que permite integrar el modelo en pipelines de agentes con varios pasos.
- Generacion de respuestas con salida estructurada: con esquemas JSON estrictos puede emplearse para extraccion de datos, clasificacion o generacion de formularios en flujos automatizados.
- Razonamiento con modo think: adecuado para tareas que requieren cadenas de razonamiento, activables mediante la etiqueta think del modelo base.
- Procesado de documentos largos en local: con la KV cache en disco y el sliding-window KV cache puede atender contextos extensos sin agotar la memoria de la GPU.
- Inferencia de bajo coste en laboratorio o formacion: permite experimentar con un 30B en hardware no profesional, con una velocidad de decodificacion de hasta 24,3 t/s en el setup del autor.
- Despliegue en entornos sin GPUs NVIDIA: al ejecutarse con Vulkan sobre AMD BC-250 ofrece una alternativa fuera del ecosistema CUDA.

## Benchmarks y rendimiento
El autor no ha ejecutado ninguna suite de benchmarks sobre esta cuantizacion. La unica evaluacion de calidad publicada es frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Divergencia KL vs. BF16 | 0,0370 |
| Acuerdo top-1 vs. BF16 | 93,36 % |
| Diferencia maxima en los 16 mejores logits (BC-250) | 0,0071 |

Rendimiento en una AMD BC-250 con `p36-bench --vulkan` (64 tokens, mediana de 3 ejecuciones):

| Tokens de prompt | Prefill | Decode |
|---:|---:|---:|
| 512 | 206,9 t/s | 24,3 t/s |
| 2304 | 178,5 t/s | 22,0 t/s |
| 4096 | 160,6 t/s | 20,8 t/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Memoria: 11,07 GiB de pesos mas la KV cache; cabe en una GPU de 16 GB como la AMD BC-250.
- GPU objetivo documentada: AMD BC-250 (una unica tarjeta, ejecucion via Vulkan).
- Otras GPU: no disponible en la informacion proporcionada.
- Despliegue: unicamente PreonStar (p36) version v2026.12.27 o posterior. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque el formato BCQ no es GGUF.
- Latencia y throughput: 20,8-24,3 t/s de decodificacion y 160,6-206,9 t/s de prefill en BC-250 segun longitud de prompt.
- Almacenamiento: 14,6 GB de descarga del repositorio.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria (mismo tamano o misma tarea con cuantizacion para BC-250).

## Limitaciones y advertencias
- Es una conversion no oficial: no esta hecha ni respaldada por los autores del modelo base.
- Formato propietario BCQ: solo funciona con PreonStar (p36) v2026.12.27 o posterior; no es portable a runtimes habituales como llama.cpp, vLLM u Ollama.
- No incluye encoder de vision: cualquier tarea multimodal del modelo base no esta disponible.
- No se han ejecutado benchmarks de tarea sobre esta cuantizacion; solo hay metricas de fidelidad frente a BF16.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; al ser una cuantizacion agresiva (3,49 bits/peso), puede degradar la precision en tareas sensibles.
- Idiomas soportados no documentados.
- Licencia Apache 2.0, pero sujeta tambien a la usage policy del modelo base; conviene revisarla antes de uso comercial.
- La velocidad publicada se midio el dia anterior al lanzamiento y antes de una correccion del sliding-window KV cache, por lo que puede variar.

## Enlaces
- Hugging Face: https://huggingface.co/Trecto/Muse-Glimmer-1.5-30B-BCQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Usage policy del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
