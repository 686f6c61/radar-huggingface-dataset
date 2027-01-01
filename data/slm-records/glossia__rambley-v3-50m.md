# SLM-Records/glossia__Rambley-V3-50M

## Resumen
Rambley-V3-50M es un modelo de lenguaje de ~50 millones de parametros (49,7 M segun los metadatos del Hub) desarrollado por SLM-Records (glossia), un proyecto centrado en modelos pequenos entrenados desde cero. Se trata de un modelo base de pretraining puro, no ajustado con instrucciones, entrenado sobre una mezcla de aproximadamente 36.000 millones de tokens que combina web filtrada, matematicas y datos de elicitacion de aprendizaje en contexto. Destaca por ser un banco de pruebas de tecnicas de arquitectura recientes (Virtual Head Attention, gated attention por cabeza, attention sinks aprendidos, HoPE, hyperconnections e Hyperball/Muon) aplicadas a una escala muy pequena.

El contexto nativo es de 2048 tokens y el entrenamiento se realizo en BF16. El autor indica que no tiene constancia de datos sinteticos generados por LLM en el corpus final, salvo posible contaminacion heredada de las fuentes. El modelo no esta orientado a produccion: sus resultados en benchmarks de sentido comun (ARC, HellaSwag, PIQA) estan proximos a lo aleatorio o ligeramente por encima, y su rendimiento en contexto largo cae drasticamente al alejarse de la ventana nativa.

Su relevancia es fundamentalmente investigadora: sirve como referencia reproducible de arquitectura y como experimento de entrenamiento a escala SLM con infraestructura y recetas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SWA:SWA:GQA, Virtual Head Attention, headwise gated attention, attention sinks aprendidos, HoPE, identity hyperconnections, SwiGLU y patch-level pretraining parcial |
| Parametros totales | 49.718.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos; ventana deslizante de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de ~50 M de parametros con MLP SwiGLU y un patron de atencion SWA:SWA:GQA (dos capas de ventana deslizante y una de query agrupada, con la ultima capa forzada a GQA) y tamano de ventana deslizante de 128 tokens. Sobre esa base introduce varias modificaciones: Virtual Head Attention con 16 cabezas de query "falsas" y 8 fisicas (Ding et al., 2026), gated attention aplicada por cabeza en lugar de por elemento (Qiu et al., 2025), attention sinks aprendidos en cada cabeza, embeddings posicionales HoPE en las capas SWA y GQA (Chen et al., 2024) e identity hyperconnections. El entrenamiento se realizo nativamente en BF16 (se descarto FP8 por sobrecarga de velocidad) y el 60 % del presupuesto de tokens uso pretraining a nivel de patch (Shao et al., 2025; Peng et al., 2026).

Los optimizadores son Muon con lr 0.02 y restriccion de norma Hyperball para matrices, y AdamW con lr 0.002 sin weight decay para embeddings, vectores y normas, con scheduler AIR. El corpus suma ~36.000 millones de tokens procedentes de HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, common-pile/youtube_filtered, OpenBMB/UltraData-Math, gvlassis/ClimbMix (solo los clusters 2, 6, 12 y 15, excluyendo el de matematicas y la mayor parte de STEM), IFM/TxT360-v2 y glossia/picl-text. No se documenta RLHF ni DPO: es un modelo exclusivamente pre-entrenado.

## Capacidades
- Generacion de texto autoregresiva en modo continuacion, sin formato de chat ni plantilla de instrucciones.
- Razonamiento basico de sentido comun y resolucion de tareas de eleccion multiple en formato zero-shot (resultados proximos al azar).
- Aprendizaje en contexto (in-context learning) para tareas simples, potenciado por los datos de elicitacion de glossia/picl-text.
- Capacidad matematica limitada: el cluster matematico de ClimbMix se excluyo explicitamente, aunque se incluyo UltraData-Math.
- Soporte de contexto extendido solo dentro de la ventana nativa de 2048 tokens; el rendimiento se degrada de forma acusada por encima de 2k.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision ni audio.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso
- Investigacion de arquitecturas SLM: reproducir y comparar variantes (VHA frente a MHA clasica, gated attention por cabeza, attention sinks) con un coste de entrenamiento bajo y receta abierta en el repositorio lobotomy.
- Pruebas de ablacion de optimizadores: validar Muon con Hyperball y el scheduler AIR en matrices pequenas frente a AdamW puro antes de escalar a modelos mayores.
- Validacion de tecnicas de posicionamiento y longitud de contexto: medir el efecto de HoPE y del patron SWA:SWA:GQA en tareas de recuperacion de informacion dentro de 0-2k tokens.
- Prototipado de pipelines de evaluacion: usar el modelo como sujeto de test en harness de lm-evaluation-harness con tareas ARC, HellaSwag y PIQA a coste casi nulo.
- Docencia y divulgacion: explicar el ciclo completo de pretraining (tokenizacion, mezcla de datos, optimizadores, evaluacion) con un modelo de 50 M que cabe en una sola GPU de gama media.
- Generacion de texto exploratoria y continuacion de articulos tecnicos en dominios academicos (libretexts, dclm-edu), siempre con revision humana, dado el bajo rendimiento en tareas de sentido comun.
- Benchmarking de motores de inferencia: comparar throughput y latencia de vLLM, llama.cpp o TGI en cargas ligeras con un modelo que requiere codigo personalizado.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot, filtro none):

| Tarea | Metrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0.2116 | ±0.0119 |
| arc_challenge | acc_norm | 0.2423 | ±0.0125 |
| arc_easy | acc | 0.4949 | ±0.0103 |
| arc_easy | acc_norm | 0.4436 | ±0.0102 |
| hellaswag | acc | 0.3021 | ±0.0046 |
| hellaswag | acc_norm | 0.3359 | ±0.0047 |
| piqa | acc | 0.6496 | ±0.0111 |
| piqa | acc_norm | 0.6366 | ±0.0112 |

Contexto largo (babilong_longctx, 2-shot, acc):

| Escenario | Global | qa1 | qa2 | qa3 | qa4 | qa5 |
|---|---|---|---|---|---|---|
| 0k | 0.4864 | 0.4150 | 0.3153 | 0.1582 | 0.8929 | 0.6507 |
| 2k | 0.1235 | 0.0620 | 0.0871 | 0.1854 | 0.0641 | 0.2192 |
| 8k | 0.0258 | 0.0100 | 0.0320 | 0.0410 | 0.0150 | 0.0310 |

Evaluacion adicional del autor (exportable HF, 49.718.600 parametros): precision de continuacion raw del 36,50 % y precision normalizada por longitud del 36,40 %.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 0,1 GB de pesos (99,4 MB) mas activaciones y cache KV; holgadamente por debajo de 1 GB para secuencias de hasta 2048 tokens.
- VRAM estimada en INT8/INT4: no disponible (no se han publicado cuantizaciones oficiales); en la practica cabria en decenas de MB.
- GPU recomendadas: cualquier GPU moderna sirve; es un modelo util para validacion en CPU o en GPUs consumer de gama baja.
- Cabe en cualquier GPU consumer, incluida una NVIDIA RTX 3090, RTX 4090, una RTX 3060 de 12 GB o incluso GPUs integradas, y tambien en Apple Silicon via llama.cpp si se generase la cuantizacion.
- Opciones de despliegue: transformers con trust_remote_code (requiere rambley_v2 por ser custom_code); vLLM, llama.cpp, Ollama y TGI no tienen soporte oficial documentado para esta arquitectura personalizada y requeririan portar las capas.
- Latencia y throughput: no disponibles; por escala, la inferencia sera sub-milisegundo por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V3-50M | 49,7 M | 2048 | CC-BY-SA-4.0 | Arquitectura experimental, base de pretraining, ARC easy acc_norm 0,4436, HellaSwag 0,3359 |
| SmolLM2-135M | 135 M | 2048 | Apache-2.0 | Casi triple de parametros, ampliamente usado como SLM de referencia; benchmarks muy superiores |
| Qwen2.5-0.5B | 0,49 B | 32k | Apache-2.0 | Diez veces mayor, instruido, contexto 16 veces mayor |
| Pythia-70M | 70 M | 2048 | Apache-2.0 | Base clasica de investigacion, sin las innovaciones de atencion de Rambley |

No se han publicado comparaciones directas del autor frente a estos modelos; la tabla resume parametros y licencias, no resultados experimentales conjuntos.

## Limitaciones y advertencias
- Calidad muy baja en tareas de comprension: ARC easy (acc_norm 0,4436) y HellaSwag (0,3359) estan cerca de la linea base aleatoria; el propio autor expresa insatisfaccion con el resultado.
- Degradacion severa en contexto largo: con babilong entre 2k y 8k tokens la precision global cae del 48,64 % al 2,58 %, practicamente ruido.
- Sesgos: al entrenarse sobre web filtrada y obras academicas, hereda los sesgos de esas fuentes; no hay evaluacion de sesgos ni de toxicidad publicada.
- Alucinacion: al ser un modelo base de 50 M sin alineamiento, la generacion libre produce texto incoherente o inventado con alta frecuencia.
- Idioma: no se han publicado los idiomas soportados; la mezcla de datos es mayoritariamente anglosajona (dclm-edu, libretexts, youtube).
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos cerrados.
- Requiere codigo personalizado (trust_remote_code) y la implementacion del modelo; hay riesgo de ejecucion de codigo del autor al cargarlo.
- No es un modelo instruido: no responde a prompts conversacionales ni a system prompts sin tecnicas de few-shot.
- Exclusion de clusters matematicos y STEM en ClimbMix implica cobertura debil de razonamiento cuantitativo fuera de UltraData-Math.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V3-50M
- Codigo de pretraining (lobotomy): https://cgit.allura.moe/fizz/lobotomy
- Mezcla de datos de entrenamiento: https://code.allura.moe/fizz/lobotomy/src/commit/6353a73f483823eee6db1750e6a3b2fdb57e53f0/libs/data/lobotomy/data/mixes/rambley_16k/pretrain_v2.txt
- Discord del autor: https://discord.gg/6acXmq3yx2
- Virtual Head Attention: https://arxiv.org/abs/2610.17959v1
- Headwise gated attention: https://arxiv.org/abs/2505.06708v1
- Learned attention sinks (OpenAI): https://arxiv.org/abs/2508.10925
- Learned attention sinks (LLM-Core Xiaomi): https://arxiv.org/abs/2601.02780
- Sliding window attention: https://arxiv.org/abs/2606.15378
- HoPE positional embeddings: http://arxiv.org/abs/2410.21216v2
- Identity hyperconnections: https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining: https://arxiv.org/abs/2407.12665v3 y https://arxiv.org/abs/2605.06546
- Muon con Hyperball: https://arxiv.org/abs/2606.16899v1
- AIR LR scheduler: https://arxiv.org/abs/2610.40362
