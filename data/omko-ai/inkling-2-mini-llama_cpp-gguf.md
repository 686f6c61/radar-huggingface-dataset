# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen

Inkling-2-Mini es un modelo de razonamiento de 26.070.385.152 parametros (aproximadamente 26B) desarrollado por Thinking Machines Lab, con capacidad de entrada de texto e imagen. Esta ficha documenta la version cuantizada publicada por omko-ai en formato GGUF para ejecucion en llama.cpp, orientada a reducir los requisitos de memoria manteniendo la mayor parte de la precision del modelo original.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de razonamiento de 26B en hardware de consumo y en GPUs de gama media mediante cuantizaciones agresivas de 2 y 3 bits. El autor reporta que su build IQ2_XXS de 10,1 GB conserva un 83,5% de la precision del modelo original (que alcanza un 86,9% en la misma metrica agregada de seis benchmarks), mientras que la cuantizacion Q3_K_M de 14,5 GB alcanza un 85,2%.

El modelo original soporta una ventana de contexto de 1.048.576 tokens y esta pensado para tareas de razonamiento complejo, matematicas, codigo y comprension de imagenes. Esta version GGUF incluye el codificador de imagen (mmproj) en Q8_0, por lo que llama-server puede aceptar entradas multimodales. La licencia es la Omko Open Model License (OOML) v1.0, derivada del modelo base de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (maximo del modelo; las recetas recomiendan `-c 65536`) |
| Tipos de cuantizacion | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); mmproj Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (Omko Open Model License) v1.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, uso de MoE, composicion del dataset o fases de alineacion como RLHF o DPO). Se sabe que Inkling-2-Mini es un modelo de razonamiento de 26B parametros con entrada multimodal de texto e imagen, y que su ventana de contexto maxima es de 1.048.576 tokens. El modelo base es `thinkingmachines/Inkling-2-Mini`, publicado por Thinking Machines Lab.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion de omko-ai, que emplea imatrix (matrices de importancia) para optimizar los pesos en 2 y 3 bits. El autor reporta que sus builds superan a alternativas equivalentes en tamano: su IQ2_XXS (10,1 GB) alcanza un 83,5% de precision frente al 81,4% de bartowski IQ2_XXS (10,3 GB) y el 76,4% de AtomicChat AD-IQ2_XXS (10,4 GB); su Q3_K_M (14,5 GB) alcanza un 85,2% frente al 82,8% de bartowski Q3_K_M (14,5 GB). La precision se mide como media de seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (el modelo base se describe como reasoning model).
- Razonamiento matematico de competicion (AIME, HMMT) y cientifico (GPQA Diamond).
- Generacion y evaluacion de codigo (LiveCodeBench v6).
- Entrada de imagen: el repo incluye el codificador `mmproj-Inkling-2-Mini-Q8_0.gguf`, por lo que `llama-server` acepta imagenes.
- Comprension de graficos y documentos visuales (ChartQA 81,0% con IQ2_XXS; MMMU-Pro 66,0%).
- Conversacion multi-turno con contexto muy largo (hasta 1.048.576 tokens en el modelo original).
- API compatible con OpenAI mediante `llama-server`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo rinde en AIME, HMMT y GPQA Diamond, por lo que puede emplearse como asistente de resolucion de problemas paso a paso en entornos educativos o de investigacion, con la ventaja de ejecutarse en local.
- Generacion y revision de codigo en local: con LiveCodeBench v6 como referencia y un build de 10,1 GB, puede integrarse en flujos de trabajo de desarrollo que requieran privacidad total de datos, sin depender de APIs externas.
- Analisis de documentos con graficos: gracias al codificador de imagen incluido (ChartQA 81,0%), permite extraer y razonar sobre tablas, graficos y capturas en pipelines de analisis documental.
- Asistente conversacional de contexto largo: la ventana de hasta 1.048.576 tokens permite procesar conversaciones o documentos extensos; en la practica se recomienda `-c 65536` para controlar el consumo de memoria.
- Despliegue en hardware de consumo: el build Q2_K de 9,1 GB cabe en GPUs con 12 GB de VRAM y en equipos Apple Silicon de 16 GB o mas, lo que habilita prototipado y uso personal de un modelo de razonamiento de 26B.
- Servicio de inferencia autoalojado: con `llama-server` se expone una API compatible con OpenAI, util para equipos que quieran integrar un modelo de razonamiento en sus aplicaciones internas sin costes por token.
- Evaluacion comparativa de cuantizaciones: el repo publica tablas de precision y velocidad por build, lo que facilita elegir el compromiso tamano/precision adecuado para cada despliegue.

## Benchmarks y rendimiento

Precision media agregada sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT Feb 2025, HMMT Feb 2026, LiveCodeBench v6):

| Build | Tamano (GB) | Precision |
|---|---:|---:|
| AtomicChat AD-IQ2_M | 8,7 | 72,7% |
| Omko Q2_K | 9,1 | 77,5% |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7% |
| Omko IQ2_XXS | 10,1 | 83,5% |
| bartowski IQ2_XXS | 10,3 | 81,4% |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4% |
| ISTA IQ3_XXS | 10,6 | 81,4% |
| Omko Q3_K_M | 14,5 | 85,2% |
| bartowski Q3_K_M | 14,5 | 82,8% |
| Modelo original | 20,2 | 86,9% |

Rendimiento multimodal con Omko IQ2_XXS:

| Benchmark | Omko IQ2_XXS | Modelo original |
|---|---:|---:|
| MMMU-Pro | 66,0% | 70,0% |
| ChartQA | 81,0% | 84,0% |

Velocidad de generacion (tokens/s) en llama.cpp, al inicio del chat y con 8.192 tokens de contexto:

| Maquina | Omko IQ2_XXS | Omko Q2_K |
|---|---:|---:|
| Mac mini, Apple M5 Pro 48 GB (Metal) | 39,6 / 36,4 | 37,9 / 34,9 |
| NVIDIA H200 (CUDA) | 78,8 | – |
| Intel Arc B390, Panther Lake (Vulkan) | – | 12,8 |

Memoria a 32.768 tokens de contexto con cache KV de 8 bits (medida en Mac): Omko IQ2_XXS 11,1 GB; Omko Q2_K 10,1 GB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,1 GB para IQ2_XXS, 9,1 GB para Q2_K y 14,5 GB para Q3_K_M (tamano del archivo; la memoria real a 32K de contexto con KV cache de 8 bits es de 11,1 GB y 10,1 GB respectivamente).
- GPU recomendadas: NVIDIA H200 (78,8 tok/s con IQ2_XXS), GPUs NVIDIA con CUDA 13.5, Apple Silicon (M5 Pro reportado a 39,6 tok/s), Intel Arc B390 con Vulkan (12,8 tok/s con Q2_K).
- Cabe en GPU de consumo: si, el build Q2_K (9,1 GB) cabe en GPUs de 12 GB de VRAM; el IQ2_XXS (10,1 GB) requiere 12 GB o mas; el Q3_K_M (14,5 GB) requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp build b12672 o superior (`llama-cli`, `llama-server`, `llama-bench`); el autor menciona tambien un runtime propio `omko-run` para el repo PTL-OV orientado a Intel Panther Lake.
- Parametros de ejecucion recomendados: `-ngl 99 -c 65536 -ub 64 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`.
- Latencia y throughput: ver tabla de velocidad; el autor advierte que sin `-c 65536` llama.cpp dimensiona el contexto para el maximo de 1.048.576 tokens, lo que dispara el consumo de memoria.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Precision agregada | Licencia | Formato |
|---|---|---|---|---|---|
| Omko IQ2_XXS (esta ficha) | 26B | 1.048.576 | 83,5% | OOML | GGUF |
| Omko Q3_K_M | 26B | 1.048.576 | 85,2% | OOML | GGUF |
| bartowski IQ2_XXS | 26B | 1.048.576 | 81,4% | OOML | GGUF |
| bartowski Q3_K_M | 26B | 1.048.576 | 82,8% | OOML | GGUF |
| Unsloth UD-Q2_K_XL | 26B | 1.048.576 | 75,7% | OOML | GGUF |
| AtomicChat AD-IQ2_XXS | 26B | 1.048.576 | 76,4% | OOML | GGUF |
| Modelo original (Thinking Machines) | 26B | 1.048.576 | 86,9% | OOML | safetensors |

La comparativa se limita a builds del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros desarrolladores con los que contrastar.

## Limitaciones y advertencias

- La cuantizacion a 2 y 3 bits degrada la precision: el IQ2_XXS pierde 3,4 puntos porcentuales frente al original (83,5% vs 86,9%) y el Q3_K_M pierde 1,7 puntos (85,2% vs 86,9%).
- La capacidad multimodal tambien se resiente: MMMU-Pro baja de 70,0% a 66,0% y ChartQA de 84,0% a 81,0% con IQ2_XXS.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es esperable en modelos de razonamiento y puede agravarse con cuantizaciones agresivas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano.
- Licencia OOML v1.0: es una licencia "other" (no estandar); es necesario revisar el archivo LICENSE antes de uso comercial, ya que las condiciones concretas no se detallan en la informacion disponible.
- Requiere llama.cpp build b12672 o superior; builds anteriores pueden no cargar el modelo.
- Sin `-c 65536` el consumo de memoria se dispara porque llama.cpp dimensiona el contexto para 1.048.576 tokens.
- Soporte de tool calling y de agentes: no confirmado en la informacion proporcionada.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para Intel Panther Lake con runtime omko-run: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12723: https://github.com/ggml-org/llama.cpp/releases/tag/b12723
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines
