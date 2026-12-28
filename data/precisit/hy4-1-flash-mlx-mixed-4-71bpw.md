# precisit/Hy4.1-flash-MLX-Mixed-4.71bpw

## Resumen

Hy4.1-flash-MLX-Mixed-4.71bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario precisit el 25 de diciembre de 2026. El modelo base es un MoE-MLA de 219.405.515.525 parametros con 42 capas, 512 expertos enrutados (16 activos mas 1 compartido), atencion dispersa DeepSeek en 12 capas, atencion de ventana deslizante en 30 capas, hyper-connections de 4 flujos, contexto de 1M tokens y cuatro tablas Engram de n-gramas que suman 63,36B de parametros.

La cuantizacion emplea una asignacion de bits guiada por sensibilidad (SegKGB v2.5) con precision mixta afina y MXFP8, logrando un tamano efectivo de 4,714 bits por parametro y un payload de 120,41 GiB en 25 shards. Ademas, descarga las tablas Engram a SSD NVMe (36,88 GiB) mediante streaming automatico sin consumir RAM de GPU, de modo que el modelo completo cabe en 84,34 GiB de RAM activa de Metal en un Mac con 128 GB. El objetivo es permitir la inferencia local de un checkpoint multimodal de 219B en Apple Silicon, algo inviable con la version BF16 original.

La relevancia actual reside en que demuestra que la cuantizacion sensible a capas conserva calidad en modelos MoE con tablas de memoria masivas: frente a un control uniforme de 4 bits con el mismo peso en disco, reduce el KLD medio a 16K en 3,04 veces y aumenta la coincidencia Top-1 con BF16 en 8,5 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA: 42 capas, 512 expertos enrutados (16 activos + 1 compartido), 12 capas de atencion dispersa DeepSeek y 30 de ventana deslizante, hyper-connections de 4 flujos, 4 tablas Engram de n-gramas |
| Parametros totales | 219.405.515.525 (219,4B) |
| Parametros activos | 16 expertos enrutados + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1M tokens (verificado hasta 128K en este checkpoint) |
| Tipos de cuantizacion | Precision mixta: afina y MXFP8 con anchos 8@64, 8@32, 6@64, 5@64, 4@128, 3@128, 4@64, 3@64, mxfp8@32, 3@32 y 4@32; tablas Engram en 4@32 con streaming desde SSD; 4,714 bits por parametro efectivos |
| Idiomas soportados | Ingles, chino y multilingue (segun la model card del autor) |
| Licencia | tencent-hy-license (licencia "other", enlazada en LICENSE) |
| Formato de pesos | Safetensors para MLX, 25 shards, 129.284.185.588 bytes (120,41 GiB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer MoE de 42 capas con atencion MLA (Multi-head Latent Attention) y un patron hibrido de atencion: 12 capas usan atencion dispersa DeepSeek (con proyecciones compressed_indexer) y 30 capas usan atencion de ventana deslizante. Cada capa MoE enruta cada token a 16 expertos de un total de 512, mas un experto compartido. Las hyper-connections de 4 flujos (matrices hc_pre y hc_post) sustituyen a las conexiones residuales convencionales. Cuatro capas (1, 11, 21 y 31) incorporan tablas Engram de n-gramas con 63,36B de parametros en total, disenadas para residir en memoria externa. El checkpoint incluye ademas una torre de vision `vit.*` en BF16 sin cuantizar, lo que confirma su naturaleza multimodal (texto, imagen y video).

La cuantizacion la realiza precisit mediante SegKGB v2.5, una calibracion de segundo orden KL-Fisher en BF16 completo con optimizacion minimax RDO en tres ejes (ingles, codigo y matematicas) y sin umbrales manuales. El reparto de bits sobre los 562 modulos del backbone es heterogeneo: 209 modulos en 8@64, 189 en 8@32, 56 en 6@64, 40 en 5@64, 26 en 4@128 y 19 en 3@128, entre otros. Se mantienen en BF16 embed_tokens y lm_head (708 MiB cada uno), los 36 compressed_indexer, los 41 routers MoE, las 84 matrices de hyper-connections, las normas, los buffers conv1d y lookup de Engram, y toda la torre de vision. La calibracion revelo que el 2,8% del modelo (3,22 GiB, sobre todo mla_attn con el 69,3% del error a 4 bits uniforme, moe_latent_proj con el 12,9% y shared_experts con el 5,3%) concentra el 88,2% del error total. Las tablas Engram se cuantizan de forma uniforme a 4@32 y se descargan automaticamente a SSD NVMe (36,88 GiB, 0 GiB de RAM de GPU) con gather verificado bit a bit (max_abs_diff = 0.0). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional e instructiva en ingles, chino y otros idiomas.
- Razonamiento de multiples pasos con modo de pensamiento (etiquetas think segun las etiquetas del modelo).
- Generacion y analisis de codigo, con evaluacion en HumanEval+.
- Razonamiento matematico de nivel avanzado (MATH-500 niveles 4 y 5) y cientifico (GPQA-Diamond).
- Llamada a herramientas con esquema estricto (tool calling / function calling), 12/12 en las pruebas de esquema citadas.
- Capacidades de agente y razonamiento multi-paso, apoyadas en tool calling y contexto largo.
- Entrada multimodal: imagen y video ademas de texto, mediante el pipeline image-text-to-text y la torre de vision BF16.
- Contexto largo de hasta 1M tokens, con prueba de aguja en pajar superada a 128K en este checkpoint.
- Streaming de memoria Engram desde SSD NVMe sin ocupar RAM unificada de GPU.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historiales de cientos de miles de tokens gracias a su ventana de hasta 1M tokens, manteniendo el contexto completo de la interaccion sin truncar.
- Generacion de codigo en produccion: su soporte de tool calling con esquema estricto (12/12 en las pruebas del autor) permite integrarlo en pipelines de CI/CD y asistentes de IDE que consultan APIs o ejecutan herramientas.
- Agentes autonomos de investigacion: el razonamiento multi-paso junto con tool calling y contexto largo permite descomponer tareas, llamar a busquedas o bases de datos y sintetizar resultados en una sola sesion.
- Analisis de documentos e imagenes: la torre de vision BF16 permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en local.
- Revision de codigo y analisis de repositorios: con 1M tokens de contexto puede ingerir repositorios completos o diffs extensos y emitir informes con razonamiento detallado.
- Asistencia matematica y cientifica: los resultados en MATH-500 L4-5 (88,3%) y GPQA-Diamond (83,8%) lo hacen adecuado para tutoria avanzada o pre-filtrado de soluciones antes de revision humana.
- Inferencia local privada en Mac: investigadores y desarrolladores con un Mac de 128 GB pueden ejecutar un modelo de 219B sin enviar datos a la nube, con ciencia de datos o documentos sensibles en local.
- Procesamiento de video y subtitulado multimodal: el pipeline image-text-to-text admite video, util para resumen de grabaciones o generacion de descripciones en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor en precisit_eval_v3 con grader strict-v2, comparados con su control uniforme de 4 bits del mismo tamano en disco (120,41 GiB / 84,34 GiB de RAM activa):

| Metrica | Mixed 4.71bpw | Uniforme 4-bit |
|---|---|---|
| KLD medio a 16K (BF16 completo) | 0,1476 | 0,4479 |
| KLD P99 (cola) | 2,56 | 7,30 |
| KL mediana | 0,0073 | 0,0408 |
| Coincidencia Top-1 con BF16 | 90,0% | 81,5% |
| GPQA-Diamond | 83,8% (166/198, 18 cortadas) | no disponible (35 cortadas) |
| MATH-500 L4-5 | 88,3% (106/120) | no disponible |
| HumanEval+ | 92,7% (152/164) | no disponible |
| Tool-Call Schema | 12/12 | no disponible |
| Sondas de vision con pesos reales | 4/4 | no disponible |

No se han publicado resultados de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM (RAM unificada de Metal) estimada: 84,34 GiB al cargar con vision (83,47 GiB solo texto); pico de 85,58 GiB a 1K, 94,84 GiB a 64K (texto) y 105,84 GiB a 128K (texto, aguja superada, requiere elevar el limite de GPU).
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada, validado en Apple M5 Max. El autor ofrece variantes para 96 GB (Mixed-4.20bpw, 71,28 GiB cargados) y 64 GB (Mixed-2.88bpw, 52,28 GiB cargados, validado en M5 Pro con limite de GPU a 56 GiB).
- No cabe en GPU de consumidor NVIDIA ni en consumer GPU fuera de Apple Silicon de gama alta; el soporte de cuantizacion es exclusivamente MLX.
- Opciones de despliegue: biblioteca mlx con mlx-vlm (PRs Neywa-Labs/mlx-vlm#3061 para multimodal y #3052 para solo texto). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 120,41 GiB en disco, mas 36,88 GiB de tablas Engram que se transmiten por streaming desde SSD NVMe durante la inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-MLX-Mixed-4.71bpw | 219,4B MoE | 1M (validado a 128K) | tencent-hy-license | MLX safetensors, 120,41 GiB en disco, 84,34 GiB RAM activa |
| Hy4.1-flash-MLX-Mixed-4.20bpw (mismo autor) | 219,4B MoE | 1M (aguja superada a 64K) | tencent-hy-license | MLX safetensors, 107,35 GiB en disco, 71,28 GiB RAM activa; KLD medio 1,88x menor que 4 bits uniforme |
| Hy4.1-flash-MLX-Mixed-2.88bpw (mismo autor) | 219,4B MoE | no disponible | tencent-hy-license | MLX safetensors, 73,59 GiB en disco, 52,28 GiB RAM activa; validado en Mac de 64 GB |
| tencent/Hy4.1-flash (base BF16) | 219,4B MoE | 1M | tencent-hy-license | Safetensors BF16 en Hugging Face; tamano en disco no disponible |

No hay datos comparativos publicados frente a modelos de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: presente como en cualquier LLM; la cuantizacion introduce un error medio KLD de 0,1476 frente a BF16 a 16K, que puede degradar levemente casos limite.
- Limitaciones de contexto e idioma: aunque la ventana es de 1M, este checkpoint solo verifica aguja a 128K de forma publicada; los idiomas cubiertos son principalmente ingles y chino, con cobertura reducida del castellano no verificada.
- Restricciones de licencia: tencent-hy-license es una licencia "other"; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Dependencias de software: requiere versiones parcheadas de mlx-vlm (PRs #3061/#3052), por lo que puede haber friccion para instalaciones reproducibles en produccion.
- Hardware: limitado a Apple Silicon; a 128K de contexto hay que elevar manualmente el limite de GPU de Metal y el pico de memoria llega a 105,84 GiB, lo que deja poco margen en equipos de 128 GB.
- Streaming de Engram: depende de almacenamiento SSD NVMe rapido; un disco lento puede degradar la latencia de forma notable (no hay cifras publicadas).
- Uso en produccion: la cuantizacion es una aportacion de un tercero (precisit), no oficial de Tencent; el recuento de parametros figura como no verificado por la plataforma y el alcance multimodal requiere el PR de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion MLX completa: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Variante para 96 GB: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Variante para 64 GB: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- PR multimodal mlx-vlm#3061: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm#3052: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
- Ficha tecnica PDF: ./assets/hy41-flash-fact-sheet.pdf (relativa al repositorio de Hugging Face)
- Licencia: archivo LICENSE en el repositorio de Hugging Face
