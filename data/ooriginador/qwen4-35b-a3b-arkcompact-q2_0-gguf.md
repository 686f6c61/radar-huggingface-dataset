# Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF

## Resumen

Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF es una cuantizacion GGUF de tipo post-training (PTQ) del modelo base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts (MoE) de aproximadamente 35B parametros totales con unos 3B activos por token. La conversion y cuantizacion la ha realizado ArkheionNet (usuario Ooriginador) con el objetivo de permitir la ejecucion de un MoE de 35B en hardware de consumo con 8 GB de VRAM mas memoria de sistema, mediante streaming de expertos en CPU.

El artefacto resultante ocupa 15,57 GiB (unos 16,7 GB, equivalentes a 2,41 bits por peso) y comprime el checkpoint BF16 original de 113,65 GB en un factor de aproximadamente 7,3x. Se distribuye bajo licencia Apache 2.0 y esta pensado como baseline reproducible previo a un futuro ajuste QAT (Quantization-Aware Training) que el autor anuncia para mas adelante.

La relevancia de esta ficha radica en que documenta un caso concreto de cuantizacion agresiva Q2_0 sobre una arquitectura hibrida poco habitual (atencion lineal GatedDeltaNet combinada con atencion completa y MoE de 256 expertos), con mediciones empiricas reales de rendimiento en una GPU AMD Radeon RX 6600M de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`qwen4exp`, `Qwen4MoeForConditionalGeneration`): 30 capas de atencion lineal GatedDeltaNet + 10 capas de atencion completa GQA |
| Parametros totales | Aproximadamente 35B segun model card; 55.518.065.792 (55,5B) segun safetensors del modelo base |
| Parametros activos | Aproximadamente 3B por token (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | Q2_0 (2,41 bits por peso); el repo solo contiene esta variante |
| Idiomas soportados | Ingles, portugues, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen4-35b-a3b-q2_0.gguf`); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 40 capas: 30 capas de atencion lineal basadas en GatedDeltaNet (16 cabezas K, 32 cabezas V, dimension de cabeza 128, convolucion con `conv_k = 4`) y 10 capas de atencion completa con GQA (16 cabezas de atencion, 2 cabezas KV, dimension de cabeza 256, puerta de salida sigmoide, `partial_rotary_factor = 0.25` y un indexador disperso con presupuesto de 2048). Todas las capas incorporan un MoE de grano fino con 256 expertos enrutados (top-8 por token, `moe_intermediate_size = 512`) mas un experto compartido de 512. Incluye ademas extensiones Hyper-Connections (`hc_count = 4`, `hc_lowrank = 256`), PLE (`ple_layer_ids = [2]`) y una cabeza MTP.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la documentacion facilitada. La model card de esta variante se centra exclusivamente en el proceso de conversion y cuantizacion: partiendo de los 33 shards BF16 oficiales (113,65 GB), se convierte a un GGUF intermedio BF16 mediante un fork de llama.cpp con soporte para la arquitectura `qwen4exp` y se cuantiza con `llama-quantize ... Q2_0`. La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion agresiva sobre pesos MoE de 256 expertos y tablas PLE, sin recuperacion QAT, lo que constituye un baseline explícitamente declarado como degradado.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad multilingue declarada para ingles, portugues, chino y uso multilingue general.
- Soporte de arquitectura MoE con enrutamiento top-8, lo que reduce el coste computacional por token a unos 3B parametros activos.
- Compatibilidad con endpoints OpenAI mediante `llama-server` (flag `--jinja` para plantillas de chat).
- Capacidad de ejecucion hibrida GPU/CPU con streaming de expertos MoE.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido para esta variante cuantizada.

## Casos de uso

- Experimentacion en hardware de consumo: el modelo permite probar un MoE de 35B en equipos con 8 GB de VRAM y 16 GB de RAM, usando `-ngl 40` para descargar atencion y capas densas a GPU y dejar los expertos en CPU; util para investigadores sin acceso a GPUs de datacenter.
- Reproduccion de baselines de cuantizacion: sirve como referencia PTQ pre-QAT para medir la degradacion de perplejidad y coherencia frente a futuros checkpoints alineados con QAT; adecuado para trabajos academicos sobre compresion de modelos.
- Evaluacion de arquitecturas hibridas: permite estudiar en la practica el comportamiento de GatedDeltaNet combinado con atencion completa y MoE, comparando latencias y calidad frente a transformers densos.
- Servicio local de chat multilingue: con `llama-server` y plantilla Jinja se puede desplegar un endpoint compatible con la API de OpenAI para prototipos internos en ingles, portugues o chino, aceptando el throughput reducido (1,75 tok/s en la configuracion medida).
- Pruebas de integracion en pipelines llama.cpp: util para validar builds con soporte `qwen4exp`, comprobar la compatibilidad de tokenizer y verificar el rechazo correcto de arquitecturas no soportadas en builds upstream.
- Docencia y demostraciones: el tamano manejable del GGUF (16,7 GB) y su licencia Apache 2.0 permiten distribuirlo en entornos educativos para ilustrar tecnicas de cuantizacion extrema y ejecucion hibrida CPU/GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta mediciones empiricas de hardware:

| Metrica | Valor medido |
|---|---|
| GPU | AMD Radeon RX 6600M (gfx1030, 8 GB VRAM) |
| CPU | AMD Ryzen 5 5600GT (12 hilos) |
| Delta de VRAM con `-ngl 40` | +1,47 GiB |
| Huella en RAM del host | 9,36 GiB |
| Throughput de decodificacion en caliente (`llama-server`, MoE en CPU) | 1,75 tok/s (2,16x mas rapido que un 27B Q4_K_M bajo presion de swap) |
| Motor nativo ternario ARK4SHRD_v1 (referencia del autor) | 17,25 tok/s con 87,4% de acierto de cache Zipf; 29,92 tok/s con residencia del 100% (14,11 ms/token) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,47 GiB adicionales en GPU con `-ngl 40`, mas unos 9,36 GiB de RAM del host para el streaming de expertos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM compatible con ROCm o CUDA; el autor valida en AMD Radeon RX 6600M (gfx1030). Para residencia completa de expertos se necesitaria mucha mas VRAM (no cuantificada en la informacion).
- Cabe en GPU de consumo: si, en el sentido de ejecucion hibrida; no cabe completo en una unica GPU de consumo de 8-16 GB.
- Opciones de despliegue: `llama-server` y `llama-cli` de un build de llama.cpp con soporte `qwen4exp`; el motor nativo ARK4SHRD_v1 del autor (Rust + HIP) como alternativa experimental.
- Latencia y throughput: 1,75 tok/s en la configuracion medida con MoE en CPU; hasta 29,92 tok/s en el motor nativo con residencia total de expertos en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ArkCompact-Q2_0 (este) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Cuantizacion Q2_0 PTQ, 16,7 GB |
| Qwen4-35B-A3B (base BF16) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors en HF | 113,65 GB, calidad de referencia |
| 27B denso Q4_K_M (mencionado por el autor) | 27B | No disponible | No disponible | No disponible | Referencia de velocidad: 2,16x mas lento bajo swap en la prueba del autor |

No se dispone de datos de benchmarks que permitan una comparacion de calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- Baseline PTQ sin QAT: a 2,41 bits por peso, la cuantizacion agresiva de las capas MoE de 256 expertos y las tablas PLE puede introducir degradacion de coherencia y aumento de perplejidad frente a BF16 o Q4_K_M; el propio autor lo declara como artefacto previo a un futuro checkpoint QAT.
- Soporte de arquitectura limitado: los builds estandar de llama.cpp sin soporte `qwen4exp` rechazaran la cabecera GGUF; es necesario compilar un fork compatible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsiblemente elevado por la compresion extrema; no recomendado para produccion sin evaluacion previa.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base Qwen4-35B-A3B, sin analisis especifico.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los ejemplos de uso limitan a 4096 tokens; los idiomas declarados son ingles, portugues, chino y multilingue, sin garantia para castellano.
- Rendimiento muy bajo en configuracion CPU-MoE (1,75 tok/s), lo que limita su uso interactivo; solo el motor nativo del autor alcanza velocidades practicas.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada del cuantizado hace desaconsejable su uso en produccion sin validacion.
- Ausencia de descargas y likes en el repositorio en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos o demos) adicionales en la informacion proporcionada.
