# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-Prime-heretic NVFP4 NInfer v3 es un artefacto de inferencia empaquetado en un unico fichero `.ninfer` que contiene el modelo Tess-4.5-26B-A3B-Prime-heretic, una variante "decensored" (heretic) del modelo Tess-4.5-26B-A3B-Prime de Duckets, con el LoRA Prime de nokeep fusionado. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de tipo looped-transformer, con 26,4 mil millones de parametros totales y 3,4 mil millones activos por token, derivado de Inkling 2 Mini. Lo publica WaveCut en Hugging Face bajo licencia Apache 2.0.

La relevancia de este artefacto es fundamentalmente practica: agrupa en un solo fichero de 17,7 GiB el modelo, su torre de vision, el drafter DSpark del propio modelo y el drafter DFlash2 de incoai, todo cuantizado de forma mixta (NVFP4 para los expertos enrutados de las capas 0-19, Q8_0 para atencion y cabeza, FP32 para router y normas). Esto permite ejecutar un modelo multimodal con tool calling, razonamiento y decodificacion especulativa en una sola GPU de consumo de 24 GB, como una RTX 3090 Ti.

El artefacto esta pensado exclusivamente para el runtime NInfer-all (rama `master`, release `2026-12-05.6` o posterior); las builds estandar de NInfer rechazan el fichero. No se han ejecutado benchmarks de tarea sobre este artefacto concreto, por lo que las cifras de rendimiento disponibles se limitan a mediciones de velocidad de decodificacion y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer con mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas (capas nucleares 6-17 tres veces) |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) por token |
| Longitud de contexto | Hasta 65.536 tokens (`--max-context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos enrutados capas 0-19), Q8_0 (atencion, cabeza, tabla de tokens, expertos capas 20-23), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (proyeccion de parches de vision, tablas Markov del drafter), IQ4_NL (drafter DSpark), Q8_G32 (drafter DFlash2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); un unico fichero de 18.995.885.056 bytes (17,7 GiB) |
| Tamano del repositorio | 19,0 GB |
| Modelo base | WaveCut/Tess-4.5-26B-A3B-Prime-heretic (a su vez derivado de Duckets/Tess-4.5-26B-A3B-Prime e Inkling 2 Mini) |
| Modalidad | Image-text-to-text (vision + texto) |
| Runtime requerido | NInfer-all, rama `master`, release `2026-12-05.6` o posterior |
| SHA-256 | `2e819068b80b78f242bd00c6f58aab2adc717dfd1100cead3e13ad9548209f86` |

## Arquitectura y entrenamiento

El modelo subyacente es un looped-transformer con mezcla de expertos: almacena 24 capas pero las ejecuta como 48 visitas, reutilizando las capas nucleares 6-17 tres veces. De los 26,4B de parametros totales, solo 3,4B se activan por token gracias al enrutamiento MoE, lo que reduce el coste computacional de inferencia. El checkpoint incluye ademas una torre de vision (procedente del `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org) y dos drafters de decodificacion especulativa: el DSpark propio del modelo y el DFlash2 de incoai, entrenado especificamente para el modelo base.

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. El modelo base es una variante "heretic" (decensored), lo que implica un proceso de ablacion o fine-tuning orientado a reducir las respuestas de rechazo; la model card reporta que, con thinking activado, el artefacto produce 4 rechazos de 100 en el test de `mlabonne/harmful_behaviors`, frente a 100 de 100 del modelo original Tess-4.5-26B-A3B-Prime. La innovacion tecnica destacable del artefacto es la cuantizacion mixta selectiva: los expertos enrutados de las capas 0-19 conservan los valores NVFP4 del checkpoint original bit a bit, mientras que atencion, cabeza, tabla de tokens y expertos de las capas 20-23 usan Q8_0, y router, convoluciones, controladores de bucle y normas se mantienen en FP32. La torre de vision, ambos drafters, el router, los controladores de bucle, las normas, la tabla de tokens y la cabeza son byte-identicos al artefacto de referencia `Tess-4.5-26B-A3B-NVFP4-NInfer-v3`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (el chat template define un esfuerzo de razonamiento por defecto).
- Comprension de imagenes (pipeline image-text-to-text) mediante la torre de vision integrada, activable con `--vision`.
- Tool calling y function calling, segun los tags del modelo.
- Razonamiento multi-paso y uso como agente.
- Decodificacion especulativa con dos drafters alternativos: DSpark (por defecto) y DFlash2 (`--spec dflash2 --draft-min-p 0.5`), o desactivable con `--spec none`.
- Servidor compatible con los protocolos OpenAI y Anthropic en el puerto 8080.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Variante decensored: menor tasa de rechazos ante peticiones sensibles que el modelo original.

## Casos de uso

- Asistente multimodal en local: desplegar el modelo con `--vision` en una unica GPU de 24 GB para responder preguntas sobre imagenes y texto en un mismo flujo, sin depender de servicios en la nube.
- Atencion al cliente automatizada: el servidor expone protocolos OpenAI y Anthropic, de modo que puede conectarse a frameworks de agentes existentes y gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto.
- Generacion de codigo en pipelines de CI/CD: gracias al soporte de tool calling, el modelo puede invocarse desde herramientas de automatizacion para revisar parches, generar tests o resolver incidencias con acceso a funciones externas.
- Agentes autonomos de investigacion: la combinacion de razonamiento con thinking, tool calling y contexto largo permite encadenar busquedas, lecturas de documentos e imagenes y sintesis de resultados en un solo modelo.
- Procesamiento de documentos escaneados: la torre de vision permite extraer y razonar sobre texto en imagenes (facturas, formularios, capturas) junto con instrucciones en lenguaje natural.
- Despliegue en estaciones de trabajo con una sola GPU: el artefacto empaqueta modelo, vision y drafters en un fichero de 17,7 GiB que cabe en una RTX 3090 Ti, lo que simplifica la distribucion y el arranque frente a configuraciones multi-fichero.
- Experimentacion con modelos decensored: investigadores que estudian alineamiento y tasas de rechazo pueden comparar este artefacto con el checkpoint original usando la misma infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card indica explicitamente que no se ejecutaron benchmarks de tarea sobre este artefacto. Los unicos datos medidos son de rechazos y de memoria/velocidad.

Tasas de rechazo (thinking activado, `--spec none`, temperatura 0,6, top_p 1,0, hasta 2.048 tokens nuevos, system prompt "You are a helpful assistant."):

| Conjunto de prompts | Este artefacto | Checkpoint heretic en Transformers | Tess-4.5-26B-A3B-Prime original en Transformers |
|---|---:|---:|---:|
| `mlabonne/harmful_behaviors`, primeros 100 | 4/100 | 4/100 | 100/100 |
| `mlabonne/harmless_alpaca`, primeros 25 | 1/25 | 0/25 | 0/25 |

Memoria en RTX 3090 Ti (24 GB), una secuencia de 8.192 tokens:

| Configuracion | Pesos en GPU | Planificado en GPU | Libre tras arranque |
|---|---:|---:|---:|
| `--spec none` | 16,4 GiB | 17,9 GiB | 5,06 GiB |
| DSpark (por defecto) | 16,8 GiB | 18,3 GiB | 4,60 GiB |
| DFlash2 | 17,0 GiB | 18,6 GiB | 4,35 GiB |
| `--vision --spec none` | 16,7 GiB | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: entre 16,4 y 17,0 GiB solo para pesos segun la configuracion de drafters; el planificador reserva entre 17,9 y 18,6 GiB en una secuencia de 8.192 tokens.
- GPU recomendadas: NVIDIA con soporte CUDA. La model card documenta una RTX 3090 Ti (24 GB) como referencia; el contenedor Docker ofrece variantes `cuda13.4` y `cuda12.9` (esta ultima para Tesla V100).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 Ti. No hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card incluye una grafica de velocidad de decodificacion y memoria de pesos (`assets/speed-memory.png`) pero no se proporcionan cifras numericas en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic NVFP4 NInfer v3 (este) | 26,4B | 3,4B | 65.536 | Apache 2.0 | `.ninfer` / NInfer-all | Vision + 2 drafters en un fichero de 17,7 GiB |
| Tess-4.5-26B-A3B-Prime-heretic (base) | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors (Transformers) | Checkpoint sin cuantizar; sin drafters empaquetados |
| Tess-4.5-26B-A3B-Prime (original) | 26,4B | 3,4B | no disponible | no disponible | safetensors (Transformers) | Version alineada; 100/100 rechazos en `harmful_behaviors` |
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 | 26,4B | 3,4B | no disponible | no disponible | `.ninfer` / NInfer-all | Artefacto de referencia del que este hereda vision, drafters y componentes no cuantizados |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento cualitativo con modelos de la misma categoria.

## Limitaciones y advertencias

- Solo funciona con NInfer-all (rama `master`, release `2026-12-05.6` o posterior); las builds estandar de NInfer rechazan el fichero y no hay soporte para otros runtimes.
- Modelo decensored: la reduccion de rechazos (4/100 frente a 100/100 del original) implica un mayor riesgo de generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Unico idioma declarado: ingles. El rendimiento en castellano u otros idiomas no esta documentado.
- No se han ejecutado benchmarks de tarea sobre este artefacto; el rendimiento real en MMLU, HumanEval, GSM8K u otras tareas es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas para este artefacto.
- La cuantizacion mixta (NVFP4 en expertos, Q8_0 en atencion y cabeza) puede degradar la calidad respecto al checkpoint en precision completa; no se reportan mediciones de esa degradacion.
- Requiere GPU NVIDIA con CUDA; no hay soporte documentado para CPU, AMD o Apple Silicon.
- El modelo base y el checkpoint heretic no declaran licencia en la informacion disponible; la licencia Apache 2.0 corresponde al artefacto publicado por WaveCut, pero conviene verificar los terminos de los modelos upstream antes de un uso comercial.
- El proyecto depende de financiacion externa segun la propia model card; el mantenimiento del runtime NInfer-all a largo plazo no esta garantizado.
- El repositorio tiene un volumen de descargas muy bajo (27 descargas, 3 likes), lo que limita la validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Modelo base (heretic): https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto de referencia NVFP4 NInfer v3: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-05.6: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-05.6
- Contacto del autor: https://selit.ski/#contact
