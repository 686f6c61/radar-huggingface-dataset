# yemara/Inkling-2-Mini-hibana-w3

## Resumen

Inkling-2-Mini-hibana-w3 es una version cuantizada a 3 bits del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario yemara bajo licencia Apache 2.0. Se trata de una cuantizacion post-entrenamiento en el formato W3 del proyecto Hibana (anteriormente sharar), que comprime unicamente las matrices de los 128 expertos enrutados de las 24 capas y las proyecciones de atencion (q, k, v, gate, o), manteniendo en BF16 el resto de componentes (embedding, head, normas, router, torre de vision y tokenizador). El modelo base emplea una arquitectura MoE con transformer con bucles (looped transformer), con 26.070 millones de parametros totales.

El repositorio ocupa 10,25 GB de matrices de 3 bits, y el modelo completo tal como se sirve ocupa 12,22 GB, lo que equivale a 3,75 bits por peso sobre los 26.070 millones de parametros. La cuantizacion se realizo con GPTQ consciente de los bucles (loop-aware GPTQ) sobre 4,67 millones de tokens de calibracion y se refino con destilacion con conocimiento de cuantizacion (QAD) usando NVIDIA ModelOpt sobre 6,5 millones de tokens. Su relevancia radica en que permite servir un MoE de 26.000 millones de parametros en un unico H100 con perdidas de rendimiento muy contenidas en la mayoria de tareas, aunque con degradacion notable en razonamiento largo y dificil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer con bucles (looped transformer); 24 capas, 128 expertos enrutados por capa |
| Parametros totales | 26,07 mil millones (26.07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan truncamientos de 64K, 128K y hasta 596K tokens por muestra en MRCR v2) |
| Tipos de cuantizacion | 3 bits (formato W3 de Hibana): codebook Lloyd de 8 niveles, escalas E4M3 por grupo de 32 pesos y row_scale FP32; 3,25 bits por peso mas 32 bits por fila; activaciones E4M3 con acumulacion FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un archivo por matriz) mas manifest.json (formato 1); el resto del modelo se carga en BF16 desde el checkpoint base |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de 24 capas con 128 expertos enrutados por capa, donde las capas 6 a 17 son capas con bucles (tres pasadas con pesos compartidos). La cuantizacion W3 cubre las matrices de los expertos (w13 de forma [128·2304, 2304] y w2 de forma [128·2304, 1152]) y las proyecciones de atencion (qkvg de forma [8192, 2304] y o de forma [2304, 3072]). Los kernels multiplican pesos de 3 bits con activaciones E4M3 (por fila y por grupo de 32) y acumulan en FP32. Los expertos cuantizados se usan en todas las llamadas; las copias de atencion cuantizadas se usan en decodificacion y verificacion, mientras que el prefill mantiene los pesos BF16.

El proceso de cuantizacion tuvo tres fases. Primero se genero un dataset de calibracion con prompts de Open-PerfectBlend, UltraChat, OpenCodeInstruct, aya, Nemotron instruction following, validacion de MMLU/MMLU-Pro y LongAlign, respondidos por el propio modelo base con thinking activado y esfuerzo bajo/medio/alto en proporciones 20/30/50 por ciento; se filtraron todos los prompts que compartian una ventana de 13 palabras con HLE, LongBench v2, GPQA, MMLU-Pro test, MATH-500, GSM8K, HumanEval, MBPP, IFBench o RULER. Despues se aplico GPTQ consciente de los bucles: Hessians por experto ponderados por el peso de enrutamiento al cuadrado, acumulados sobre 4,67 millones de tokens, sumando las tres pasadas de las capas con bucles al mismo Hessian, con reduccion de los Hessians de expertos dispersos hacia el pool de la capa. Finalmente se aplico QAD con NVIDIA ModelOpt: estudiante igual al modelo de 3 bits con la numerica de los kernels, profesor igual al modelo base, con divergencia KL sobre el vocabulario en 6,5 millones de tokens de respuestas del propio modelo base (secuencias empaquetadas de 4K), entrenando los codigos latentes y las ganancias de fila de las proyecciones de atencion y las ganancias de fila de los expertos.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (esfuerzo bajo, medio, alto y xhigh).
- Razonamiento matematico avanzado: el modelo base obtiene 90,0 por ciento en AIME 2025 y 97,2 por ciento en GSM8K.
- Generacion de codigo: 87,7 por ciento en LiveCodeBench v6 completo en el modelo base.
- Razonamiento cientifico de nivel avanzado: 85,1 por ciento en GPQA-Diamond en el modelo base.
- Manejo de contextos largos: evaluado en LongBench v2 con truncamiento a 128K y en MRCR v2 con 8 agujas y ventanas de 256K a 512K tokens.
- Capacidad multimodal: el repositorio incluye una torre de vision en el checkpoint base (no cuantizada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de un MoE de 26.000 millones de parametros en una unica GPU H100: el modelo completo ocupa 12,22 GB en el formato W3, lo que permite servir el checkpoint en un solo acelerador con tensor parallelism 1 y expert parallelism 1, reduciendo costes de infraestructura frente a servir el modelo base.
- Razonamiento matematico en produccion: con 97,2 por ciento en GSM8K y 90,0 por ciento en AIME 2025 (identico al modelo base en este ultimo), es adecuado para tutoria matematica automatizada, verificacion de soluciones y generacion de problemas con solucion.
- Generacion de codigo asistida: con 83,7 por ciento en LiveCodeBench v6 completo y 67,2 por ciento en el subconjunto de febrero de 2025, puede integrarse en asistentes de programacion y revision de codigo, aunque conviene evitar problemas de dificultad alta donde la perdida es de 7,4 puntos.
- Analisis de documentos largos: el modelo mantiene 59,0 por ciento en LongBench v2 con truncamiento a 128K (frente a 59,7 por ciento del base), por lo que es util para resumen y preguntas sobre documentos extensos con perdidas minimas.
- Recuperacion de informacion en contextos muy largos: con 24,4 por ciento en MRCR v2 (8 agujas, 256K-512K), es viable para tareas de recuperacion de agujas en contextos de cientos de miles de tokens donde la precision no sea critica al punto porcentual.
- Evaluacion y benchmarking de tecnicas de cuantizacion: al publicar resultados detallados con intervalos de confianza pareados frente al modelo base, sirve como referencia reproducible para investigacion en cuantizacion de MoE y transformers con bucles.
- Despliegue con requisitos de memoria reducidos: el formato W3 reduce el peso de 26.070 millones de parametros a 3,75 bits por peso, adecuado para entornos con presupuesto de VRAM limitado donde el checkpoint base (NVFP4/MXFP8) no encaja.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en H100 mediante un port a SGLang de los kernels W3, comparando el modelo base tal como se publica (expertos NVFP4/MXFP8) con este modelo de 3 bits:

| Benchmark | Base | Este modelo | Diferencia (IC 95 por ciento pareado) |
|---|---|---|---|
| KL al modelo base, respuestas held-out (465K tokens, vocabulario completo) | — | 0,032 (acuerdo top-1 93,5 por ciento) | — |
| HLE-Diamond, presupuesto de 32K tokens (1000 preguntas) | 7,5 por ciento | 7,1 por ciento | −0,4 ± 1,8 |
| LongBench v2, corto + medio (395 preguntas, truncamiento 128K) | 59,7 por ciento | 59,0 por ciento | −0,8 (−4,6 a +3,1) |
| MRCR v2, 8 agujas, 256K-512K (236 muestras, ~596K tokens cada una, esfuerzo alto, 128K) | 28,1 por ciento | 24,4 por ciento | −3,7 (−9,8 a +2,4) |
| GPQA-Diamond (198 preguntas × 2 muestras, esfuerzo xhigh, 64K) | 85,1 por ciento | 82,6 por ciento | −2,5 (−5,4 a +0,3) |
| AIME 2025 (30 problemas × 4 muestras, esfuerzo xhigh, 64K) | 90,0 por ciento | 90,0 por ciento | ±0,0 (−3,3 a +3,3) |
| LiveCodeBench v6 (131 problemas de 2025-02, esfuerzo xhigh, 64K) | 69,5 por ciento | 67,2 por ciento | −2,3 (−9,2 a +4,6) |
| LiveCodeBench v6, todos los 1055 problemas (esfuerzo alto, 128K) | 87,7 por ciento | 83,7 por ciento | −4,0 (−5,8 a −2,2) |
| LiveCodeBench v6, problemas dificiles (350) | 71,1 por ciento | 63,7 por ciento | −7,4 (−11,7 a −3,4) |
| GSM8K, primeras 250 (sanity) | 97,2 por ciento | 97,2 por ciento | — |

Como referencia de la calidad de la cuantizacion, la misma medida de KL para ajustes mas simples es 0,091 con round-to-nearest y 0,045 con GPTQ, frente a 0,032 de este modelo con GPTQ consciente de bucles mas QAD.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,22 GB para el modelo completo tal como se sirve (10,25 GB de matrices de 3 bits mas el resto en BF16 desde el checkpoint base); el repositorio de matrices ocupa 10,2 GB.
- GPU recomendadas: H100 para las mediciones publicadas; el modelo base se sirve con expertos NVFP4/MXFP8, lo que sugiere soporte en GPUs Hopper o superiores.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de 12,22 GB permitiria en principio encajar en GPUs de 16 GB o mas, pero no se ha verificado en la documentacion.
- Opciones de despliegue: motor Hibana con kernels W3; el autor uso un port a SGLang de los kernels con `--tp 1 --ep 1 --attention-backend fa4 --page-size 128`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-hibana-w3 (este modelo) | 26,07B totales, 3,75 bits/peso | no disponible | Apache 2.0 | Hugging Face (yemara) | Cuantizacion 3 bits del base; 12,22 GB servido |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B totales | no disponible | no disponible | Hugging Face | Expertos NVFP4/MXFP8; referencia de rendimiento |
| Variante con expertos 3 bits y atencion/head FP8 | mismo tamano que este modelo | no disponible | no disponible | planificada como siguiente revision | LiveCodeBench dentro del ruido del base (−0,3, IC −1,9 a +1,2; dificiles −1,1) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Razonamiento largo y dificil degradado: en LiveCodeBench v6 completo los problemas dificiles pierden 7,4 puntos (faciles −0,9, medios −3,4). Un diagnostico a nivel de token sobre trazas de razonamiento de 20-64K tokens atribuye la mayor parte del error de largo alcance a las proyecciones de atencion cuantizadas a 3 bits; los expertos de 3 bits por si solos se mantienen cerca del modelo base.
- Dependencia de kernels especificos: el modelo no es servible con motores estandar; requiere un motor con los kernels W3 y soporte de Inkling-2-Mini (Hibana o el port a SGLang). No hay soporte documentado en llama.cpp, Ollama o TGI.
- Carga mixta: el repositorio contiene solo las matrices de 3 bits; es imprescindible cargar junto al checkpoint base thinkingmachines/Inkling-2-Mini (revision c9d0283) para obtener embedding, head, normas, router, torre de vision y tokenizador.
- Formato de pesos no estandar: los pesos usan un codebook Lloyd de 8 niveles con escalas E4M3 por grupo de 32 y row_scale FP32, con filas de w13 en orden de kernel (bloques de 16 filas up seguidas de las 16 filas gate correspondientes), distinto del orden intercalado del checkpoint base; cualquier conversion manual debe respetar ese orden.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion para este modelo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; el dataset de calibracion incluye prompts de aya, lo que sugiere cobertura multilingue, pero no se documenta la lista de idiomas.
- Restricciones de licencia: Apache 2.0 en este repositorio; la licencia del checkpoint base no se indica en la informacion disponible y debe verificarse antes de uso comercial.
- Caveat de produccion: la variante con expertos de 3 bits y atencion/head en FP8, del mismo tamano, recupera el rendimiento del base en LiveCodeBench dentro del ruido, por lo que para cargas de razonamiento intensivo conviene esperar a esa revision.

## Enlaces

- Hugging Face: https://huggingface.co/yemara/Inkling-2-Mini-hibana-w3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto Hibana (antes sharar): https://github.com/sharar-project/hibana
- Dataset de evaluacion MRCR v2: giulio98/MRCR_v2_common (8needle_in_262144_524288)
