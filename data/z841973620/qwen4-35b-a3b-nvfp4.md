# Z841973620/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion mixta de precision publicada por el usuario Z841973620 a partir de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, que a su vez deriva de la familia Qwen4 en su variante 35B-A3B (arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del modelo base). El objetivo del repositorio es reducir el espacio de memoria de pesos de la familia Qwen4 sin perder el comportamiento conversacional, aplicando NVFP4 a los expertos enrutados y a la tabla PLE n-gram, MXFP8 a las proyecciones densas y W4A16 NVFP4 a la torre visual.

El modelo es multimodal (etiqueta `image-text-to-text`), mantiene una ventana de contexto de hasta 1.048.576 tokens segun la configuracion de despliegue mostrada en la model card y esta pensado para ejecucion en hardware de borde, con ejemplos en DGX Spark o Jetson AGX Thor. Su relevancia actual radica en que demuestra una estrategia de cuantizacion extrema (FP4 en expertos de un MoE con 40 capas x 256 expertos) manteniendo el modulo de decodificacion especulativa MTP en BF16, lo que permite habilitar decodificacion especulativa junto a una cuantizacion agresiva.

La ficha documenta el modelo cuantizado, no el modelo original de Qwen; cualquier evaluacion de calidad de razonamiento o de sesgo hereda las caracteristicas del modelo base huihui-ai abliterated, no documentadas en detalle en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (etiqueta `qwen4_moe`), 40 capas x 256 expertos enrutados, con cabezal MTP y tabla PLE n-gram |
| Parametros totales | 35B segun la nomenclatura del modelo (reparto exacto no disponible) |
| Parametros activos | A3B segun la nomenclatura del modelo (3B activos por token; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-model-len 1048576` en el ejemplo de arranque) |
| Tipos de cuantizacion | NVFP4 weight-only con activaciones NVFP4 dinamicas (expertos enrutados, tabla PLE n-gram); MXFP8 W8A8 dinamico (proyecciones densas); W4A16 NVFP4 (fc2 de torre visual); BF16 (MTP, lm_head, embeddings, routers, conv1d, normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, serializacion `modelopt` MIXED_PRECISION con `hf_quant_config.json`; 11 fragmentos (model x6, ple x3, visual x1, mtp x1) |

Otros datos tecnicos del empaquetado:

| Parametro | Valor |
|---|---|
| Pesos FP4 | E2M1, group 16, escala de bloque FP8 E4M3, escala global FP32 |
| Escala global | `amax/2688`; fusiona gate+up en una escala y down en otra |
| Escala de bloque | `E4M3(amax/16/(6·g))` |
| Calibracion de activaciones | No utilizada |
| Tensores totales | 94.132 |
| Tamano en disco | Aproximadamente 33,57 GiB de pesos; repositorio de 61,9 GB |
| Reglas ignore | 206 identidades que permanecen en su precision original |
| Tabla PLE n-gram | 160.003.584 filas x 128 dimensiones, BF16 ~41 GB, cuantizada a NVFP4 ~11,5 GB |
| Error de cuantizacion de PLE | Error relativo 0,0951; similitud coseno 0,9955 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `qwen4_moe`: un modelo Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, que se traduce en 30.720 matrices y 92.160 tensores de expertos en gate, up y down. Ademas de los expertos enrutados, el modelo incluye proyecciones densas (linear_attn, self_attn, indexer y shared_expert, 320 modulos en el lado de lenguaje), una torre visual con 83 modulos MXFP8 y 27 modulos fc2 en W4A16, una tabla PLE n-gram en la primera capa de 160 millones de filas por 128 dimensiones, un cabezal Multi-Token Prediction (MTP) en BF16 y componentes de hiper-conexion y conv1d que permanecen en precision nativa.

El proceso de cuantizacion emplea `modelopt` 0.48.0 en modo MIXED_PRECISION sin datos de calibracion: las escalas se calculan con reglas deterministas basadas en `amax`, con escalas globales y de bloque. Los expertos enrutados usan FP4 solo de pesos con activaciones dinamicas, las proyecciones densas usan W8A8 MXFP8 con grupo 32 y la tabla PLE se cuantiza con una escala global unica `s2 = amax_table / (448·6)` y bloques de 16 elementos, en un formato compatible con `Qwen4ExpPLENvFp4EmbeddingMethod` de vLLM. No se documenta proceso de entrenamiento ni de ajuste fino adicional por parte del autor del repositorio; el modelo es una conversion de pesos del checkpoint abliterated de huihui-ai.

## Capacidades

- Generacion de texto y conversacion multiturno con prompts largos, hasta 1M de tokens en la configuracion de ejemplo.
- Razonamiento multimodal de entrada imagen-texto: la torre visual esta cuantizada y conservada en el paquete de pesos.
- Razonamiento con modo de pensamiento, expuesto mediante `--reasoning-parser qwen4`.
- Llamada a herramientas y funciones, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Ejecucion de agentes y razonamiento en varios pasos derivado de la combinacion de tool calling y modo de pensamiento.
- Decodificacion especulativa mediante cabezal MTP en BF16 o mediante el modelo borrador DFlash2.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modelo abliterated (sin rechazo en la variante base), lo que cambia el comportamiento por defecto frente al modelo original.

## Casos de uso

- Atencion al cliente automatizada: la ventana de hasta 1M de tokens permite mantener historiales largos o documentacion adjunta en el mismo contexto, y el parser de razonamiento qwen4 ayuda a separar el razonamiento interno de la respuesta final.
- Asistentes sobre documentacion tecnica extensa: con 1M de contexto se pueden cargar manuales completos y realizar preguntas con referencias cruzadas sin troceado agresivo.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Pipelines de agentes con herramientas: `--enable-auto-tool-choice` y `--tool-call-parser qwen4` permiten que el modelo invoque APIs externas en flujos de varios pasos, por ejemplo consulta de bases de datos o ejecucion de comandos controlados.
- Despliegue en hardware de borde: el ejemplo de la model card esta pensado para DGX Spark y Jetson AGX Thor, con 33,57 GiB de pesos, lo que facilita servir inferencia local sin depender de la nube.
- Generacion asistida por decodificacion especulativa: con el cabezal MTP o con DFlash2 se puede aumentar el throughput en tareas de generacion larga, util en resumenes y redaccion iterativa.
- Experimentacion en investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible de cuantizacion NVFP4/MXFP8 combinada en un MoE grande, con formatos de pesos y escalas documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion de la tabla PLE: error relativo 0,0951 y similitud coseno 0,9955.

## Requisitos de hardware

- Pesos en disco: aproximadamente 33,57 GiB para el paquete cuantizado; el repositorio completo ocupa 61,9 GB.
- VRAM estimada de inferencia: no disponible de forma explicita; los pesos NVFP4 mas la cache KV en NVFP4 y los tensores BF16 residuales (lm_head, embeddings, routers, MTP) determinan el piso de memoria.
- Hardware objetivo indicado por el autor: un unico DGX Spark o Jetson AGX Thor con soporte CUDA, ejecutando vLLM 0.32.0 con CUDA 13.0 y Python 3.12.
- GPU de consumo: no se documenta compatibilidad con tarjetas RTX; la cuantizacion NVFP4 requiere soporte de kernels y no hay confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM (comandos de ejemplo con `--kv-cache-dtype nvfp4`, `--enable-prefix-caching`, `--enable-chunked-prefill` y `--gpu-memory-utilization 0.8`); otros motores como llama.cpp, Ollama o TGI no aparecen documentados para este formato.
- Decodificacion especulativa: cabezal MTP con `num_speculative_tokens` 3, o borrador DFlash2-FP8 con `num_speculative_tokens` 4 y `draft_head` NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos (nomenclatura) | 1.048.576 tokens en la configuracion de ejemplo | NVFP4 + MXFP8 + W4A16 + BF16 mixto | Apache 2.0 | Hugging Face, 210 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (nomenclatura) | No disponible | BF16 (modelo base de la cuantizacion) | No disponible en la informacion | Hugging Face |
| Z841973620/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | FP8 | No disponible en la informacion | Hugging Face, usado como borrador de decodificacion especulativa |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante abliterated: se ha modificado el comportamiento de rechazo del modelo base, lo que puede afectar a la seguridad y a la alineacion en produccion.
- La cuantizacion FP4 en expertos y PLE introduce degradacion numerica; la tabla PLE tiene un error relativo de 0,0951 segun el autor, lo que puede afectar a tareas que dependan de ese componente.
- No se han publicado benchmarks de calidad tras la cuantizacion; no se puede asumir paridad con el modelo BF16.
- Los idiomas soportados no estan documentados; no hay garantia de cobertura multilingue.
- El formato NVFP4 requiere versiones especificas de vLLM y CUDA (0.32.0-cu130-py3.12 en los ejemplos); el despliegue en otros motores no esta soportado segun la documentacion.
- El cabezal MTP se ha sustituido por uno nuevo el 2026/12/07; versiones anteriores del paquete pueden tener comportamiento distinto en decodificacion especulativa.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano; con contexto de 1M tokens conviene controlar la calidad del contexto inyectado.
- La licencia Apache 2.0 permite uso comercial, pero los avisos y condiciones de la variante abliterated no se detallan en la informacion disponible.
- Los recuentos de parametros y el tamano de pesos provienen de la nomenclatura y de la model card, no de una verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Borrador de decodificacion especulativa DFlash2: https://huggingface.co/Z841973620/Qwen4-35B-A3B-DFlash2
- Imagen de contenedor vLLM referenciada en la model card: docker.841973620.net:8888/build/vllm:0.32.0-cu130-py3.12
