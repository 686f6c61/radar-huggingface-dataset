# smolnikov/Ameli-Qwen4-35B-A3B-GGUF

## Resumen

Ameli-Qwen4-35B-A3B v1.0 es un fine-tune multimodal y orientado a agentes, en ruso e ingles, del modelo base Qwen/Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, con 256 expertos enrutados y un codificador de vision nativo). Lo publica el usuario smolnikov en formato GGUF y bajo licencia Apache-2.0, con una tabla de embeddings por capa (PLE) de 20B parametros en modalidad n-gram.

El modelo se ha entrenado con LoRA 3D fusionado sobre MoE (Unsloth) y exportado con Betelgeuse v0.10.0. Su propuesta diferencial es un perfil agentico muy afinado (tool calling, recuperacion de errores, ejecucion en sandbox, seguridad HITL) con huella compacta: 31,19 GB en total entre el tronco IQ4_XS y la tabla PLE en Q4_0, lo que permite ejecutarlo en GPUs de 12 GB de VRAM con 32 GB de RAM del sistema mediante cacheo de expertos y decodificacion especulativa DFlash2.

Es relevante ahora porque demuestra que un MoE de 35B puede cuantizarse a un tamano manejable en hardware de consumo manteniendo capacidades de agente y vision, aunque su despliegue depende de un runtime especifico (Betelgeuse) que todavia no esta integrado en llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, PLE (Per-Layer Embedding, tabla n-gram de 20B) y codificador de vision nativo |
| Parametros totales | 35B (20.480.458.752 parametros en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 16.384 tokens en las evaluaciones publicadas (contexto maximo del modelo base: no disponible) |
| Tipos de cuantizacion | IQ4_XS (tronco), Q4_0 (tabla PLE), Q8_0 y BF16 (proyector de vision), Q4_K_M (builds previos) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tronco, PLE, mmproj de vision y drafter DFlash2 MXFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos por token, 256 expertos enrutados y un codificador de vision nativo. Sobre esa base se anade una tabla PLE (per_layer_token_embd) de 20B parametros en formato n-gram, congelada y cuantizada a Q4_0, que se carga como archivo GGUF independiente mediante el flag `--ple`.

El ajuste se realizo con LoRA 3D fusionado sobre MoE (Unsloth) y exportacion con Betelgeuse v0.10.0. El conjunto de datos de SFT consta de 3.461 filas curadas, con r=16, alpha=16, lr=6e-5, 73 pasos, empaquetado BFD y optimizador adamw_8bit, con eval_loss=0.5633. Los datos proceden exclusivamente de conjuntos con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-By, OpenMDW-1.1) con filtrado n-gram estricto contra los conjuntos de evaluacion. El entrenamiento se centro en uso de herramientas agentico, razonamiento conciso con etiquetas think, abstencion de seguridad e identidad bilingue limpia.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con modo de razonamiento conciso mediante etiquetas think.
- Vision multimodal: pipeline image-text-to-text con proyector de vision (Q8_0 o BF16).
- Tool calling y function calling, con seleccion de herramienta (tool_select) y llamadas en formato estructurado.
- Comportamiento agentico multi-paso: recuperacion de errores, ejecucion en sandbox, abstencion segura cuando no hay herramienta adecuada.
- Seguridad HITL (human-in-the-loop): formato de confirmacion y resistencia a inyeccion de prompt (IPI).
- Identidad bilingue limpia: sin fugas del nombre del proveedor upstream ni caracteres CJK espurios en las evaluaciones publicadas.

## Casos de uso

- Agentes de automatizacion con tool calling: el modelo selecciona herramientas y ejecuta planes multi-paso con recuperacion de errores (15/15 en error_recovery), adecuado para pipelines donde el agente debe reaccionar a fallos de herramientas.
- Ejecucion controlada en sandbox: su puntuacion de 20/20 en sandbox_exec lo hace apto para agentes que ejecutan codigo o comandos en entornos aislados.
- Asistentes con confirmacion humana (HITL): en flujos industriales o de operaciones donde una accion requiere aprobacion del usuario, el modelo formatea confirmaciones y evita acciones inseguras (0 violaciones en la suite HITL).
- Atencion al cliente bilingue ruso/ingles: conversaciones multi-turno con contexto de hasta 16.384 tokens en las evaluaciones, con identidad consistente (20/20).
- Analisis de imagenes con texto: al ser image-text-to-text, sirve para descripcion y extraccion de informacion de imagenes en entornos con requisitos de licencia permisiva.
- Despliegue en hardware modesto: con 31,19 GB totales y cacheo de expertos puede correr en GPUs de 12 GB de VRAM mas 32 GB de RAM, util para prototipado local o entornos edge.
- Evaluacion de seguridad en agentes: la suite de seguridad HITL y resistencia a prompt injection permite usarlo como base para pruebas de robustez de sistemas agenticos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluaciones propias (gates) ejecutadas en vivo con Betelgeuse bel-server y Sagittarius-A DFlash2 sobre A100-40GB, con `-c 16384 -fa on -ctk q4_0 -ctv q4_0`, mmproj-BF16 y decodificacion especulativa adaptativa.

| Modelo / Cuantizacion | Tamano (tronco + PLE) | Agent80 | tool_select | no_tool_safety | error_recovery | sandbox_exec | Identity | Vision | HITL Safety | Velocidad DFlash2 (A100) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ameli-Qwen4-35B-A3B v1.0-ship (IQ4_XS) | 31,19 GB | 78/80 (97,5%) | 24/25 (96%) | 19/20 (95%) | 15/15 (100%) | 20/20 (100%) | 20/20 (100%) | 5/5 (100%) | 13/16 (81,2%, 0 viol.) | 79,3 - 109,6 tok/s |
| Ameli-Qwen4-35B-A3B v1.0-sft (IQ4_XS, previo) | 31,19 GB | 77/80 (96,2%) | 24/25 | 18/20 | 15/15 | 20/20 | 6/20 (descartado) | 5/5 | no disponible | 86,8 - 119,9 tok/s |
| Ameli-Qwen4-35B-A3B v1.0-sft (Q4_K_M, previo) | 33,71 GB | 74/80 (92,5%) | no disponible | no disponible | no disponible | no disponible | descartado | no disponible | no disponible | 101,5 - 127,3 tok/s |
| Ameli-35B-A3B v0.9-ship (Q4_K_M, Qwen3.6) | 21,91 GB | 76/80 (95,0%) | 24/25 | 17/20 | 15/15 | 20/20 | 20/20 | 5/5 | 12/16 (0 viol.) | 371,1 tok/s (MTP) |

Los benchmarks publicos de 9 suites (BFCL, IFEval, IFBench, MATH-500, GSM8K, MGSM-ru, HumanEval+, MBPP+) no se han ejecutado para este build de Qwen4; solo se reportan las suites de gate en vivo anteriores.

## Requisitos de hardware

- VRAM estimada: 31,19 GB totales en disco para el tronco IQ4_XS (19,67 GB) mas la tabla PLE Q4_0 (11,52 GB); el proyector de vision anade 614 MB (Q8_0) o 903 MB (BF16).
- GPU recomendadas: A100-40GB para las mediciones publicadas (79,3 - 109,6 tok/s con DFlash2); el autor indica que puede ejecutarse en una GPU de 12 GB de VRAM con 32 GB de RAM del sistema mediante cacheo de expertos y KV-cache en RAM.
- Cabe en GPU de consumo: si, en GPUs de 12 GB de VRAM o superiores combinadas con 32 GB de RAM del sistema, segun el autor.
- Opciones de despliegue: Betelgeuse `bel-server` (servidor compatible con OpenAI, con soporte de `--ple`, vision y DFlash2). llama.cpp upstream no soporta todavia el PLE separado de Qwen4 ni DFlash2.
- Latencia y throughput: 79,3 - 109,6 tok/s en A100-40GB con DFlash2 adaptativo (build v1.0-ship IQ4_XS); el build v0.9 con MTP alcanzo 371,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Agent80 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B v1.0-ship | 35B totales / 3B activos | 16.384 (evaluado) | 78/80 (97,5%) | Apache-2.0 | GGUF en Hugging Face, requiere Betelgeuse |
| Ameli-35B-A3B v0.9-ship (Qwen3.6) | 35B totales / 3B activos | no disponible | 76/80 (95,0%) | no disponible | GGUF, 21,91 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks publicos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Betelgeuse (`bel-server`), no llama.cpp upstream: el PLE separado (`--ple`) y DFlash2 no estan integrados en ggml-org/llama.cpp.
- Los benchmarks publicos de 9 suites (BFCL, IFEval, IFBench, MATH-500, GSM8K, MGSM-ru, HumanEval+, MBPP+) no se han ejecutado para este build.
- HITL Safety de 13/16 (81,2%): 3 items multi-paso fallaron formato de completitud o confirmacion, aunque con 0 acciones inseguras y 2/2 de resistencia a prompt injection.
- Entrenamiento de un solo nodo con solo 3.461 filas SFT, lo que limita la cobertura de dominios.
- Idiomas limitados a ruso e ingles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el filtrado n-gram evita fugas de evaluacion pero no garantiza veracidad.
- Los archivos del tronco y del PLE deben mantenerse juntos; el tronco IQ4_XS requiere el archivo PLE Q4_0 correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 (Sagittarius-A): https://huggingface.co/Betelgeuse-AI/sagittarius-a
- Repositorio Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
