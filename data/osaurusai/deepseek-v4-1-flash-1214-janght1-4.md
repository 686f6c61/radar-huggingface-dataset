# OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4

## Resumen

OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4 es una cuantización mixta JANGHT (combinación de Trellis JANGT y Hadamard-32 JANGH) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por OsaurusAI para su ejecución en Macs Apple Silicon de 128 GB de memoria unificada mediante el runtime Osaurus (versión 1.0.22 o superior). El modelo mantiene en RAM 94,57 GiB (101,55 GB): el núcleo más la torre de visión (91,97 GiB) y un drafter especulativo DSpark de 3 etapas (2,60 GiB), mientras que las tablas n-gram de Engram en FP8 (189,13 GiB) permanecen en SSD y se transmiten por token.

La arquitectura subyacente es un MoE de 40 capas con dimensión oculta 5120, 384 expertos enrutados por capa (top-6 más un experto compartido), atención dispersa comprimida (CSA2), Hyper-Connections, dos capas n-gram de Engram, torre visión-lenguaje y un drafter DSpark de 3 etapas, con aproximadamente 552B parámetros fuera de las tablas Engram (el 98 % en expertos enrutados). Soporta entrada de imagen, tool calling nativo DSML, contexto de 1M tokens y modo de razonamiento con tres niveles de esfuerzo (low, high, max).

Su relevancia radica en que permite ejecutar un modelo de escala muy grande en hardware de consumo Apple Silicon mediante una cuantización agresiva (1,430 bits por peso en el shard principal residente) con una pérdida de calidad medida y documentada frente al modelo de referencia, algo poco habitual en cuantizaciones de este nivel de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de 40 capas, hidden 5120, 384 expertos enrutados por capa (top-6 + experto compartido), atención dispersa comprimida CSA2, Hyper-Connections, 2 capas Engram n-gram, torre visión-lenguaje |
| Parametros totales | ~552B fuera de las tablas Engram (98 % en expertos enrutados); el recuento de parámetros del repo no está verificado |
| Parametros activos | No disponible (top-6 de 384 expertos enrutados + compartido, sin cifra oficial de activos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta JANGHT: JANGT trellis 1,5 y 1 bit (gate/up y down), JANGH Hadamard-32 2 bits (down en 15 capas), MXFP8 bit-exacto en atención/expertos compartidos/indexer/Engram, 6 bits affine g64 GPTQ en embeddings y lm_head, 4 bits visión / 6 bits aligner GPTQ; media de 1,430 bits por peso en el shard principal residente |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx); 43 shards alineados a 16 KiB para el núcleo, más `dspark/` y `engram/` |

## Arquitectura y entrenamiento

El modelo es una cuantización del base deepseek-ai/DeepSeek-V4.1-Flash-1214, no un entrenamiento propio: no se dispone de datos sobre el dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo original. La arquitectura del base, según la model card, combina un MoE de 40 capas con 384 expertos enrutados por capa (top-6 más un experto compartido), atención dispersa comprimida CSA2, Hyper-Connections, dos capas n-gram de Engram y una torre visión-lenguaje, con un drafter especulativo DSpark de 3 etapas para decodificación especulativa.

La innovación técnica destacable está en la cuantización: los expertos enrutados usan JANGT trellis (1,5 bits en 13 capas y 1 bit en 27 capas para gate/up, con rotación Hadamard-128, ganancias de fila por métrica de activación y columnas atípicas exactas) y JANGH Hadamard-32 de 2 bits en las 15 capas tempranas/medias de mayor sensibilidad para down_proj, elegidas mediante optimización KL por unidad. Atención, expertos compartidos, indexer/compressor y proyecciones Engram usan un repack MXFP8 bit-exacto de los pesos FP8 originales; embeddings y lm_head, GPTQ affine de 6 bits; la torre de visión, GPTQ de 4 bits. Las tablas Engram FP8 (189,13 GiB) no se cargan en RAM y se transmiten desde SSD por token mediante `pread`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo de pensamiento y tres niveles de esfuerzo configurables (`low`, `high`, `max`), además de modo sin razonamiento (`off`).
- Entrada de imagen (pipeline image-text-to-text) mediante torre de visión y aligner cuantizados.
- Tool calling nativo en formato DSML y uso de agentes con razonamiento multi-paso.
- Capacidades de código, matemáticas y sistemas, con evaluación específica en dominios de coding, security & systems, reasoning & math y terminal & agentic tools.
- Decodificación especulativa integrada mediante el drafter DSpark de 3 etapas.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con el runtime Osaurus 1.0.22 o superior en Apple Silicon.

## Casos de uso

- Asistente de programación local en Mac de 128 GB: el modelo puede generar y revisar código multi-lenguaje con contexto de 1M tokens, útil para analizar repositorios completos sin dividir el contexto, y con tool calling DSML para integrarse en flujos de edición.
- Agente autónomo de terminal: el soporte de tool calling y el dominio evaluado de terminal & agentic tools permiten encadenar comandos y razonamiento multi-paso en un entorno local sin depender de la nube.
- Análisis de documentos largos con imágenes: la combinación de contexto de 1M tokens y entrada de imagen permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Razonamiento matemático y técnico con esfuerzo configurable: usar el nivel `max` para problemas complejos y `low` u `off` para consultas rápidas, ajustando coste de cómputo y latencia.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con contexto largo y modo de razonamiento desactivado para respuestas de baja latencia.
- Investigación sobre cuantización extrema: el bundle incluye métricas KL por dominio y por nivel de esfuerzo frente al modelo de referencia, lo que lo convierte en un caso de estudio reproducible para evaluar compresión a ~1,4 bits por peso.
- Despliegue privado en estación de trabajo Apple: al residir el núcleo en memoria unificada y las tablas Engram en SSD local, permite inferencia sin conexión externa en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo de referencia (KL en dirección referencia-a-cuantizado, top-1 y top-5) sobre 122 conversaciones held-out y 171.071 tokens de asistente:

| Dominio | Posiciones | KL medio | KL mediana | Top-1 | Top-5 | ΔNLL |
|---|---:|---:|---:|---:|---:|---:|
| Coding (multi-lenguaje) | 59.785 | 0,1701 | 0,0107 | 87,33 % | 99,26 % | +0,1543 |
| Security & systems | 47.731 | 0,2228 | 0,0239 | 85,48 % | 98,74 % | +0,2128 |
| Reasoning & math | 46.697 | 0,2275 | 0,0387 | 84,27 % | 98,98 % | +0,2036 |
| Terminal & agentic tools | 7.343 | 0,1373 | 0,0074 | 89,51 % | 99,67 % | +0,1323 |
| General & multilingual | 4.939 | 0,3024 | 0,0403 | 83,40 % | 98,62 % | +0,2309 |
| Long context | 3.925 | 0,3320 | 0,0290 | 83,36 % | 98,78 % | +0,2371 |
| Vision (preguntas de imagen) | 651 | 0,1615 | 0,0015 | 90,63 % | 99,54 % | +0,1140 |
| Todos los tokens de asistente | 171.071 | 0,2066 | 0,0211 | 85,88 % | 99,02 % | +0,1871 |

Por nivel de esfuerzo de razonamiento (tokens de asistente): `off` KL medio 0,1575 y top-1 89,38 %; `low` KL 0,2280 y top-1 85,68 %; `high` KL 0,1977 y top-1 86,56 %; `max` KL 0,2199 y top-1 84,65 %. Sobre todos los tokens puntuados (215.037, incluyendo system prompts, esquemas de herramientas y turnos de usuario): KL medio 0,3283, mediana 0,0388, top-1 82,62 %, top-5 97,38 %. El cierre de las etiquetas think se mantiene: en 112 posiciones held-out la mediana de la ratio p_source/p_bundle es 1,085×.

## Requisitos de hardware

- Memoria unificada: 94,57 GiB (101,55 GB) residentes en RAM para núcleo, torre de visión y drafter DSpark, más espacio para la caché KV; diseñado para Macs Apple Silicon de 128 GB.
- Almacenamiento: 283,70 GiB (304,63 GB) en disco para el bundle completo, incluidas las tablas Engram FP8 de 189,13 GiB que se transmiten desde SSD; se recomienda SSD interno rápido o NVMe Thunderbolt.
- GPU: no aplica a GPU dedicadas; el modelo está empaquetado para MLX en Apple Silicon. No hay datos de ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en el sentido habitual; requiere un Mac de 128 GB de memoria unificada.
- Despliegue: runtime Osaurus 1.0.22 o superior (librería mlx). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4 | ~552B fuera de Engram | 1M | MIT | Hugging Face, MLX/Osaurus | Cuantización mixta de 1,430 bpw; 94,57 GiB en RAM |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~552B fuera de Engram | 1M | No disponible en la información | Hugging Face | Modelo base sin cuantizar; pesos FP8 |
| Otras cuantizaciones del mismo base | No disponible | 1M | MIT (según base) | No disponible | No se han encontrado alternativas comparables en la información |

No se dispone de datos de benchmarks ni de especificaciones de otras cuantizaciones del mismo modelo base para una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización a 1,430 bits por peso introduce degradación medible: KL medio de 0,2066 en tokens de asistente, con peor comportamiento en long context (KL medio 0,3320, P95 1,7516) y general & multilingual (KL medio 0,3024).
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- El modelo requiere obligatoriamente el runtime Osaurus 1.0.22 o superior; no se documenta compatibilidad con otros motores de inferencia.
- Las tablas Engram residen en SSD y se transmiten por token: el rendimiento depende de la velocidad del almacenamiento y puede degradarse en discos lentos.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Riesgo de alucinación no evaluado en la información disponible; al ser una cuantización agresiva, los errores pueden amplificarse en dominios sensibles como security & systems o reasoning & math.
- Licencia MIT en el bundle, pero debe verificarse la licencia y condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- Solo 15 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y poca validación comunitaria.
- El drafter DSpark y el modo de razonamiento añaden consumo de memoria y cómputo; el nivel `max` implica más tokens generados y mayor latencia.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Osaurus: https://osaurus.ai
