# pepebe/KraftsCoder-30B-v0.2-DFlash2-MLX-4bit

## Resumen

KraftsCoder-30B-v0.2-DFlash2-MLX-4bit es un modelo borrador (*draft model*) de decodificacion especulativa desarrollado por el usuario pepebe, destilado de forma personalizada a partir de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo generativo autonomo: su funcion es acelerar la inferencia del modelo objetivo `pepebe/KraftsCoder-30B-v0.2-oQ4e` en el runtime oMLX sobre hardware Apple Silicon, proponiendo secuencias de tokens que el modelo de 30B verifica en una sola pasada.

Tecnicamente se trata de una red de solo 5 capas, 1,71 GB, empaquetada en formato MLX con cuantizacion afin de 4 bits (grupo de 64), y configurada con `block_size=16` y `target_layer_ids=[1, 13, 25, 37, 49]`. Segun la model card del autor, la destilacion por KL forward top-16 contra los logits del profesor reduce la KL de validacion de 1,2955 a 0,8133 y eleva de 5,41 a 6,32 los tokens aceptados por ciclo, lo que se traduce en incrementos de throughput de entre el 8,0 % y el 25,4 % respecto al borrador base.

Su relevancia es acotada pero concreta: los modelos de 30B cuantizados a 4 bits en Apple Silicon estan limitados por ancho de banda de memoria, y la decodificacion especulativa es la tecnica mas eficaz para mitigar ese cuello de botella. Esta publicacion es una pieza de infraestructura de inferencia, no un modelo que un desarrollador pueda evaluar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (red de 5 capas para decodificacion especulativa); qwen3 como tag de arquitectura base |
| Parametros totales | no disponible (recuento sin verificar; el repo ocupa 1,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit con `group_size=64` en 46 proyecciones lineales; `candidate_selector`, convoluciones base y normas en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato nativo de MLX; libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 de 5 capas con `block_size=16`, que extrae caracteristicas de las capas objetivo `[1, 13, 25, 37, 49]` del modelo principal. El `candidate_selector` se mantiene congelado durante la destilacion, lo que significa que no aprende una seleccion propia de candidatos sino que se apoya en la del modelo base.

El entrenamiento consistio en una destilacion por divergencia KL forward con top-16 candidatos, realizada directamente contra los logits del profesor `KraftsCoder-30B-v0.2-oQ4e`. El autor reporta una reduccion de la KL de validacion de 1,2955 a 0,8133 y un aumento de tokens aceptados por ciclo de 5,41 a 6,32. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El borrador no dispone de `embed_tokens` ni de `lm_head` propios: los comparte con el modelo objetivo, por lo que no puede cargarse de forma aislada.

## Capacidades

- Decodificacion especulativa: proponer bloques de hasta 16 tokens para verificacion por el modelo objetivo.
- Eficiencia de aceptacion: incremento medido de 5,41 a 6,32 tokens aceptados por ciclo frente al borrador base.
- Integracion con el runtime oMLX (version de referencia 0.8.9) mediante los parametros `dflash_enabled` y `dflash_block_size`.
- Extraccion de caracteristicas intermedias de las capas 1, 13, 25, 37 y 49 del modelo principal.
- No soporta generacion de texto autonoma, tool calling, function calling, uso como agente, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de generacion de codigo en local sobre Apple Silicon: usar este borrador junto a `KraftsCoder-30B-v0.2-oQ4e` para elevar el throughput de 140,6 a 192,2 tok/s en escenarios de prompt de 32K y generacion de 1024 tokens, lo que reduce de forma directa el tiempo de espera en asistentes de codigo integrados en IDE.
- Servicio de completado en puesto de trabajo: con prompts largos (PP 65536) el incremento reportado es del 25,4 %, lo que hace viable mantener ventanas de contexto amplias en un Mac Studio sin degradar la experiencia de usuario.
- Despliegue con batching en un unico equipo: con lotes de 4 el rendimiento sube un 16,2 % (323,1 tok/s) y con lotes de 8 un 8,0 % (400,3 tok/s), util para servir a un equipo pequeno desde un solo nodo Apple Silicon.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el par de modelos permite medir el impacto de la destilacion KL top-16 frente a un borrador generico bajo las mismas condiciones de `block_size` y PP.
- Pipeline de generacion en lote para tareas de codigo (revision de diffs, generacion de tests, documentacion): el mayor throughput por ciclo reduce el coste energetico y la duracion de ejecuciones largas en maquinas sin GPU dedicada.
- Prototipado de asistentes con contexto largo: hasta 65536 tokens de prompt procesados con 128,2 tok/s, util para analizar repositorios completos o ficheros de configuracion extensos en local, sin salida a la nube.

Aviso importante: todos estos casos requieren el modelo objetivo `pepebe/KraftsCoder-30B-v0.2-oQ4e`; el borrador por si solo no genera texto.

## Benchmarks y rendimiento

El autor publica unicamente mediciones de velocidad en oMLX 0.8.9 con `block_size=16` y generacion de 1024 tokens sobre la prueba "Code gemischt". No hay datos de MMLU, HumanEval, GSM8K ni similares, y no corresponde atribuirlos a este artefacto.

| Prueba (TG 1024) | Muse Base + Base Drafter | KraftsCoder v0.2 + este Drafter | Delta |
|---|---|---|---|
| PP 1024 / TG 1024 | 118,2 tok/s | 140,6 tok/s | +19,0 % |
| PP 4096 / TG 1024 | 143,2 tok/s | 163,0 tok/s | +13,8 % |
| PP 16384 / TG 1024 | 150,2 tok/s | 181,8 tok/s | +21,0 % |
| PP 32768 / TG 1024 | 165,9 tok/s | 192,2 tok/s | +15,9 % |
| PP 65536 / TG 1024 | 102,2 tok/s | 128,2 tok/s | +25,4 % |
| Batch x4 | 278,1 tok/s | 323,1 tok/s | +16,2 % |
| Batch x8 | 370,5 tok/s | 400,3 tok/s | +8,0 % |

Metricas de destilacion reportadas: `val_kl` de 1,2955 a 0,8133; tokens aceptados por ciclo de 5,41 a 6,32.

## Requisitos de hardware

- VRAM o memoria unificada del borrador: 1,71 GB en 4 bits, mas la memoria del modelo objetivo, que no se detalla en la informacion disponible.
- Plataforma objetivo: Apple Silicon con el runtime oMLX (0.8.9 como version de referencia). No se menciona soporte para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac Apple Silicon con memoria unificada suficiente para alojar el modelo de 30B objetivo; el requisito dominante no es el borrador sino el modelo principal.
- Opciones de despliegue: exclusivamente oMLX, adjuntando la carpeta como `dflash_draft_model` con `dflash_enabled: true` y `dflash_block_size: 16`. No hay pesos GGUF, no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 128,2 a 192,2 tok/s con generacion de 1024 tokens y prompts entre 1024 y 65536 tokens; 400,3 tok/s con lote de 8, segun la tabla anterior.
- No puede cargarse de forma autonoma: depende de `embed_tokens` y `lm_head` del modelo objetivo.

## Comparativa con modelos similares

| Aspecto | Este modelo (DFlash2 MLX 4-bit) | Borrador base de Muse-Glimmer | Muse-Glimmer-1.5-30B-assistant |
|---|---|---|---|
| Rol | Draft model destilado | Draft model generico | Modelo objetivo (asistente) |
| Capas | 5 | no disponible | no disponible |
| Tamano | 1,71 GB | no disponible | 30B (segun nombre) |
| Throughput (PP 1024 / TG 1024) | 140,6 tok/s (par con objetivo) | 118,2 tok/s (par con objetivo) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | apache-2.0 | no disponible | no disponible |
| Formato | MLX 4-bit safetensors | no disponible | no disponible |

Alternativas directas de otros proveedores para decodificacion especulativa en Apple Silicon: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo objetivo `KraftsCoder-30B-v0.2-oQ4e` no produce texto ni puede cargarse aislado.
- Dependencia total de oMLX: no hay soporte declarado para llama.cpp, vLLM, Ollama ni otros runtimes.
- Especializacion en un unico par objetivo: los beneficios medidos (KL reducida, tokens aceptados) aplican a los logits de `KraftsCoder-30B-v0.2-oQ4e`; usarlo con otro modelo de 30B podria degradar la tasa de aceptacion.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval ni similares que permitan comparar capacidades, porque el artefacto no genera texto por si mismo.
- Alcance limitado: solo hardware Apple Silicon; sin GPU NVIDIA, AMD ni entornos Linux.
- Cifras de rendimiento autopublicadas por el autor en un unico test ("Code gemischt"), con una sola configuracion de `block_size`; no hay validacion independiente.
- La ficha registra 0 descargas y 1 like, y el repositorio se publico el 2026-12-31; es un artefacto reciente sin comunidad establecida.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Riesgo de alucinacion y sesgos: no evaluables para este artefacto; dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia, pero conviene revisar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`, no detalladas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pepebe/KraftsCoder-30B-v0.2-DFlash2-MLX-4bit
- Modelo objetivo: https://huggingface.co/pepebe/KraftsCoder-30B-v0.2-oQ4e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
