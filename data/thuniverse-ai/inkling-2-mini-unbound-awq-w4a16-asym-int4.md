# thuniverse-ai/Inkling-2-Mini-Unbound-AWQ-W4A16-ASYM-INT4

## Resumen

Inkling-2-Mini-Unbound-AWQ-W4A16-ASYM-INT4 es una cuantizacion de 4 bits del checkpoint comunitario `nokeepai/Inkling-2-Mini-Unbound` (revision v3.1), una version sin filtros del modelo Inkling-2-Mini de Thinking Machines. Se trata de un modelo multimodal (texto e imagen de entrada, texto de salida) con arquitectura de transformer con bucles (looped transformer) y mezcla de expertos (MoE), con 26.400 millones de parametros totales y 3.400 millones activos por token. El trabajo de cuantizacion lo firma thuniverse-ai y emplea el esquema AWQ W4A16 asimetrico con grupo de 128, producido con llm-compressor en formato compressed-tensors.

El problema que resuelve es concreto: el checkpoint original almacena sus expertos enrutados en NVFP4/MXFP8, formatos que solo se ejecutan de forma nativa en arquitecturas Hopper y Blackwell. Esta version convierte los 9.216 expertos enrutados (24 capas x 128 expertos x gate/up/down_proj, unos 24.400 millones de parametros) a INT4 plano, lo que permite ejecutar el modelo en GPUs Ampere y Ada (RTX 30xx/40xx, RTX A6000, A100, L40) sin hardware de cuarta generacion.

Es relevante porque reduce el peso de aproximadamente 53 GB en BF16 a 17,2 GB, manteniendo en BF16 los componentes sensibles (atencion, router, embeddings, lm_head, torre de vision y cabeza especulativa MTP/DSpark). El resultado es un modelo multimodal de contexto largo desplegable en una unica GPU de 48 GB o en GPUs de consumo con cuantizacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE), multimodal (texto + imagen) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | 3,4 B por token |
| Longitud de contexto | Hasta 262.144 tokens (configurado en vLLM con `--max-model-len 262144`) |
| Tipos de cuantizacion | W4A16 asimetrica (zero point), grupo 128, solo pesos; expertos enrutados en INT4 empaquetado en int32; resto en BF16 |
| Idiomas soportados | Ingles y multilingue (la model card cita pruebas en chino tradicional de Taiwan); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized`; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura combina un transformer con bucles, en el que las capas se reutilizan iterativamente, con una mezcla de expertos de grano fino: 24 capas con 128 expertos enrutados cada una, lo que da 9.216 capas lineales en los expertos. Solo 3,4 B de los 26,4 B de parametros se activan por token, lo que reduce el coste computacional de inferencia a cambio de un mayor peso en memoria. El modelo incorpora una torre de vision para entrada de imagenes, un router y compuertas de mensaje de bucle preservados en BF16, y una cabeza de decodificacion especulativa DSpark (MTP) de 0,6 GB que acelera la generacion.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible: no se especifican el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La model card de esta cuantizacion se centra en el proceso de cuantizacion (calibracion AWQ con llm-compressor) y no documenta el preentrenamiento. La innovacion tecnica destacable de esta version es precisamente el esquema de cuantizacion: INT4 asimetrico con grupo 128 sobre los expertos, manteniendo en BF16 las partes criticas para la precision, y compatibilidad drop-in con otras builds AWQ (mismo empaquetado de tensores, tokenizer y plantilla de chat).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante parser dedicado en vLLM.
- Comprension de imagenes (pipeline image-text-to-text): el modelo acepta imagenes junto a texto y genera respuestas textuales.
- Generacion de codigo, con resultados medidos en HumanEval+ (86,59 % pass@1 en entorno de ejecucion estricto).
- Tool calling y function calling: soporte de eleccion automatica de herramienta y parser `inkling` en vLLM, con resultados de 99 % en BFCL multi-turno y 88 % en BFCL simple.
- Orquestacion de agentes multi-herramienta y trayectorias multi-paso.
- Capacidades multilingues, con rendimiento medido en chino tradicional de Taiwan (MT-Bench-TW 8,23/10).
- Recuperacion en contexto largo: 100 % en Needle In A Haystack de 8K a 256K tokens.
- Decodificacion especulativa mediante la cabeza DSpark (MTP) integrada.
- Capacidades especiales adicionales (audio, thinking mode explicito) no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, y su soporte multilingue cubre usuarios en varios idiomas.
- Generacion de codigo en produccion: el 86,59 % en HumanEval+ y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generar parches, escribir tests o resolver issues con acceso a herramientas del repositorio.
- Agentes autonomos con multiples herramientas: el 99 % en BFCL multi-turno y paralelo lo hace adecuado para orquestar llamadas encadenadas a APIs, busquedas y bases de datos en flujos de varios pasos.
- RAG sobre documentacion extensa: el 88 % en WikiEval y el 73 % en RGB (con 88,6 % en QA con recuperacion positiva) permiten usarlo como generador final en sistemas de recuperacion aumentada, con contexto de hasta 256K tokens.
- Analisis de documentos con imagenes: al aceptar entrada de imagen puede procesar capturas, diagramas o formularios escaneados junto a texto en flujos de extraccion y resumen.
- Asistencia en bases de datos y SQL: con 38 % de exactitud de ejecucion en BIRD-SQL (75 % de SQL valido) sirve como asistente de text-to-SQL en entornos con validacion humana o ejecucion supervisada.
- Despliegue en infraestructura Ampere/Ada existente: al estar cuantizado a INT4, permite servir un modelo multimodal de 26B en GPUs como RTX A6000, A100 o L40 sin necesidad de migrar a Hopper o Blackwell.
- Razonamiento matematico asistido: 67,33 % en GSM8K/AIME con cadena de pensamiento y extraccion de respuesta enmarcada, util para tutoria o verificacion de calculos.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion, medidos en una NVIDIA RTX A6000 de 48 GB (Ampere SM 8.6) con vLLM y KV cache `int8_per_token_head`.

| Ambito | Benchmark | Metrica | Resultado |
|---|---|---|---|
| Agente de codigo | HumanEval+ / EvalPlus | Pass@1 | 86,59 % (142/164) |
| Agentes y herramientas | BFCL multi-turno y paralelo | Exactitud | 99,00 % (99/100) |
| Agentes y herramientas | BFCL simple | Exactitud | 88,00 % |
| Chat multilingue | MT-Bench-TW (chino tradicional) | Puntuacion | 82,30 % (8,23/10) |
| Cultura y STEM Taiwan | Formosa-bench | Exactitud | 58,26 % |
| STEM academico | TMMLU+ curado | Exactitud | 51,79 % |
| RAG con ruido | RGB (ruido y rechazo) | Exactitud | 73,00 % |
| RAG factual | WikiEval (RAGAS) | Exactitud | 88,00 % |
| Contexto largo | Needle In A Haystack (8K-256K) | Exactitud | 100,00 % (30/30) |
| Text-to-SQL | BIRD-SQL (Mini-Dev) | Exactitud de ejecucion | 38,00 % (75 % SQL valido) |
| Instrucciones | IFEval | Estricto / laxo | 58,00 % / 64,00 % |
| Matematicas | GSM8K / AIME | Exactitud | 67,33 % |
| Logica multi-paso | BIG-Bench Hard | Exactitud | 49,52 % |

Rendimiento de inferencia en la misma GPU:

| Metrica | Resultado |
|---|---|
| Decodificacion en un solo flujo | 70,42 tok/s (14,2 ms por token) |
| Time to first token (prompt de 512 tokens) | 228 ms |
| Throughput con concurrencia 1 | 71,12 tok/s (1,41 s por peticion) |
| Throughput con concurrencia 4 | 200,68 tok/s (2,55 s por peticion) |
| Throughput con concurrencia 16 | 607,03 tok/s (3,12 s por peticion) |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,2 GB (incluida la cabeza MTP de 0,6 GB). Con KV cache en `int8_per_token_head` y contexto largo, el consumo crece de forma notable; para 262.144 tokens se necesita una GPU de gran capacidad de memoria.
- GPU recomendadas: RTX A6000 48 GB (configuracion de referencia de los benchmarks), A100, L40, y en general GPUs Ampere o Ada con suficiente VRAM. El modelo esta optimizado precisamente para SM 8.6 y superiores sin unidades FP8 nativas.
- GPUs de consumo: los pesos caben en tarjetas de 24 GB (RTX 3090, 4090) si se limita el contexto y se ajusta la memoria del KV cache; para contexto largo es necesario recurrir a 48 GB o a cuantizacion adicional del KV cache.
- Opciones de despliegue: vLLM con soporte de compressed-tensors, decodificacion especulativa DSpark y parsers `inkling` de herramientas y razonamiento. La compatibilidad con llama.cpp, Ollama o TGI no esta documentada en la informacion disponible.
- Latencia y throughput: 228 ms de TTFT con prompt de 512 tokens, 70,42 tok/s en decodificacion de un solo flujo y hasta 607,03 tok/s con concurrencia 16 en RTX A6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-AWQ-W4A16-ASYM-INT4 (este) | 26,4 B totales / 3,4 B activos | 262.144 | INT4 AWQ W4A16 asimetrico, grupo 128 | Apache 2.0 | Optimizado para Ampere y Ada; incluye cabeza MTP DSpark |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,4 B totales / 3,4 B activos | no disponible | NVFP4 / MXFP8 en expertos, BF16 en el resto | Apache 2.0 (segun modelo base) | Requiere Hopper o Blackwell para los expertos |
| Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4 | no disponible | no disponible | INT4 AWQ W4A16 asimetrico | no disponible | Compatible drop-in (mismo empaquetado, tokenizer y plantilla) |
| ser13volk/Inkling-2-Mini-Unbound-v3-AWQ-W4A16-ASYM-INT4 | no disponible | no disponible | INT4 AWQ W4A16 asimetrico | no disponible | Version v3 del mismo modelo base; compatible drop-in |

No hay datos de benchmarks comparativos entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos introduce perdida de precision respecto al checkpoint BF16/NVFP4; los benchmarks publicados corresponden a esta version cuantizada y pueden no reflejar el rendimiento del modelo original.
- El modelo base es una release comunitaria "unbound" (sin filtros) de un modelo de terceros; el autor de la cuantizacion no documenta los datos de entrenamiento ni el proceso de alineamiento, por lo que los sesgos y el comportamiento en dominios sensibles no estan caracterizados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los resultados de RAG con ruido (73 %) y de rechazo de ruido (36,7 %) indican que el modelo puede fallar al descartar informacion irrelevante en contextos recuperados.
- Rendimiento flojo en tareas de instrucciones estrictas (IFEval 58 % estricto) y en razonamiento simbolico complejo (BBH 49,52 %), lo que limita su uso en flujos que exijan cumplimiento rigido de formato sin validacion posterior.
- El soporte de idiomas esta documentado principalmente en ingles y chino tradicional; el rendimiento en castellano u otras lenguas no esta medido en la informacion disponible.
- El contexto maximo de 262.144 tokens exige VRAM considerable para el KV cache; en GPUs de 24 GB habra que reducir la longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del checkpoint base `nokeepai/Inkling-2-Mini-Unbound` antes de desplegar en produccion.
- El despliegue optimizado depende de vLLM con soporte de compressed-tensors y de la cabeza especulativa DSpark; otros runtimes no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thuniverse-ai/Inkling-2-Mini-Unbound-AWQ-W4A16-ASYM-INT4
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Build AWQ compatible (Ar4ikov): https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4
- Build AWQ compatible (ser13volk): https://huggingface.co/ser13volk/Inkling-2-Mini-Unbound-v3-AWQ-W4A16-ASYM-INT4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
