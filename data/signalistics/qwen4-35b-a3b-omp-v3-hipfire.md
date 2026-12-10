# Signalistics/Qwen4-35B-A3B-omp-v3-hipfire

## Resumen

Signalistics/Qwen4-35B-A3B-omp-v3-hipfire es una build cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, fusionada con el LoRA `omp-v3` de wolfiesch y su cabeza especulativa MTP asociada. El artefacto está empaquetado en formato propietario Hipfire (`MQ4-XTS-RTN-SYM`) y orientado especificamente a GPUs AMD con arquitectura RDNA y target `gfx1201` (Radeon AI PRO R9700). El objetivo del autor es ofrecer una distribucion lista para produccion de un modelo de agentes y coding afinado, con decodificacion especulativa DFlash2 y soporte de vision, ejecutable sobre hardware AMD sin necesidad de CUDA.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (la nomenclatura A3B lo indica). La build ocupa 39,46 GiB en disco, incluye 128 shards PLE Q8 embebidos, atencion y embeddings en Q8/F16, y un `lm_head` en MQ6G256V2. Ademas incorpora los 31/31 tensores de la cabeza MTP `mtp-v3t-mask` y un sidecar de vision F16 separado con 333 tensores `model.visual.*`.

La relevancia actual radica en que es una de las primeras distribuciones publicas de Qwen4 en formato Hipfire para AMD, con parches que habilitan tool calling estilo OpenAI y sesiones multi-imagen sobre la ruta de vision Qwen4Vl. La licencia Apache 2.0 del base se mantiene, aunque el formato de pesos y el runtime son especificos del ecosistema Hipfire.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion GDN y cabeza MTP especulativa |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | ~3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 196.608 tokens (192K) con vision en 32 GiB; 262.144 (256K) solo texto |
| Tipos de cuantizacion | MQ4-XTS-RTN-SYM (expertos enrutados), Q8F16 (atencion/GDN/embeddings), MQ6G256V2 (`lm_head`), Q8 (PLE shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hipfire `.mq4-xts-rtn-sym`, `.mq4v2.hfq`, `.hfq` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion GDN (probablemente una variante de attention linear o gated del linaje Qwen) y una cabeza de prediccion multi-token (MTP) que actua como draft especulativo nativo. Sobre esa base, el LoRA `omp-v3` de wolfiesch ha sido fusionado en los pesos del trunk, y se ha incorporado la cabeza `mtp-v3t-mask` con 31 tensores y 1.133 entradas para mantener coherencia en la decodificacion especulativa. La cuantizacion se realizo con el runtime `warpfront/hipfire`, aplicando RTN simetrico a los expertos enrutados y manteniendo en mayor precision las capas sensibles (atencion, GDN, embeddings y `lm_head`).

El pipeline de build incluye scripts, tests unitarios y notas de release en el repositorio `Signalistics/qwen4-35b-omp-hipfire`. Se añaden dos parches al runtime Hipfire beta: uno que admite sidecars de vision `qwen4_moe` con `out_hidden_size=2048`, y otro que habilita tool calling estilo OpenAI y sesiones multi-imagen sobre `VisionRoute::Qwen4Vl`. Ambos parches no tocan kernels de GPU. El sistema incorpora tambien un draft DFlash2 (`qwen4-35b-a3b-dflash2.mq4v2.hfq`, 378,5 MiB) para decodificacion especulativa adicional.

Los datos de entrenamiento del modelo base y del LoRA no se detallan en la informacion disponible; no se especifica numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`low`, `high`, `xhigh`; `medium` es rechazado).
- Generacion de codigo y edicion de archivos, afinado especificamente via LoRA `omp-v3` para tareas de agentes de codigo.
- Tool calling estilo OpenAI (`tools`) en texto, con un limite de 256 herramientas por peticion en Hipfire.
- Tool calling con vision e imagenes multiples mediante los parches `0002-qwen4-vl-tools.patch` (pensado para agentes que inspeccionan capturas de pantalla).
- Capacidades de vision a traves del sidecar F16 `qwen4-35b-a3b-vision.hfq` (333 tensores visuales).
- Razonamiento multi-paso y comportamiento agentico (suite `omp-lora` de 12 tareas `hard`).
- Decodificacion especulativa nativa (MTP) y adicional (DFlash2) para acelerar inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo esta afinado con `omp-v3` para tareas de edicion de archivos y resolucion de issues; el benchmark reportado muestra una reduccion del 67,4% en tiempo total y del 68,1% en tokens de salida frente al base en la suite `omp-lora` de 12 tareas, lo que lo hace adecuado para pipelines CI/CD con agentes.
- Inspeccion de capturas de pantalla en flujos de desarrollo: con los parches de vision y multi-imagen, el modelo puede recibir varias imagenes por sesion y usar tool calling para analizar UI, errores visuales o diagramas.
- Atencion al cliente con contexto largo: los 196.608 tokens de contexto (262.144 en solo texto) permiten mantener conversaciones multi-turno con historiales extensos o documentos adjuntos.
- Asistente de terminal y automatizacion local: el runtime Hipfire y el formato `.mq4` estan pensados para ejecutarse en GPUs AMD consumer y profesionales, lo que facilita despliegues on-premise sin CUDA.
- Analisis de repositorios y refactorizacion: la ventana de 256K en texto permite cargar arboles de proyecto completos y razonar sobre multiples archivos en una sola pasada.
- Generacion de codigo con latencia baja: la decodificacion DFlash2 alcanza 204,3 tok/s en modo greedy de codigo y 158,8 tok/s en la suite real, lo que lo hace viable para autocompletado interactivo.
- Procesamiento de documentos con vision: el sidecar visual permite extraer informacion de capturas, diagramas o PDFs renderizados en pipelines de agentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en una AMD Radeon AI PRO R9700 (`gfx1201`), suite `omp-lora` de 12 tareas `hard` (11 ejecutables), `omp/19.4.9`, Hipfire beta con parches, DFlash2 `auto`, `effort=low`:

| Metrica | Qwen4-35B-A3B base | Qwen4-35B-A3B + omp-v3 | Delta |
|---|---:|---:|---:|
| Tiempo total (12 tareas) | 476 s | 155 s | -67,4% (3,07x mas rapido) |
| Mediana por tarea | 11,7 s | 7,5 s | -35,9% |
| Tokens de salida totales | 60.853 (5.071/tarea) | 19.418 (1.618/tarea) | -68,1% (3,13x menos) |
| Decodificacion DFlash2 en vivo | 137,8 tok/s (τ 1,65) | 158,8 tok/s (τ 2,03) | +15,2% tok/s, +23% τ |
| Tasa de error de edicion | 31,6% (6/19) | 22,2% (4/18) | -9,4 pts |
| Tasa de error de herramienta | 16,0% (15/94) | 12,4% (11/89) | -3,6 pts |
| Tareas ejecutables superadas | 11/11 | 10/11 (fallo en `hard-ini-parser` a `effort=low`) | -1 (1 repeticion) |

Decodificacion DFlash2 con prompt unico: 204,3 tok/s (τ 2,50) en codigo greedy sin thinking; 139,9 tok/s (τ 1,10) en prosa greedy; 247,3 tok/s en el caso restante (dato truncado en la informacion disponible). Para resultados de SWE-bench Verified sobre 500 tareas con `omp-v3`, el autor remite al repositorio `wolfiesch/omp-lora`.

## Requisitos de hardware

- VRAM estimada: ~27,1 GiB en reposo con vision tower residente y `max_seq=196608`; reserva adicional de ~2.050 MiB. Los 21,76 GB de shards PLE Q8 se transmiten desde RAM del host.
- GPU objetivo: AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`). El formato Hipfire esta orientado a RDNA; no se menciona soporte CUDA.
- Cabe en GPU consumer AMD de gama alta con 32 GiB; en GPUs con menos VRAM habria que reducir `max_seq` o prescindir de vision.
- Opciones de despliegue: runtime `warpfront/hipfire` beta (>= 2e6d171cbeb5), con configuracion via `models.toml` y `dflash-drafts.conf`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 158,8 tok/s en carga real de agente; 204,3 tok/s en codigo greedy; 139,9 tok/s en prosa greedy. Latencia mediana por tarea de 7,5 s en la suite de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-omp-v3-hipfire | 35B (~3B activos) | 196K (192K con vision) | Hipfire `.mq4` | Apache 2.0 | AMD RDNA (`gfx1201`) |
| Qwen4-35B-A3B (base) | 35B (~3B activos) | no disponible | safetensors (original) | Apache 2.0 | GPU genericas |
| Qwen4-35B-A3B-omp-v3-lora | 35B (~3B activos) | no disponible | LoRA (adaptador) | no disponible | GPU genericas |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.mq4-xts-rtn-sym` es propietario de Hipfire y no es compatible con safetensors, GGUF, vLLM, llama.cpp ni Ollama; el modelo queda atado al runtime `warpfront/hipfire`.
- El soporte de vision y tool calling con imagenes requiere aplicar dos parches al runtime beta; sin ellos, la auto-deteccion de sidecars de vision falla en el pre-warm. El sidecar debe colocarse en un directorio separado (`vision-sidecars/`) y pasarse via `HIPFIRE_VISION_SIDECAR`.
- El esfuerzo de razonamiento `medium` es rechazado por el modelo; solo acepta `low`, `high` y `xhigh`.
- Hipfire rechaza data URIs `image/webp` con HTTP 400; en `oh-my-pi` hay que definir `OMP_NO_WEBP=1`.
- Limite de 256 herramientas por peticion en Hipfire.
- En la suite de referencia, el modelo fallo `hard-ini-parser` a `effort=low` (10/11 tareas ejecutables), por lo que puede requerir subir el esfuerzo en tareas de parsing.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de alucinacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente del artefacto.
- La licencia Apache 2.0 aplica al modelo base; conviene verificar la del LoRA `omp-v3` y la del runtime Hipfire antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Signalistics/Qwen4-35B-A3B-omp-v3-hipfire
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA `omp-v3`: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Cabeza MTP `mtp-v3t-mask`: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Runtime Hipfire: https://github.com/warpfront/hipfire
- Repositorio de build: https://github.com/Signalistics/qwen4-35b-omp-hipfire
- Suite de evaluacion `omp-lora`: https://github.com/wolfiesch/omp-lora
- Draft DFlash2: https://huggingface.co/hipfire-models/qwen4-35b-a3b
