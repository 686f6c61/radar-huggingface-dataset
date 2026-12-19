# Tdamre/Ternary-Bonsai-3.1-95B-A7B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-3.1-95B-A7B-Uncensored-GGUF es una cuantización ternaria personalizada de tipo GGUF del modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un transformer MoE de 95.192.439.439 parámetros totales con aproximadamente 6,7B activos. Lo publica el usuario Tdamre y su objetivo explícito es meter un modelo de 95B en una única GPU RTX 4090 de 24 GB, algo imposible con cuantizaciones estándar como IQ2_XXS (28,95 GB).

La aproximación técnica combina cuantización ternaria PTQ1_0 (1,75 bits por peso, grupo 128) para los 56 tensores de expertos MoE enrutados, junto con un backbone no-experto en Q6_K/Q8_0 y embeddings/expertos compartidos en Q5_K/Q6_K. El autor reporta 40/40 capas en GPU, estado recurrente GDP de 54,2 MiB a 128K de contexto, 116,8 t/s de generación y 2.120,8 t/s de prefill en una RTX 4090.

Importante: la propia model card indica que esta versión 3.1 está reemplazada por Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF, que corrige defectos de cuantización y bucles, con menor huella y mejoras de 68,1% a 79,9% en la suite prime-envs. Para nuevos despliegues se recomienda evaluar la 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 32 capas de atención lineal GDP Householder-3 + 8 capas de atención dispersa DSA, con 28 bloques MoE en el tronco y 512 expertos enrutados por bloque |
| Parametros totales | 95.192.439.439 (~95,19B) |
| Parametros activos | ~6,7B (top-k = 10 expertos enrutados por token) |
| Longitud de contexto | 128K (131.072 tokens, con estado recurrente GDP O(1) de 54,2 MiB) |
| Tipos de cuantizacion | Ternaria PTQ1_0 (1,75 bpw, grupo 128) para expertos MoE enrutados; backbone no-experto en Q6_K o Q8_0; embeddings y expertos compartidos en Q5_K o Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: PTQ1_0-RTX4090-Q6_K (22,06 GiB) y PTQ1_0-Q8_0 (22,94 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue un diseño MoE híbrido derivado de Mistral 5 Nano: 95,19B de parámetros totales con ~6,7B activos, 512 expertos enrutados repartidos en 28 bloques MoE del tronco, 32 capas de atención lineal GDP Householder-3 y 8 capas de atención dispersa DSA con n_kv_heads = 1. Esta combinación de atención lineal y dispersa es lo que permite mantener un estado recurrente de tamaño constante (54,2 MiB) incluso a 128K de contexto.

El proceso de cuantización de esta versión 3.1, según la model card, consta de tres etapas: (1) captura exacta de activaciones en C++ con llama-dump-moe sobre 65.536 tokens intercalados de cuatro dominios (prosa, tool-calling, código Python y matemáticas GSM8K), verificando el dequantizador MXFP4 de PyTorch con cos = 0,999984 frente a llama.cpp; (2) plegado de rotaciones Hadamard firmadas de bloque 256 (SpinQuant-Lite, H_256, mejor de 32) almacenadas en metadatos GGUF prism.hadamard.*; y (3) GPTQ ternario con Hessian por experto en lotes de 32 expertos más STE estratificado por chunks de 200 pasos. Los 28/28 bloques MoE del tronco alcanzaron cos de validación entre 0,9735 y 0,9942, con reducciones de MSE de -2,8% a -59,8%. Los pesos se empaquetan byte a byte igual que la referencia quantize_row_ptq1_0_ref de libggml-cpu.so (max_diff = 0). Ambas exportaciones son trunk-only (--no-mtp).

## Capacidades

- Generación de texto conversacional en cuatro dominios evaluados: prosa general, tool-calling, código Python y matemáticas de competición.
- Razonamiento matemático de nivel L1-L5 (evaluado con math-verify sobre MATH-500).
- Generación de código Python con evaluación pass@1 en HumanEval.
- Conocimiento STEM y multidisciplinar (evaluado en MMLU-Pro, 10 disciplinas, 10 opciones).
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval, variantes strict/loose/inst-strict).
- Tool calling y function calling, según los dominios de captura de activaciones.
- Capacidad de razonamiento multi-paso con presupuesto de razonamiento configurable (--reasoning-budget 2048 en las evaluaciones).
- Contexto largo de hasta 128K con estado recurrente de tamaño constante.
- Modelo "uncensored": el autor no aplica filtros de contenido, lo que implica que no hay rechazo por defecto ante peticiones sensibles.

## Casos de uso

- Inferencia local de un modelo de 95B en una única RTX 4090: el caso de uso central del proyecto. Con 22,06 GiB de pesos y 21,96 GiB de VRAM totales a 8K, cabe completo en 24 GB con 40/40 capas en GPU, algo inviable con cuantizaciones IQ2_XXS de 28,95 GB.
- Asistente de código en estación de trabajo: HumanEval pass@1 de 94,0% (47/50) sobre 50 tareas con verificadores deterministas, adecuado para autocompletado y generación de funciones Python en un entorno sin GPU de datacenter.
- Resolución de problemas matemáticos de competición: MATH-500 con 77,5% (31/40) en niveles L1-L5 y un BPB de 0,5058 (PPL 2,49), útil para asistencia de estudio o generación de soluciones paso a paso con presupuesto de razonamiento.
- Agentes con tool calling y contexto largo: la combinación de 128K de contexto con estado GDP O(1) de 54,2 MiB y tool calling permite mantener sesiones de agente largas sin crecimiento descontrolado de memoria.
- Servidor de inferencia de baja latencia en una sola GPU: 116,79 t/s en tg128 y 2.120,77 t/s en pp512 con llama-bench, suficiente para servir a varios usuarios concurrentes con llama-server.
- Evaluación de técnicas de cuantización extrema: el repo documenta el pipeline completo (captura de activaciones, Hadamard, GPTQ ternario, STE) y sirve como referencia reproducible para investigar cuantización sub-2 bits en MoE.
- Despliegue en GPUs de 32-48 GB con mayor precisión: la variante Q8_0 (22,94 GiB) con backbone Q8_0 y expertos compartidos Q6_K está pensada para RTX 5090 (32 GB), A100 o GPUs de 48 GB o más.

## Benchmarks y rendimiento

Rendimiento local en una RTX 4090 (24 GB, SM_89, CUDA 12.8) con PTQ1_0-RTX4090-Q6_K.gguf, flags -ngl 99 -fa on -ctk q8_0 -ctv q8_0:

| Metrica | Resultado |
|---|---|
| llama-bench pp512 (-fa 1) | 2.120,77 ± 160,09 t/s |
| llama-bench tg128 (-fa 1) | 116,79 ± 0,94 t/s |
| Velocidad sostenida en llama-server | 84 - 120,6 t/s |
| VRAM a 8K | 21,96 GiB (22.046 MiB modelo + 42,5 MiB KV + 54,2 MiB estado GDP + 338 MiB compute) |
| VRAM a 128K | 23,55 GiB (680 MiB KV + 54,2 MiB estado GDP + 1.330 MiB compute) |

Bits por byte (BPB) sobre 60.000 bytes UTF-8 exactos, menor es mejor:

| Dominio | Bonsai 3.1 (95B-A7B) | Bonsai 3 (35B-A3B) | Bonsai 2.5 (27B QAT) |
|---|---:|---:|---:|
| Prosa general (WikiText-2) | 0,7693 (PPL 9,32) | 0,6578 (PPL 6,74) | 0,8144 (PPL 10,62) |
| Codigo Python (HumanEval) | 0,3608 (PPL 2,01) | 0,3370 (PPL 2,10) | 0,3756 (PPL 2,28) |
| Matematicas (MATH-500) | 0,5058 (PPL 2,49) | 0,5847 (PPL 2,81) | 0,7317 (PPL 3,64) |
| STEM / conocimiento (MMLU-Pro) | 0,6115 (PPL 3,26) | 0,7992 (PPL 4,37) | 0,9207 (PPL 5,47) |

Suite prime-envs de 204 tareas (presupuesto de razonamiento 2048, max_tokens 3584, temperatura 0,0):

| Benchmark | Bonsai 3.1 (95B-A7B) | Bonsai 3 (35B-A3B) | Bonsai 2.5 (27B Dense QAT) |
|---|---:|---:|---:|
| humaneval (50 tareas, pass@1) | 94,0% (47/50) | 88,0% (44/50) | 96,0% (48/50) |
| math500 (40 tareas, L1-L5) | 77,5% (31/40) | 80,0% (32/40) | 97,5% (39/40) |
| mmlu_pro (50 tareas, 10 disciplinas) | 50,0% (25/50) | 70,0% (35/50) | 82,0% (41/50) |
| ifeval (40 tareas, strict/loose/inst-strict) | 72,5% / 75,0% / 82,3% | 77,5% / 77,5% / 82,3% | 90,0% |

Nota del autor: en mmlu_pro, cuando la generación queda por debajo de 2048 tokens, el resultado sube a 85,0% (17/20). La model card también advierte de que la versión 3.2 corrige defectos de cuantización y bucles de la 3.1, elevando la media en las 204 tareas de prime-envs de 68,1% a 79,9% (math500 90,0%, humaneval 96,0%, mmlu_pro 72,0%, 0/204 bucles) y reduciendo el BPB medio de cuatro dominios un 8,6%.

## Requisitos de hardware

- VRAM para PTQ1_0-RTX4090-Q6_K.gguf: 21,96 GiB a 8K y 23,55 GiB a 128K, con 40/40 capas en GPU.
- VRAM para PTQ1_0-Q8_0.gguf: 22,94 GiB de pesos; pensado para GPUs de 32 GB o más (RTX 5090, A100, 48 GB+).
- GPU recomendada principal: RTX 4090 de 24 GB (SM_89, CUDA 12.8), que es el objetivo de diseño.
- Cabe en consumer GPU: sí, en RTX 4090 de 24 GB con la variante Q6_K; la Q8_0 requiere RTX 5090 de 32 GB o superior. Con cuantizaciones estándar IQ2_XXS (28,95 GB) no cabe en 24 GB.
- Despliegue: llama.cpp (llama-cli, llama-server, llama-bench) con -ngl 99, -fa on, KV cache en q8_0. El repo está etiquetado como endpoints_compatible.
- Throughput medido: 2.120,77 t/s de prefill (pp512) y 116,79 t/s de generación (tg128) en RTX 4090; en servidor sostenido, 84-120,6 t/s.
- Estado recurrente GDP: 54,2 MiB constantes independientemente de la longitud de contexto, lo que evita el crecimiento de memoria por atención cuadrática.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Ternary-Bonsai-3.1-95B-A7B (este) | 95,19B totales / ~6,7B activos | 128K | no disponible | GGUF, 570 descargas, 1 like | prime-envs 68,1%; humaneval 94,0%; math500 77,5%; mmlu_pro 50,0% |
| Ternary-Bonsai-3.2-95B-A7B | 95,19B totales / ~6,7B activos | 128K | no disponible | GGUF, sucesor oficial de la 3.1 | prime-envs 79,9%; humaneval 96,0%; math500 90,0%; mmlu_pro 72,0%; 0/204 bucles |
| Bonsai 3 (35B-A3B) | 35B totales / ~3B activos | no disponible | no disponible | GGUF, versión previa de la familia | prime-envs: humaneval 88,0%, math500 80,0%, mmlu_pro 70,0%; mejor BPB en prosa y código |
| Bonsai 2.5 (27B Dense QAT) | 27B densos | no disponible | no disponible | GGUF, versión previa de la familia | prime-envs: humaneval 96,0%, math500 97,5%, mmlu_pro 82,0%; peor BPB en matemáticas y STEM |

La comparativa muestra un compromiso claro: la 95B-A7B gana en BPB de matemáticas y STEM frente a las versiones 35B y 27B, pero pierde en prosa y código, y en la suite prime-envs queda por debajo de la 27B densa y, en varias tareas, de la 35B. La 3.2 corrige esa brecha y es la versión recomendada por el propio autor.

## Limitaciones y advertencias

- Versión obsoleta: la model card indica explícitamente que la 3.1 está reemplazada por la 3.2, que corrige defectos de cuantización y bucles de generación. Usar la 3.1 en producción conlleva el riesgo de esos bucles (la 3.2 reporta 0/204).
- Licencia no disponible: no se puede verificar si el uso comercial está permitido. Es un bloqueo para cualquier despliegue comercial hasta confirmarlo con el autor del modelo base.
- Idiomas no disponibles: no hay información sobre cobertura multilingüe; la evaluación se limita a inglés en los cuatro dominios documentados.
- Modelo "uncensored": no aplica filtros de contenido, lo que traslada al operador toda la responsabilidad de moderación y cumplimiento normativo.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual ni de calibración; los resultados de MMLU-Pro (50,0% en la 3.1) sugieren un conocimiento factual limitado en esta cuantización.
- Evaluación con muestra pequeña: las métricas de prime-envs se basan en 40-50 tareas por benchmark con temperatura 0,0, por lo que la varianza es apreciable.
- Dependencia de llama.cpp: el formato ternario PTQ1_0 y los metadatos prism.hadamard.* requieren una versión de llama.cpp compatible con quantize_row_ptq1_0_ref; otras herramientas (vLLM, TGI, Ollama) no están verificadas.
- Exportaciones trunk-only: ambas variantes se publican con --no-mtp, por lo que no incluyen el módulo MTP y no se benefician de decodificación especulativa con ese mecanismo.
- Precisión ternaria: 1,75 bpw en los expertos MoE introduce pérdida de precisión medible; el BPB en prosa (0,7693) es peor que el de la 35B (0,6578).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tdamre/Ternary-Bonsai-3.1-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Sucesor recomendado (3.2): https://huggingface.co/Tdamre/Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF
- Suite de evaluación prime-envs: https://github.com/PrimeIntellect-ai/prime-envs
