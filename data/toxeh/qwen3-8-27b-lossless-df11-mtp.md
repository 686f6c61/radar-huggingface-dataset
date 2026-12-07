# ToxeH/Qwen3.8-27B-Lossless-DF11-MTP

## Resumen

Qwen3.8-27B-Lossless-DF11-MTP es un paquete de inferencia derivado del modelo base Qwen/Qwen3.8-27B, publicado por el usuario ToxeH en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una repaquetización del modelo original con compresión sin perdida (bit-exact) orientada a ejecutar los pesos completos en equipos Apple Silicon con 16-18 GiB de memoria unificada, donde el FP16 original (53,792 GB de pesos de texto) no cabe.

El paquete incluye el cuerpo del decodificador, las proyecciones de atención y una cabeza de predicción multi-token (MTP) codificadas con el esquema DF11-LUT9-direct, que se descomprime directamente en la GPU Metal en un buffer reutilizable de 231,7 MB. Adicionalmente incorpora una cabeza de vocabulario con índice por filas (TD12-FP16) y una lista corta de un trit (shortlist_q2) que reduce el coste de evaluación del vocabulario completo.

La relevancia del paquete es doble: por un lado demuestra que es posible ejecutar un modelo de 27B con paridad de bits frente al FP16 en hardware de consumo Apple, y por otro introduce decodificación especulativa mediante la cabeza MTP, con una mejora declarada de 3,44x en velocidad de generación frente a la línea base FP16 en un Apple M3 Pro de 18 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones GatedDeltaNet (hibrida atención/SSM), derivada de Qwen3.8-27B; incluye cabeza MTP para decodificación especulativa |
| Parametros totales | no disponible (el modelo base se denomina 27B; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.8-27B no la detalla en la informacion proporcionada) |
| Tipos de cuantizacion | Compresion sin perdida DF11-LUT9-direct (10,985-11,045 bpw), cabeza TD12-FP16, shortlist de 1 trit (q2) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx), mas vision.et para el paquete multimodal completo |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: hereda la arquitectura y los pesos de Qwen/Qwen3.8-27B (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0). La arquitectura del base combina capas de atención con proyecciones GatedDeltaNet, un esquema hibrido entre atención y modelos de espacio de estados, segun se deduce de la nomenclatura de las 304 proyecciones de atención/GatedDeltaNet empaquetadas. El autor no documenta en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en la informacion disponible.

La innovacion tecnica del paquete es la codificacion DF11-LUT9-direct: las 192 matrices MLP (23,50 GB), las 304 proyecciones de atención/GatedDeltaNet (9,97 GB) y las 8 matrices MTP (586,3 MB) se almacenan con codificacion de exponente sin perdida y se descomprimen al vuelo en Metal en un slab compartido de 231,7 MB. El autor verifica 0 diferencias de bit en los 32.768 patrones BF16 (exp <= 127, incluido -0.0) y 0 diferencias en 73.728.000 elementos de estado oculto. La cabeza de vocabulario usa filas exactas TD12-FP16 (1,91 GB) con una shortlist de 1 trit (198,7 MB, 99,993% de recall) que selecciona los 256 candidatos principales. La cabeza MTP permite decodificacion especulativa con aceptacion declarada de 1,0 en las pruebas del autor.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts, en el pipeline text-generation.
- Razonamiento y respuesta multilingue en ingles, chino y ruso (idiomas declarados en la model card).
- Decodificacion especulativa mediante cabeza MTP, con modo de ejecucion `--mode mtp` y modo secuencial `--mode kv`.
- Ejecucion con KV/SSM incremental y cache limitada (opcion `--cache-limit-mb`).
- Soporte multimodal en el paquete completo mediante `vision.et` (38,565 GB), aunque no se detallan las capacidades de vision en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook con 18 GiB: el paquete permite ejecutar un modelo de 27B en memoria unificada de Apple Silicon con un pico declarado de 1,485 GB, algo imposible con los 53,792 GB de pesos FP16. Adecuado para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: con modos `mtp` y `kv`, se puede mantener una conversacion multi-turno con cache KV/SSM incremental y limite de cache configurable, util para demos y validacion de prompts.
- Evaluacion de tecnicas de compresion sin perdida: el paquete sirve como referencia reproducible para investigar codificacion DF11-LUT9, shortlists de vocabulario y paridad bit-exact frente a FP16.
- Investigacion en decodificacion especulativa: la cabeza MTP con aceptacion 1,0 y los scripts `generate.py` permiten medir velocidad de decodificacion y comparar con la linea base FP16 en el mismo hardware.
- Generacion de texto multilingue en ingles, chino y ruso: util para tareas de traduccion o redaccion en esos idiomas en entornos Apple Silicon sin conexion.
- Despliegue de bajo consumo en portatiles: con 0,916 GB de RSS maximo declarado, el paquete es apto para entornos con memoria muy limitada donde no cabe un runtime FP16 convencional.
- Audicion de fidelidad numerica: los scripts de auditoria incluidos (paridad de estados ocultos, auditoria KV incremental con 14.250 posiciones) permiten validar que una repaquetizacion no degrada la salida del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en Apple M3 Pro de 18 GiB, generacion de 16 tokens, `--cache-limit-mb 64 --threads 8`, NVMe:

| Metrica | fp16-kv-ssm (linea base FP16) | step4-df11-mtp (este repo) | Mejora |
|---|---:|---:|---:|
| Tiempo total medio (16 tokens) | 277,03 s (16 pasadas) | 80,62 s (9 pasadas, MTP accept=1.0) | 3,44x mas rapido (-70,90%) |
| Primer token / tokens posteriores | 19,03 s / 16,99 s | 9,05 s / 4,76 s | 3,57x mas rapido en decodificacion |
| Instrucciones de CPU | 1.140,85 B | 298,95 B | -73,80% |
| Pico de memoria / Max RSS | 1,804 GB / 1,658 GB | 1,485 GB / 0,916 GB | -319 MB / -742 MB |
| Paridad de estados ocultos sin KV (150 ventanas) | Referencia | 0 diferencias de bit (max_abs_diff = 0.0) | 100% lossless |
| Auditoria KV incremental (14.250 posiciones, bootstrap 200k) | F = 7.773 | S = 7.776 (upper95 = 0,0129% <= 0,016%) | Aprobada (-0,0386%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden fidelidad y velocidad de inferencia, no calidad de tarea.

## Requisitos de hardware

- Memoria: el paquete esta disenado para Apple Silicon con 16-18 GiB de memoria unificada; pico declarado de 1,485 GB y Max RSS de 0,916 GB en M3 Pro de 18 GiB.
- Almacenamiento: 38,6 GB para el paquete completo con `vision.et`; 37,710 GB para texto + MTP; 37,124 GB solo texto.
- GPU: Apple Silicon (arm64) con Metal; no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Macs con chip Apple Silicon y al menos 18 GiB de memoria unificada; no se indica compatibilidad con RTX 4090, A100 o H100.
- Software: macOS en Apple Silicon, Python 3.12+, `mlx >= 0.32`, `mlx-lm >= 0.32`, `numpy`, `tokenizers` y `zstd` (via Homebrew).
- Opciones de despliegue: scripts `generate.py` del propio repositorio con modos `mtp` y `kv`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80,62 s para 16 tokens con MTP en M3 Pro de 18 GiB (aproximadamente 5 tokens/s en ese hardware y configuracion); 277,03 s en la linea base FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Lossless-DF11-MTP (este) | 27B (nominal) | no disponible | apache-2.0 | Apple Silicon 18 GiB | Compresion sin perdida + MTP; 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | 27B (nominal) | no disponible | no disponible en la informacion | GPU convencional (53,792 GB FP16) | Referencia de fidelidad; no cabe en 18 GiB |
| Alternativas de mismo tamano en formato MLX | no disponible | no disponible | no disponible | Apple Silicon | No se dispone de datos de comparacion en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria en terminos de rendimiento de tarea; los unicos datos comparativos son los del propio autor frente a la linea base FP16 del mismo modelo.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: su calidad de tarea es la del Qwen3.8-27B base, y el autor no publica evaluaciones de calidad (MMLU, HumanEval, GSM8K) que lo respalden.
- La verificacion de perdida cero se limita a los elementos y patrones declarados (32.768 patrones BF16 y 73.728.000 elementos de estado oculto); no cubre todos los posibles caminos de inferencia.
- La auditoria KV incremental reporta S = 7.776 frente a F = 7.773, con una cota superior del 0,0129%; existe una discrepancia pequena pero no nula en el camino con KV/SSM.
- El paquete esta restringido a Apple Silicon con Metal y a la libreria MLX; no hay soporte documentado para CUDA, ROCm ni runtimes como vLLM o llama.cpp.
- Los idiomas declarados son solo en, zh y ru; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados por el autor; deben asumirse los del modelo base Qwen3.8-27B.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-06); no hay validacion independiente de las cifras declaradas.
- El rendimiento medido (aproximadamente 5 tokens/s en M3 Pro) es bajo para uso interactivo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ToxeH/Qwen3.8-27B-Lossless-DF11-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `qwen-ternary-lab` (mencionado en la model card, sin URL directa): no disponible
- Paper, blog o demo adicionales: no disponible
