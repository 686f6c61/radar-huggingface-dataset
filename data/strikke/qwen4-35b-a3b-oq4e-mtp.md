# strikke/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion comunitaria en formato MLX del checkpoint oficial Qwen/Qwen4-35B-A3B, publicada por el usuario strikke mediante la herramienta oMLX. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen con 40 capas, 256 expertos enrutados de los que 8 estan activos, y 3 B de parametros activos en el decodificador. Esta version cuantizada ocupa 35,22 GB en disco (7 shards safetensors) con un promedio de 4,958 bits por peso sobre 56,82 B de parametros totales.

La particularidad del checkpoint es que preserva dos componentes poco habituales del modelo original: la cabeza MTP (multi-token prediction, profundidad 3) para decodificacion especulativa, y la tabla de embeddings PLE de n-gramas (20,48 B de parametros, 12,8 GB) en un fichero separado que puede mapearse desde SSD, reduciendo la huella residente a unos 21 GB. Ademas conserva la torre de vision en BF16 y un tokenizador compatible que no requiere trust_remote_code.

Es relevante para desarrolladores que trabajan en Apple Silicon y quieren ejecutar localmente un MoE multimodal de gran tamano con contexto de hasta 1.048.576 posiciones, sin depender de GPUs NVIDIA. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE + atencion lineal GDN/QSA, 40 capas, 256 expertos enrutados, 8 activos) |
| Parametros totales | 56,82 B (34,0 B decodificador MoE + 20,48 B tabla PLE + 0,86 B MTP + 0,45 B vision) |
| Parametros activos | 3 B (decodificador MoE) |
| Longitud de contexto | 1.048.576 posiciones (RoPE, mRoPE-interleaved); en la practica limitado por memoria y cache KV |
| Tipos de cuantizacion | MLX affine mixta: 4-bit grupo 32 (PLE), 4-bit grupo 64 (expertos y mayoria de atencion/GDN), 8-bit grupo 64 (embed_tokens, hyper-connections, shared_expert_gate, in_proj_z), 8-bit grupo 128 (shared expert MLP), 6-bit grupo 64 (lm_head), BF16 (torre de vision) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards; tokenizador en formato compat (tokenizer.json, vocab.json, merges.txt, chat_template.jinja) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados (8 activos por token), combinado con mecanismos de atencion lineal GDN/QSA y hyper-connections. Incluye una cabeza de prediccion multi-token (Lightning MTP, profundidad 3) que permite decodificacion especulativa, y una tabla de embeddings PLE de n-gramas de 10 M entradas por 2048 dimensiones situada en la capa 2. La torre de vision aporta capacidad image-text-to-text. El checkpoint original se distribuye bajo Apache-2.0 por Qwen.

Esta version concreta no reentrena el modelo: aplica cuantizacion mixta guiada por imatrix (esquema oQ4e de oMLX) sobre el checkpoint BF16, con asignacion de mayor precision a las capas mas sensibles (hyper-connections, in_proj_z de la atencion lineal, shared expert y lm_head). El tokenizador se sustituye por los ficheros oficiales de tokenizer-compat para evitar trust_remote_code. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento y respuesta a instrucciones (pipeline image-text-to-text).
- Capacidad multimodal: procesamiento de imagenes mediante torre de vision en BF16.
- Decodificacion especulativa mediante MTP con profundidad adaptativa (hasta 3), con 73,7 % de aceptacion de borradores reportada en M5 Pro.
- Soporte multilingue: ingles, chino y otros idiomas (categoria "multilingual").
- Contexto largo: hasta 1.048.576 posiciones teoricas.
- Compatibilidad con API OpenAI a traves del servidor oMLX (endpoint /v1/chat/completions).
- Offload de la tabla PLE a SSD mediante mmap, y cache KV paginada que puede residir tambien en SSD.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de agente multi-paso.

## Casos de uso

- Asistente local en Apple Silicon: el modelo se sirve con oMLX en un Mac con 64 GB o mas, ofreciendo conversacion multi-turno con API compatible OpenAI; el offload de PLE a SSD reduce la huella residente a ~21 GB, lo que lo hace viable en equipos de gama alta de escritorio.
- Analisis de documentos e imagenes: gracias a la torre de vision en BF16 y al contexto de 1 M posiciones, puede procesar capturas, diagramas o paginas escaneadas junto con texto largo en una sola peticion.
- Prototipado de pipelines multimodales: util para investigadores que necesitan validar flujos image-text-to-text en local antes de escalar a infraestructura con GPU, sin coste de API.
- Generacion de texto en chino e ingles: adecuado para aplicaciones bilingues o de traduccion asistida donde se requiera un modelo con cobertura de ambos idiomas.
- Servicio de inferencia en red local: el endpoint OpenAI-compatible de oMLX permite integrar el modelo en herramientas existentes (clientes tipo ChatGPT, frameworks de agentes) sin cambiar el codigo de integracion.
- Experimentacion con decodificacion especulativa: la MTP preservada permite medir el impacto de la profundidad adaptativa y la aceptacion de borradores en el throughput, util para estudiar tecnicas de aceleracion en MLX.
- Evaluacion comparativa de cuantizaciones: al mantener la estructura completa (vision, MTP, PLE separada), sirve como referencia para medir la perdida de calidad frente al BF16 en tareas de razonamiento y lenguas poco representadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona que se enviaron resultados de la suite de precision de oMLX al leaderboard omlx.ai, pero la tabla de resultados no esta incluida en el contenido proporcionado (aparece como marcador `<!-- BENCH_TABLE -->`).

Datos de rendimiento cualitativos reportados por el autor:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion | ~26 tok/s con MTP activado en Apple M5 Pro / 64 GB |
| Aceptacion de borradores MTP | 73,7 % a profundidad 3 |
| Prueba multimodal | Respuesta correcta sobre imagen solida roja con torre de vision |
| Round-trip de tokenizador | Coincide con la codificacion de referencia Qwen4 (`<|im_start|>` = 248045, `<|im_end|>` = 248046) |

## Requisitos de hardware

- VRAM/RAM unificada: ~35 GB en disco; ~34 GB residentes sin offload; ~21 GB residentes con `qwen4_ple_ssd_offload` activado (tabla PLE de 12,8 GB mapeada desde SSD).
- Plataforma: exclusivamente Apple Silicon con MLX >= 0.29; no es cargable por mlx-lm/mlx-vlm de upstream, requiere oMLX >= 0.8.4 (runtime `qwen4_exp`).
- GPU: no aplica a NVIDIA/AMD; el modelo esta disenado para memoria unificada de Apple (M-series). El autor valida en M5 Pro con 64 GB.
- Cabe en consumer: si, en equipos Apple con 32-64 GB de memoria unificada, dependiendo de la longitud de contexto y del uso de offload a SSD.
- Opciones de despliegue: servidor oMLX (`omlx serve --model-dir ...`), con API compatible OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~26 tok/s de decodificacion con MTP en M5 Pro / 64 GB; no se proporcionan datos de prefill ni de latencia por token.
- Cache KV: puede residir en SSD mediante `cache.ssd_cache_dir` para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,82 B totales, 3 B activos | 1.048.576 | Apache-2.0 | MLX safetensors, Apple Silicon | Cuantizacion comunitaria 4,96 bits/peso, MTP y vision preservadas |
| Qwen/Qwen4-35B-A3B (BF16) | 56,82 B totales, 3 B activos | 1.048.576 | Apache-2.0 | safetensors, GPU/CPU | Checkpoint oficial sin cuantizar; mayor huella de memoria |
| Otros builds oQ4e de Qwen4 | no disponible | no disponible | Apache-2.0 | MLX | No se dispone de datos de otras cuantizaciones comparables en la informacion |

No se dispone de informacion sobre modelos alternativos de la misma categoria (mismo tamano o misma tarea) en la documentacion proporcionada; los datos de rendimiento comparativo no estan publicados.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una release oficial de Qwen; el autor no garantiza paridad exacta con el BF16.
- La calidad puede diferir del checkpoint original, especialmente en razonamiento de cola larga y lenguas poco representadas.
- La torre de vision se mantiene en BF16 (0,9 GB) y no fue cuantizada; el resto de componentes si.
- El contexto maximo es de 1 M posiciones en teoria, pero en la practica esta limitado por memoria y por el tamano de la cache KV.
- Requiere oMLX >= 0.8.4 y MLX >= 0.29; no funciona con mlx-lm/mlx-vlm de upstream sin el runtime `qwen4_exp`.
- El `config.json` usa `model_type: qwen4_exp` en lugar de `qwen4_moe`; se incluye copia del original como `config.json.orig-qwen4_moe`.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero al ser una modificacion conviene conservar los avisos de licencia y atribucion del modelo base.
- El modelo esta pensado para Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- No se documenta soporte de tool calling ni de modos de agente; quien los necesite debe verificar el comportamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
- Leaderboard de benchmarks oMLX: https://omlx.ai/benchmarks
