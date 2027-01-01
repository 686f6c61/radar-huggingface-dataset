# qwegnai/Agnes-3.1-Flash-QWP-Mixed

## Resumen

Agnes-3.1-Flash-QWP-Mixed es un empaquetado nativo de pesos cuantizados del modelo Agnes-3.1-Flash, publicado por el usuario qwegnai y pensado exclusivamente para el motor de inferencia Qwegn (v0.58.0 o superior), un runtime en Swift y Metal 4 para Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original Agnes-AI/Agnes-3.1-Flash a los contenedores propietarios QWP1 y QNGRAM v3, con cuantización mixta Tile16.

El modelo subyacente es un transformer híbrido MoE de 48 capas y 43.140 millones de parámetros en el backbone (más una tabla PLE de n-gramas de 160 millones de filas por 128), con arquitectura `agnes_moe`: 36 capas Gated-DeltaNet y 12 capas de atención global dispersa sensible a la consulta, 256 expertos con routing top-8 y ventana de contexto nativa de 1.048.576 tokens. Es multimodal (pipeline image-text-to-text con una torre ViT de 27 capas) y soporta razonamiento en modo thinking.

Su relevancia reside en que muestra una vía alternativa a GGUF y MLX para ejecutar modelos MoE de gran tamaño en Apple Silicon con memoria unificada: el pack ocupa 32,35 GiB en disco gracias a cuantización HQ4A8 en expertos, fusión PLE con tablas VQ2 y deduplicación por contenido de capas idénticas, y requiere builds específicos del motor Qwegn, por lo que no es directamente utilizable con llama.cpp, vLLM ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido de 48 capas: 36 Gated-DeltaNet (`agnes_delta_attention`) + 12 Query-Aware Sparse Attention (`agnes_global_attention`), Hyper-Connections de 4 streams, torre ViT de 27 capas |
| Parametros totales | 43,14 B en el backbone `.qwp` (1.527 tensores lógicos / 1.335 extents únicos) + 160.003.584 x 128 filas de tabla PLE de n-gramas |
| Parametros activos | No disponible (256 expertos con top-8 + experto compartido de 512) |
| Longitud de contexto | 1.048.576 tokens nativos; KV `q4` + MZF-KV `polar_nax` (7.805 B/token, 7,44 GiB de KV a 1M) |
| Tipos de cuantizacion | Mixta Tile16: `HQ8A8_G64` (597 tensores, tronco denso y head), `HQ4A8_G64` (98 stacks 3D de expertos MoE), `BF16` (832 tensores, 2,29% de parámetros); PLE en `QNGRAM v3 VQ2_G32` (2 bits) |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (`model.qwp`) + QNGRAM v3 (`ngram.bin`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El backbone del modelo base Agnes-3.1-Flash combina capas lineales recurrentes de tipo Gated-DeltaNet (`agnes_delta_attention`, con 16 cabezas Q, 32 V y dimensión 128) con capas de atención global dispersa sensible a la consulta (`agnes_global_attention`, 16 cabezas Q, 2 KV y dimensión 256). El bloque MoE agrupa 256 expertos con selección top-8 más un experto compartido de tamaño 512, y hay Hyper-Connections de 4 streams con `lowrank=256`. Se añade un head MTP-1 (multi-token prediction, 31 tensores) y una torre de visión ViT de 27 capas (333 tensores), además de una PLE de 4-gramos en la capa 2 (`ple_layer_ids=[2]`).

No hay información sobre la composición del dataset, el número de tokens de entrenamiento ni si se emplearon RLHF, DPO u otras técnicas de alineamiento, ya que la model card del pack cuantizado no los documenta. La innovación técnica del artefacto está en la cuantización: `Tile16` con transformada de Hadamard mixta por bloques de 64 (`HQ8A8_G64` en tronco y head, `HQ4A8_G64` en expertos ruteados), deduplicación por contenido de capas idénticas (L16..19 == L20..23 == L24..27, de 25,18 a 21,45 GiB) y compresión PLE a 2 bits con `VQ2_G32` (72 bytes por fila), certificada bit a bit mediante `compare_planes` sobre 27.032.791.520 bytes y paridad de SHA-256 en 512 tokens en modo greedy.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y chino con plantilla de chat (`chat_template.jinja`).
- Razonamiento explícito con modo thinking (`--reasoning off/medium`), con etiquetas think propias del runtime.
- Comprensión de imagen: pipeline image-text-to-text con torre ViT de 27 capas y soporte de visión activable (`--load-vision`).
- Contexto extenso de hasta 1.048.576 tokens mediante KV `q4` y MZF-KV `polar_nax`.
- Decodificación especulativa mediante head MTP-1 (`--mtp-drafts 1`, estrategia híbrida).
- Conformidad de API con OpenAI y Anthropic dentro del servidor Qwegn (294/294 y 295/295 en las pruebas declaradas).
- Capacidades agénticas y de razonamiento multietapa (76/88 tareas en modo thinking).
- Memoria de n-gramas PLE de 4-gramos consultable con 16 cabezas y vocabulario agregado de 160.003.086.

## Casos de uso

- Atención al cliente multi-turno en Apple Silicon: el modelo gestiona conversaciones largas con 1M de tokens de contexto y una huella de KV controlada (7,44 GiB a máxima longitud), lo que permite sesiones extensas con historial completo en un solo Mac con memoria unificada grande.
- Procesamiento de documentos largos con imagen: análisis conjunto de PDFs escaneados, informes técnicos o cuadros de mando mediante la torre ViT y el contexto de 1M, para resumen y extracción estructurada en un equipo local.
- Asistente de código en local para desarrolladores con Mac equipados con M-series de memoria amplia, usando la API compatible con OpenAI del servidor Qwegn para integrarse con editores y clientes existentes.
- Agentes automatizados con razonamiento en modo thinking: las tareas agénticas de la suite de evaluación alcanzan el 86,4% en modo thinking frente al 70,5% en modo instruct, por lo que resulta adecuado para pipelines de varios pasos con deliberación.
- Evaluación de motores de inferencia y cuantización: sirve como banco de pruebas para estudiar el efecto de HQ4A8/HQ8A8 y PLE VQ2 frente al modelo base sin cuantizar, con métricas reproducibles de fidelidad (100% en las pruebas de engine fidelity).
- Chat multilingüe inglés-chino en entornos con requisitos de privacidad de datos, donde el despliegue local en Qwegn evita dependencias de Python, C o caché de Hugging Face.
- Predicción especulativa y benchmarking de throughput en hardware Apple, dado que el pack incluye el head MTP-1 y configuraciones de KV documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una suite propia de conformidad, capacidades y rendimiento medida en Apple M5 Max (128 GB de memoria unificada, 40 núcleos GPU Apple10 NAX, 585 GB/s DRAM, 950 GB/s SLC):

| Métrica | Instruct (`--reasoning off`) | Thinking (`--reasoning medium`) |
|---|---|---|
| Conformidad de API (OpenAI y Anthropic) | 294 / 294 (100%) | 295 / 295 (100%) |
| Capacidad | 91,9% (strong) | 100% (strong) |
| Agéntico (88 tareas) | 62 / 88 (70,5%) | 76 / 88 (86,4%) |
| Fidelidad del motor | 100% (36/36 correctos, 3/3 det, 36/36 logprobs) | 91,92% floor (36/36 correctos) |

## Requisitos de hardware

- Memoria unificada (UMA) de Apple Silicon: el pack ocupa 32,35 GiB en disco (21,45 GiB `model.qwp` + 10,90 GiB `ngram.bin`), y la deduplicación ahorra 3,73 GiB de UMA. Con KV a 1M se añaden 7,44 GiB, por lo que se recomienda un Mac con 64 GB o más; la medición de referencia se hizo en un M5 Max con 128 GB.
- Compatibilidad de chip: Apple Silicon M1 a M6 con Metal 4 (NAX) o Metal 3.2, según el motor Qwegn.
- No hay opción para GPU consumer NVIDIA (RTX 4090) ni para A100/H100 en la información disponible: el formato QWP1 solo lo carga Qwegn en Apple Silicon.
- El KV en modo `q4` con MZF-KV `polar_nax` consume 7.805 bytes por token.
- Despliegue exclusivamente mediante Qwegn v0.58.0+ (familia `agnes_moe`, commits `fa5f21b3+` / `6fc2d3d3+`). No está soportado en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: no se han publicado cifras concretas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-QWP-Mixed (este) | 43,14 B backbone + tabla PLE | 1.048.576 tokens | Suite propia: 100% conformidad API, 86,4% agéntico en thinking | Apache 2.0 | Solo motor Qwegn, Apple Silicon, Apple Metal 4 |
| Agnes-AI/Agnes-3.1-Flash (base) | No disponible en esta ficha | 1.048.576 tokens (según pack) | No disponible | Apache 2.0 | Formatos estándar del modelo base (no detallados aquí) |
| Modelos MoE de tamaño comparable en Apple Silicon | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay otros modelos comparables documentados en la información proporcionada más allá del checkpoint base del que deriva este pack.

## Limitaciones y advertencias

- Dependencia crítica del runtime: el pack usa contenedores propietarios QWP1 y QNGRAM v3, y carga solo en builds concretos de Qwegn; no es utilizable con Transformers, llama.cpp, vLLM ni MLX.
- Idiomas: únicamente inglés y chino; no hay declaración de soporte para español ni otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, presente aunque sin datos de evaluación específicos.
- Sesgos: no se documentan sesgos conocidos en la model card del pack; los datos de entrenamiento del modelo base no son públicos.
- El rendimiento medido corresponde a un único hardware (M5 Max con 128 GB); en chips con menos memoria o generaciones anteriores las cifras pueden degradarse sin datos publicados.
- La tabla PLE de n-gramas (10,90 GiB) requiere activar o desactivar su streaming según configuración (`--no-stream-ngrams` en la medición de referencia), lo que puede afectar a la huella de memoria.
- El índice de n-gramas y los identificadores SHA-256 del manifiesto deben verificarse para asegurar integridad, ya que la deduplicación depende de la correspondencia exacta de extents.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación del entrenamiento del modelo base impide verificar procedencia y condiciones de datos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad ni soporte declarado.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Agnes-3.1-Flash-QWP-Mixed
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash (revisión `1dee682a8f3fd044fe6fc58c4306cb39124db1e5`)
- Motor Qwegn: https://github.com/qwegnai/qwegn
