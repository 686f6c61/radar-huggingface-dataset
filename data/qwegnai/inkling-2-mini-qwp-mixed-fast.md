# qwegnai/Inkling-2-Mini-QWP-Mixed-Fast

## Resumen

Inkling-2-Mini-QWP-Mixed-Fast es un paquete de pesos cuantizados en formato nativo QWP1 del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario qwegnai para su motor de inferencia Qwegn (Swift 6.2 + Metal 4, exclusivo para Apple Silicon). El modelo subyacente es un transformer con arquitectura de bucle (`inkling2_loop`): 24 capas fisicas que iteran el bloque central tres veces, dando lugar a 48 visitas efectivas de capa, con 26.390 millones de parametros totales, 128 expertos enrutados (8 por token) y una torre de vision de 23 capas. La cuantizacion emplea Spherical Hadamard Vector Quantization (SHVQ, arXiv:2611.09501) en configuraciones mixtas SHVQ4_G32 para el tronco y SHVQ2/3/4_G64 para los expertos MoE, reduciendo el trafico activo de pesos por token a 2,089 GB frente a 5,544 GB de MXFP8/NVFP4.

El paquete ocupa 10,20 GiB en disco y declara una ventana de contexto nativa de 1.048.576 tokens mediante atencion dispersa latente (LSA) con seleccion adaptativa de k entre 2K y 16K. Incluye un drafter DSpark de 317,90 millones de parametros para decodificacion especulativa. Su relevancia practica es acotada: solo carga en Qwegn v0.33.0 o superior (v0.49.0 recomendada), no es compatible con safetensors, GGUF ni MLX, y la documentacion de rendimiento procede de mediciones del propio autor en un Apple M5 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (`inkling2_loop`), MoE disperso y torre de vision |
| Parametros totales | 26.388.641.280 (26,39 B) en 1.115 tensores + 317,90 M del drafter DSpark |
| Parametros activos | 8 de 128 expertos enrutados por token (intermediate_size = 1152); no se declara el total activo exacto |
| Longitud de contexto | 1.048.576 tokens (1M) con LSA Q4 multi-cabeza; KV de DSpark limitado a 16K |
| Tipos de cuantizacion | SHVQ4_G32 (tronco, coda, cabeza), SHVQ2_G64 / SHVQ3_G64 / SHVQ4_G64 (MoE enrutado), BF16/F32 residuales |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 nativo de Qwegn (`model.qwp`, `dspark.qwp`, `model.qlsa`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` dispone 24 capas fisicas con 2304 dimensiones ocultas y atencion 24Q/8KV con head_dim de 128, combinando Sink+RelBias, cuatro capas de atencion completa y veinte con ventana deslizante SWA-1024. El bloque de capas 6 a 18 se ejecuta tres veces, lo que produce 48 visitas efectivas: 4 capas de tronco, 12x3 de bucle y 4 de coda. Incorpora AttnRes-6, SConv-4, 128 expertos enrutados con 8 activos por token, una torre de vision de 23 capas y 1024 dimensiones, y un vocabulario BPE con `ignore_merges` de 201.024 entradas (200.058 sin relleno). El drafter DSpark es un MTP Markov/Tree de tres capas.

La cuantizacion SHVQ aplica transformadas de Hadamard esfericas antes de la cuantizacion vectorial, con grupos de 32 o 64 pesos segun el modulo. El paquete declara 2,089 GB/token de trafico activo de pesos, una reduccion de 2,65x respecto a MXFP8/NVFP4 (5,544 GB/token). La atencion dispersa latente (LSA) usa seleccion Q4 multi-cabeza con presupuesto k adaptativo de 2K a 16K. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento de multiples pasos y contexto largo, con recuperacion multi-hop declarada al 100% (3/3, 12/12) entre 8K y 1M tokens en modo LSA y denso.
- Generacion de codigo: la model card reporta 9/10 en Code-10, 75/100 en Code-100 (44/50 HumanEval, 31/50 MBPP) y 76,8%/73,8% en EvalPlus HumanEval.
- Procesamiento de imagenes mediante la torre de vision de 23 capas y 1024 dimensiones.
- Decodificacion especulativa con DSpark (profundidad d=3 y DFlash 2 con d=7) y enrutado MoE especulativo opcional (`--moe-spec-budget`).
- Compatibilidad declarada con la API completa del motor Qwegn: 292/292 pruebas de conformidad (211/211 en v0.49.0) y 8/8 en pruebas agenticas v0.6.18.
- Soporte multilingue: no disponible, la model card no declara idiomas concretos.

## Casos de uso

- Analisis de documentos extensos en local: el contexto de 1M tokens permite cargar manuales, expedientes o repositorios completos en una sola pasada; la model card reporta 2.016,5 tok/s de prefill y 33,92 tok/s de decodificacion con 1M lleno en modo q4.
- Asistente de codigo interactivo en terminal: el modo CLI `code` alcanza 84,8 tok/s de decodificacion con verificacion greedy exacta por SHA-256, adecuado para completar funciones y revisar parches sobre el arbol de trabajo.
- Servidor HTTP conversacional con batching: `QWServer` soporta olas de peticiones concurrentes (B=4) con 100,56 tok/s agregados, util para prototipos de atencion al cliente o asistentes internos en equipos con Mac de memoria unificada grande.
- Procesamiento de imagenes con pregunta en lenguaje natural: la torre de vision de 23 capas permite extraer informacion de capturas, diagramas o documentos escaneados y responder sobre ellos en el mismo turno.
- Recuperacion en contexto largo para analisis legal o tecnico: la recuperacion multi-hop verificada hasta 512K con DSpark d=3 sin perdida permite localizar datos distribuidos en corpus muy extensos.
- Evaluacion de cuantizacion e investigacion en inferencia: al ser un paquete SHVQ con metricas de KL y Top-1 declaradas, sirve para comparar fidelidad frente al paquete `QWP-Mixed` en BF16/NVFP4 (0,013170 de KL medio, 97,92% Top-1).
- Agentes con llamadas a herramientas en local: la conformidad agentica declarada (8/8) y el soporte de API completa permiten ejecutar bucles de razonamiento con herramientas sobre hardware Apple sin salida a la nube.

## Benchmarks y rendimiento

Mediciones declaradas por el autor en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC), con `--kv-mode q4 --temperature 0 --no-profile`:

| Metrica | Resultado |
|---|---|
| Prefill NAX 2K / 8K / 16K / 32K / 128K | 3.507,4 / 3.637,9 / 3.430,3 / 3.217,9 / 3.200,0 tok/s |
| Decodificacion DFlash 2 predictiva (d=7, rho=0,55) | 154,9 tok/s (7,68 tok/paso); 187,4 tok/s en arbol ES |
| Decodificacion DSpark d=3 (code256 / 2K / adapt_d3) | 76,38 / 60,34 / 99,89 tok/s |
| MoE-Spec opt-in (`--moe-spec-budget 12`) | 86,18 tok/s (code256, +12,67%); 96,55 tok/s (16K) |
| Batching concurrente B=3 / B=4 | 77,36 / 100,56 tok/s |
| Contexto lleno LSA 8K / 256K / 512K / 1M (q4) | 3.164,8 / 2.338,6 / no disponible / 2.016,5 tok/s prefill; 55,73 / 43,40 / 59,33 / 33,92 tok/s decode |
| Recuperacion multi-hop | 3/3 (12/12), 100%, entre 8K y 1M |
| Code-10 / Code-100 | 9/10 / 75/100 (44/50 HumanEval, 31/50 MBPP) |
| EvalPlus HumanEval / MBPP | 76,8% / 84,4% (y 73,8% / 71,4% con prefijo "+") |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa 10,20 GiB en disco; la model card declara 11,10 GiB planificados a 8K y 21,77 GiB de RSS con 1M lleno, con cero asignaciones en regimen estable.
- GPU: exclusivamente Apple Silicon con Metal 4 (Qwegn v0.33.0+, v0.49.0 recomendada). No hay soporte para GPU NVIDIA ni AMD en este formato.
- Equipo de referencia: Apple M5 Max con 128 GB de memoria unificada; la residencia del 100% se declara para 128 GB. No se documenta el comportamiento en Mac de 16, 24 o 32 GB.
- Despliegue: solo el motor Qwegn (CLI y `QWServer`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado que QWP1 es un contenedor propietario.
- Latencia: 49 ms en cache de prefijo caliente por repeticion exacta (10x frente a 490 ms en frio); 29,0 ms de p50 en contexto lleno de 1M.
- Throughput: entre 60 y 187 tok/s en decodificacion segun modo y profundidad especulativa; prefill de hasta 3.637,9 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWP-Mixed-Fast | 26,39 B (MoE, 8/128 activos) | 1M | QWP1 (SHVQ mixto) | Apache 2.0 | 10,20 GiB; 2,65x menos trafico activo |
| Inkling-2-Mini-QWP-Mixed | 26,39 B | 1M | QWP1 (SHVQ4_G32 + NVFP4) | Apache 2.0 | 15,15 GiB; 0,013170 KL medio, 97,92% Top-1, 13/13 HumanEval |
| Inkling-2-Mini-MLX-4-8bit | no disponible | no disponible | MLX | no disponible | 12/12 en recuperacion entre 256K y 1M |
| thinkingmachines/Inkling-2-Mini | 26,39 B | no disponible | no disponible | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Dependencia total del motor Qwegn: el formato QWP1 no se puede cargar en safetensors, GGUF ni MLX, lo que impide usar vLLM, llama.cpp, Ollama o TGI y limita el despliegue a Mac con Metal 4.
- Rendimiento no verificado de forma independiente: todas las cifras proceden de mediciones del autor en un unico equipo (M5 Max de 128 GB); no hay replicas de terceros.
- Licencia Apache 2.0 en el paquete, pero el modelo base declara "no disponible" en su licencia dentro de la informacion disponible; conviene verificar la licencia de `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- Idiomas no declarados: no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Cuantizacion agresiva en expertos MoE (SHVQ2_G64/SHVQ3_G64): la model card reconoce una perdida de fidelidad frente al paquete `QWP-Mixed` (0,013170 de KL medio, 97,92% Top-1) y recomienda ese paquete cuando se requiere maxima fidelidad.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de factualidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Contexto de 1M con LSA adaptativo: la seleccion k entre 2K y 16K puede degradar la recuperacion en dominios no representados en los datos de entrenamiento; la recuperacion multi-hop solo se verifico con 3 consultas por rango.
- DSpark limita su KV a 16K, por lo que la decodificacion especulativa profunda no cubre contextos muy largos.
- Repositorio con 48 descargas y 0 likes: ecosistema practicamente inexistente, sin soporte comunitario ni issues documentados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed-Fast
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete de mayor fidelidad: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Paper SHVQ: arXiv:2611.09501
- Revision del modelo base: ed40e7da625f594fc9c4990f5f66be24873c22d7
