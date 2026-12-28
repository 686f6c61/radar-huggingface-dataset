# ouroborosofficial/Muse-Glimmer-1.5-30B-STQ-NVFP-Dual-16GB

## Resumen

Muse-Glimmer-1.5-30B-STQ-NVFP-Dual-16GB (Ouroboros 16 GB Edition) es una distribucion cuantizada del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por ouroborosofficial y orientada a ejecutar los 30.000 millones de parametros completos en una unica GPU de consumo con 16 GB de VRAM Blackwell (RTX 5080, 5070 Ti, 5060 Ti). El paquete parte del target pack STQ-3.50bpw-Attn4.00 creado por florian862-art y anade ingenieria propia de cuantizacion en tiempo de carga (NVFP-Dual) sobre el drafter de decodificacion especulativa DFlash 2, junto con optimizaciones de memoria del motor de inferencia Basalt.

El problema que resuelve es concreto: el motor Basalt estandar falla al asignar contexto al cargar el modelo con `--spec 16` en una GPU de 16 GB (`largest_context: 0`). Esta edicion reduce el consumo del drafter y del path de prefill lo suficiente para habilitar decodificacion especulativa 100 % sin perdida respecto al objetivo, vision y video nativos, y una ventana de contexto de hasta 262K tokens (152K en VRAM pura en modo headless o con pantalla en iGPU).

Su relevancia radica en que demuestra que un modelo denso de 30B con capacidades multimodales puede servirse a velocidades de decodificacion entre 194 y 1.032 tok/s y prefill de hasta 4.425 tok/s en hardware de consumo de 16 GB, con licencia Apache-2.0. La arquitectura del modelo base es densa (no MoE) y multimodal de entrada imagen-texto y video-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text y video nativo); decodificacion especulativa con drafter DFlash 2 de 5 capas |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262K tokens con `--kv int8 --kv-resident auto`; 152K en VRAM pura (headless/iGPU); 72K en VRAM pura con escritorio activo |
| Tipos de cuantizacion | STQ 3.50 bpw con atencion a 4.00 bpw; NVFP-Dual en el drafter (NVFP2.5-DUAL para bloques gate/up y NVFP3-DUAL para down/q/o/conv); KV cache int8 |
| Idiomas soportados | Ingles y multilingue (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete `.basalt` (formato del motor Basalt); tamano del repo 16,4 GB |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un transformer denso multimodal que acepta texto, imagenes y video nativo (`video_url` con DLLs compartidas de FFmpeg 9.x). Sobre el se aplica un target pack STQ-3.50bpw-Attn4.00: cuantizacion de pesos a 3,50 bits por peso con atencion a 4,00 bpw, con un KLD BF16 de 0,03635 y 94,26 % de Top-1, mejor que la NVFP4 oficial de Meta (0,0493). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta edicion es la cuantizacion NVFP-Dual aplicada en tiempo de carga al drafter DFlash 2 de 5 capas (activada con `BASALT_MUSEGLIMMER_DFLASH_QUANT=nvfp25_mix`): los bloques gate/up se empaquetan a 2,50 bpw con SwiGLU fusionado a Q8_1 usando instrucciones int8 de Tensor Core (`mma.m16n8k16.s32.s8.s8.s32`), y down/q/o/conv a 3,50 bpw en teselas coalescentes de 16x64, lo que ahorra 830 MiB de VRAM. Como el modelo objetivo verifica identicamente cada token borrador, la calidad de salida es 100 % sin perdida (delta de KLD BF16 de 0,000000 y paridad greedy bit a bit en 4 de 4 prompts). Se anaden ademas el selector DFlash en RAM fijada con cache en SMEM (9,74x mas rapido, -197 MiB), aliasing de PromptPath con kernels de prefill STQ MXFP8 (-347 MiB, +2,2 % de prefill) y verificacion STQ por filas de 64 (`BASALT_MUSEGLIMMER_VERIFY_ROWS=64`), que habilita los 1.032,3 tok/s en decodificacion estructurada.

## Capacidades

- Generacion de texto multimodal: entrada de texto, imagen y video nativo.
- Razonamiento y codigo: la evaluacion `eval_coding_hard.py` reporta 10/10 en revision de codigo (Pillar 3) y 10/10 en contradiccion a 35,2K tokens con JSON estricto (Pillar 4).
- Recuperacion en contexto largo: needle recall entre 81K y 190K tokens con resultado PASS.
- Decodificacion especulativa DFlash 2 con `--spec 16`, 100 % sin perdida en calidad respecto a `--spec 0` (paridad greedy 4/4 prompts, 1.024/1.024 tokens identicos bit a bit).
- Soporte de tres modos de decodificacion: conversacional, estructurado y prosa, con velocidades diferenciadas.
- Capacidades multilingues segun los metadatos del repositorio (ingles y multilingue); no se detalla la lista de idiomas.
- No se menciona soporte de tool calling, function calling ni agentes en la informacion disponible, aunque la evaluacion Terminal-Bench 2.1 con agente Pi esta en curso.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: con vision y video nativos y 262K de contexto, el modelo puede analizar capturas, documentos escaneados o clips de video junto a texto en una unica GPU de 16 GB.
- Revision de codigo automatizada: los resultados 10/10 en revision de codigo del script `eval_coding_hard.py` con 262K de contexto indican utilidad para revisar repositorios grandes o PRs extensos en pipelines de CI.
- Extraccion estructurada a partir de contexto largo: la prueba de contradiccion a 35,2K con JSON estricto al 100 % lo hace adecuado para extraer campos JSON de documentos largos con requisitos de consistencia.
- Analisis de video en produccion de medios: la carga de `video_url` con FFmpeg permite describir, indexar o etiquetar clips sin subir el material a la nube.
- Atendimiento de codigo con agentes: la decodificacion estructurada a 1.001-1.032 tok/s sobre contexto de 262K reduce la latencia en bucles de agente con salida formateada (tool calls, parches).
- Despliegue en portatiles o equipos con GPU consumer de 16 GB (RTX 5080, 5070 Ti, 5060 Ti): la VRAM pura alcanza 152K de contexto en modo headless o con pantalla en iGPU, util para entornos sin servidor dedicado.
- Investigacion en cuantizacion y decodificacion especulativa: la receta documentada (NVFP-Dual, selector en SMEM, verifica en filas de 64) sirve como referencia reproducible para evaluar perdida de calidad en esquemas de compresion agresiva.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia y de calidad obtenidas por el autor sobre una RTX 5080 de 16 GB a 360 W con riser PCIe 4.0 x16 y Windows 11.

| Setup | Contexto | pp16384 | pp65536 | tg conv | tg struct | tg prose | Decode ponderado | BF16 KLD |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Basalt stock (`--spec 16`) | cualquiera | OOM | OOM | OOM | OOM | OOM | OOM | falla al arrancar |
| Basalt stock (`--spec 0 --kv int8`) | 131K | 4.314 | 3.620 | 64,4 | 63,1 | 64,4 | 63,4 | 0,036354 |
| OpenEvals #1 <= 16 GB (Ora 3.1bpw, llama.cpp) | 262K | no disponible | no disponible | 43,6 | 43,6 | 43,6 | 43,6 | 3,1 bpw |
| Basalt Comm. #1 24 GB (RTX 5090 Laptop, NVFP4) | 64K | 5.541 | 4.219 | 161,0 | 884,6 | 115,2 | 422,5 | ~0,0493 |
| Ouroboros VRAM pura (`--kv int8`, escritorio activo) | 72K | 4.360 | 3.680 | 194,0 | 1.023,8 | 137,9 | 427,6 | 0,036354 (delta 0,0) |
| Ouroboros VRAM pura maxima (headless/iGPU) | 152K | 4.425 | 3.719 | 194,8 | 1.032,3 | 138,3 | 429,6 | 0,036354 (delta 0,0) |
| Ouroboros produccion (`--kv int8 --kv-resident auto`) | 262K | 4.409 | 3.704 | 192,3 | 1.001,8 | 136,5 | 421,8 | 0,036354 (delta 0,0) |

Notas de calidad: el gate oficial `basalt-quality-v2` (20.894 filas de asistente) reporta KLD medio 0,036354, Top-1 94,26 % y ratio de perplejidad 1,041483, con delta 0,000000 frente a `--spec 0`. La evaluacion completa de Terminal-Bench 2.1 (88 tareas, protocolo OpenEvals, agente Pi, `xhigh`, 262K) esta en curso y la tabla de evidencia se publicara en el repositorio de receta del autor. No se han reportado resultados de benchmarks academicos clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete completo ocupa 16,4 GB en disco; en ejecucion requiere una GPU de 16 GB con configuracion `--kv int8`. La ventana de contexto alcanzable depende de la VRAM libre: 72K con escritorio activo, 152K en VRAM pura con pantalla en iGPU o sin sheads, y 262K con `--kv-resident auto` (realiza commits automaticos de KV cache a RAM del host).
- GPU recomendadas: RTX 5080, RTX 5070 Ti y RTX 5060 Ti (Blackwell, 16 GB) segun el autor. Los datos citados se obtuvieron en una RTX 5080 a 360 W.
- GPUs consumer: si cabe en cualquier GPU con al menos 16 GB de VRAM si el controlador de la pipeline lo soporta; no se mencionan pruebas en RTX 4090 (24 GB) ni otras generaciones.
- Despliegue: unicamente mediante el motor Basalt (v0.11.0+ con el parche de Ouroboros en `ouroborosofficial/basalt`, rama `museglimmer-stq-16gb`). No se indica soporte en vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es especifico del motor.
- Latencia y throughput: prefill de 4.360-4.425 tok/s a 16K y 3.680-3.719 tok/s a 64K; decodificacion entre 192 y 1.032 tok/s segun modo (conversacional, estructurado o prosa) y contexto. El selector DFlash acelera su carga de 442,8 us a 45,5 us.
- Requisitos adicionales: para procesar video se requieren DLLs compartidas de FFmpeg 9.x; la carga del drafter NVFP-Dual se realiza en tiempo de carga con `BASALT_MUSEGLIMMER_DFLASH_QUANT=nvfp25_mix` y el grafo CUDA del drafter se activa con `BASALT_MUSEGLIMMER_DFLASH_GRAPH=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (tok/s, hardware) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-STQ-NVFP-Dual-16GB (este) | 30B densos | 72K-262K | 194-1.032 (RTX 5080 16 GB) | Apache-2.0 | Hugging Face, motor Basalt |
| Muse-Glimmer-1.5-30B-STQ-Basalt (target pack) | 30B densos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 30B densos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Ora (OpenEvals #1 <= 16 GB, llama.cpp) | no disponible | 262K | 43,6 | no disponible | llama.cpp |
| Basalt Comm. #1 24 GB (NVFP4) | no disponible | 64K | 422,5 ponderado (RTX 5090 Laptop) | no disponible | motor Basalt |

Este paquete se diferencia de las alternativas comparables en que mantiene la calidad del target pack (KLD 0,03635, Top-1 94,26 %) mientras multiplica la velocidad de decodificacion respecto a la opcion cuantizada en llama.cpp citada por OpenEvals (43,6 tok/s) y amplia el contexto utilizable en 16 GB (262K frente a 64K-72K en los setups de referencia).

## Limitaciones y advertencias

- Alucinacion: el modelo base puede alucinar; los benchmarks disponibles solo miden fidelidad de cuantizacion y tareas concretas (revision de codigo, recuperacion en contexto, JSON estricto), no tasas de alucinacion generales.
- Sesgos: no se documentan sesgos ni evaluaciones de seguridad en la informacion disponible.
- Idiomas: solo se indica "en" y "multilingual" sin lista concreta de idiomas; la calidad en idiomas distintos del ingles no esta cuantificada.
- Contexto: los 262K dependen de `--kv-resident auto`, que implica commits a RAM del host y no es puramente VRAM; en VRAM pura el limite practico es de 72K-152K segun la configuracion de pantalla.
- Compatibilidad de motor: el formato `.basalt` y los parches de Ouroboros exigen Basalt v0.11.0+ con la rama `museglimmer-stq-16gb`; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Hardware: las cifras de rendimiento se obtuvieron exclusivamente en RTX 5080 16 GB; se desconoce el comportamiento en otras GPUs y no hay datos de latencia en configuraciones multi-GPU.
- Licencia: Apache-2.0 permite uso comercial, pero las condiciones de redistribucion del target pack y del drafter cuantizado deben verificarse en los repositorios upstream.
- Evaluacion incompleta: Terminal-Bench 2.1 esta en curso y sus resultados no estan publicados en la informacion disponible.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, creado el 2026-12-28; la madurez de la verificacion comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/ouroborosofficial/Muse-Glimmer-1.5-30B-STQ-NVFP-Dual-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Target pack STQ-Basalt: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Rama de Ouroboros en Basalt: https://github.com/ouroborosofficial/basalt/pull/1
- Receta de ingenieria 16 GB: https://github.com/ouroborosofficial/muse-glimmer-30b-16gb-recipe
