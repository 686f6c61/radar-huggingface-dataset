# timbuksu/Hy4-flash-NVFP4-FLARE-src

## Resumen

Hy4-flash-NVFP4-FLARE-src es un checkpoint de cuantización mixta calibrada del modelo multimodal tencent/Hy4-flash, publicado por el usuario timbuksu. No se trata de un modelo nuevo, sino de una conversión de precisión reducida (NVFP4, MXFP8 y BF16 combinados mediante NVIDIA ModelOpt) pensada para servir el modelo original en una única GPU NVIDIA Blackwell de 96 GiB (SM120) con al menos 64 GiB de RAM de sistema, usando el runtime propietario Flare.

El checkpoint parte de los pesos BF16 de Hy4-flash (revisión b2498eba) y aplica GPTQ por bloques de 16 con selección de escala a los 41 niveles de expertos enrutados de su arquitectura LatentMoE (20.992 expertos en total), mientras preserva en BF16 las proyecciones sensibles (q_a_proj, kv_a_proj_with_mqa, kv_b_proj, proyecciones o_proj indexadas, encoder de visión SigLIP2, embeddings, lm_head y routers) y cuantiza el resto del backbone denso a MXFP8. Las cuatro tablas de embeddings n-gram Engram se almacenan en 4 bits y residen en RAM de host, reduciendo su huella de 60,24 GiB a 33,19 GiB.

Su relevancia es práctica: permite ejecutar un modelo de 192.530.932.486 parámetros con capacidades de imagen-texto, razonamiento, código y tool calling en hardware Blackwell de gama alta para centros de datos, con una divergencia KL frente al BF16 original que en varios dominios (legal_long, hermes_tools, code_multi) mejora incluso a una referencia FP8 simulada. El repositorio ocupa 419,2 GB e incluye 30 shards safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LatentMoE (41 capas de expertos enrutados, 20.992 expertos) y tablas de embeddings n-gram Engram; encoder de visión SigLIP2 |
| Parametros totales | 192.530.932.486 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la calibración usa ventanas de hasta 4k tokens; el runtime Flare reporta 1.038.848 tokens KV a concurrencia 8) |
| Tipos de cuantizacion | NVFP4 (group_size=16, GPTQ por bloques de 16 con Cholesky), MXFP8 (group_size=32, escalas E8M0), BF16/FP32 para capas sensibles, 4-bit NVFP4_E4M3_GLOBAL para tablas Engram |
| Idiomas soportados | no disponible (la calibración cubre inglés, chino y código en Python, Rust, Java, JavaScript, Go y C++) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (30 shards, 122,26 GiB en disco: 89,07 GiB de pesos GPU + 33,19 GiB de tablas Engram en host) |

## Arquitectura y entrenamiento

Hy4-flash emplea una arquitectura LatentMoE con 41 capas de expertos enrutados que suman 20.992 expertos, combinada con un backbone denso y un encoder de visión SigLIP2 para la modalidad image-text-to-text. El modelo incorpora tablas de embeddings n-gram Engram, un mecanismo de memoria léxica que en este checkpoint se almacena en 4 bits y reside en RAM de host en lugar de VRAM. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

La cuantización se realizó con NVIDIA ModelOpt en modo MIXED_PRECISION sobre 772 documentos multilingües (528.759 tokens válidos en cubos de 1024, 2048 y 4096 tokens; 75,3% en modo thinking y 24,7% en modo no_think). Los expertos enrutados usan GPTQ por bloques de 16 con descomposición de Cholesky, margen Four-Over-Six (1,5x), shrinkage empírico-bayesiano H1 de 0,15 y H2 fuera de diagonal de 0,05, con reselección secuencial de escalas intra-grupo y cero expertos sin impactos. Las proyecciones densas restantes (q_b_proj, linear_gate, 30 o_proj de ventana deslizante, shared_experts, MLP denso de la capa 0 y key_projs/value_proj de Engram, 260 módulos) se cuantizan a MXFP8 con escalas de bloque E8M0 óptimas y activaciones W8A16 en serving.

## Capacidades

- Generación de texto conversacional y asistencia general en inglés y chino.
- Razonamiento y tareas STEM, con modo thinking y modo no_think diferenciados durante la calibración.
- Generación de código en Python, Rust, Java, JavaScript, Go y C++.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder SigLIP2.
- Tool calling y uso de herramientas multi-turno (suite de evaluación hermes_tools).
- Automatización de terminal y flujos agénticos de varios pasos.
- Procesamiento de contexto largo, con soporte de hasta 4k tokens en la calibración y un runtime que reporta 1.038.848 tokens KV a concurrencia 8.
- Decodificación especulativa mediante las capas draft DFly2 preservadas en BF16.

## Casos de uso

- Asistencia legal con documentos extensos: el modelo mantiene un KL de 0,01278 frente al BF16 en la suite legal_long, el mejor resultado de todas las suites evaluadas, lo que lo hace adecuado para resumir y consultar contratos y expedientes de hasta 4k tokens con alta fidelidad respecto al modelo original.
- Agentes de automatización de terminal: la calibración incluye un 10% de tool use multi-turno y automatización de terminal, y la suite hermes_tools muestra un KL de 0,00976, por debajo de la referencia FP8, lo que respalda su uso en pipelines de ejecución de comandos y orquestación de herramientas.
- Generación de código en producción: soporta seis lenguajes (Python, Rust, Java, JavaScript, Go y C++) y su KL en code_multi (0,02277) mejora un 4,2% a la referencia FP8 simulada, por lo que puede integrarse en revisión de código y generación de tests en CI/CD.
- Chat de atención al cliente multi-turno: el modelo conserva las capacidades conversacionales del original (KL de 0,03483 en eng_chat) y el runtime Flare permite 1.038.848 tokens KV a concurrencia 8, suficiente para sesiones largas con historial extenso.
- Análisis de documentos con imagen: al conservar el encoder SigLIP2 en BF16, puede procesar capturas, formularios escaneados y diagramas junto con texto para extracción de datos y respuesta a preguntas.
- Razonamiento STEM en entornos de investigación: el modo thinking preservado permite cadenas de razonamiento largas para problemas matemáticos y científicos, con la ventaja de ejecutarse en una sola GPU Blackwell de 96 GiB.
- Despliegue en infraestructura con RAM de host abundante: las tablas Engram en 4 bits (33,19 GiB) caben en 64 GiB de RAM de sistema, lo que permite reservar la VRAM para pesos y caché KV en servidores con GPU GB202.

## Benchmarks y rendimiento

La model card reporta divergencia KL media por token de asistente (KL(BF16 || Quant), menor es mejor) frente al BF16 upstream en cinco suites retenidas:

| Modelo | legal_long | eng_chat | hermes_tools | code_multi | public_mix |
|---|---:|---:|---:|---:|---:|
| Hy4-flash-NVFP4-FLARE (compact-1m + draft-head) | 0,01278 | 0,03483 | 0,00976 | 0,02277 | 0,03234 |
| Upstream FP8 (W8A8 simulado) | 0,01694 | 0,03259 | 0,01078 | 0,02378 | 0,03124 |

El checkpoint cuantizado supera a la referencia FP8 simulada en legal_long (-24,6%), hermes_tools (-9,5%) y code_multi (-4,2%), y queda ligeramente por detrás en eng_chat (+6,9%) y public_mix (+3,5%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 89,07 GiB de pesos GPU antes de la compresión de escalas CSF, más caché KV; el objetivo declarado es una única GPU de 96 GiB.
- RAM de host: mínimo 64 GiB para alojar las tablas Engram de 4 bits (33,19 GiB) junto con el resto del sistema.
- GPU: NVIDIA Blackwell SM120 (por ejemplo GB202) con TP=1; no se contemplan otras arquitecturas en este checkpoint.
- No cabe en GPU de consumo convencionales: los 89 GiB de pesos exceden la VRAM de una RTX 4090 (24 GiB) o RTX 5090 (32 GiB).
- Despliegue: exclusivamente mediante el runtime Flare (`ignition export --expert-scale-compression csf --online-mxfp8 --online-mxfp8-scope draft-head`); no es cargable directamente en vLLM ni SGLang.
- Para vLLM o SGLang debe usarse el checkpoint alternativo timbuksu/Hy4-flash-NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Runtime |
|---|---|---|---|---|---|
| Hy4-flash-NVFP4-FLARE-src (este) | 192,5B | no disponible (calibrado a 4k; 1.038.848 tokens KV en Flare) | NVFP4 + MXFP8 + BF16 | tencent-hy-license | Flare, GPU Blackwell SM120 |
| timbuksu/Hy4-flash-NVFP4 | 192,5B (mismo base) | no disponible | NVFP4 por experto 2D + FP8 Engram | tencent-hy-license | vLLM, SGLang |
| timbuksu/Hy4-flash-NVFP4-FLARE | 192,5B (mismo base) | 1.038.848 tokens KV a concurrencia 8 | NVFP4 + MXFP8 + BF16 con núcleo Flare firmado | tencent-hy-license | Flare, SM120/gb202 TP=1 |
| tencent/Hy4-flash (BF16) | 192,5B | no disponible | BF16 | tencent-hy-license | Cualquiera compatible con transformers |

Las tres variantes derivadas comparten los mismos pesos calibrados; la diferencia es el formato de escalas y el runtime objetivo.

## Limitaciones y advertencias

- Solo funciona con el runtime Flare sobre GPU NVIDIA Blackwell SM120 en TP=1; no se puede cargar directamente en vLLM ni SGLang.
- Las métricas KL se calcularon sobre pesos NVFP4 desquantizados (W4A16), no sobre activaciones W4A4, por lo que el rendimiento real en serving puede diferir.
- El checkpoint en disco almacena escalas NVFP4 sin comprimir en tensores 3D apilados; la compresión CSF solo se aplica al exportar el núcleo -FLARE.
- La licencia tencent-hy-license se aplica a todos los pesos derivados; es responsabilidad del usuario revisar sus términos para uso comercial.
- No hay información publicada sobre sesgos, tasas de alucinación ni cobertura idiomática completa más allá de los idiomas de calibración (inglés, chino y seis lenguajes de programación).
- La ventana de contexto nativa del modelo base no se documenta en la información disponible; la calibración solo cubre hasta 4k tokens.
- El repositorio ocupa 419,2 GB, lo que exige almacenamiento considerable incluso antes de la inferencia.
- El modelo tiene un solo like y 248 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE-src
- Núcleo Flare firmado: https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE
- Checkpoint para vLLM/SGLang: https://huggingface.co/timbuksu/Hy4-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
