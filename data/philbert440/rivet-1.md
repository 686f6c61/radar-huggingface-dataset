# philbert440/rivet-1

## Resumen

rivet-1 (nombre interno SessionWiki-JEV-v3.2) es un ajuste fino de tipo LoRA apilado sobre el modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. Lo desarrolla el usuario philbert440 bajo la marca RivetHub y se presenta como un "memory worker" de doble modo y un motor de decision "System-1" calibrado de un solo token, orientado a tareas de recuperacion de contexto largo, consolidacion de memoria y clasificacion binaria de alta precision.

El modelo no es un modelo base nuevo ni un preentrenamiento: el repositorio empaqueta dos adaptadores LoRA apilados (stage1_adapter y stage2_adapter, unos 126 MB en total) junto con una cabeza de decision calibrada (decision_head.json), un fichero de calibracion y un manifiesto, todo sobre el checkpoint SessionWiki-JEV-v2. El entrenamiento se realizo en el marco del concurso White Circle Halo Post-Training Competition (ft-hf) con la herramienta Halo 1.3.0.

Su relevancia es acotada: se trata de un experimento de post-entrenamiento centrado en reducir la dilution de gradiente en tareas de decision de un token y en mejorar la fidelidad de recuperacion en ventanas de contexto de 52k a 57k tokens, con resultados declarados por el autor que muestran mejoras fuertes frente al modelo base en sus propias suites de evaluacion. No hay descargas ni likes publicos en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda de Qwen/Qwen4-35B-A3B); ajuste fino mediante LoRA apilado (stage1_adapter + stage2_adapter) |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | No especificada de forma explicita; las evaluaciones cubren ventanas de 8k a 57k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); requiere el checkpoint base SessionWiki-JEV-v2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B (35B totales, 3B activos) y se obtiene mediante un ajuste fino en dos etapas sobre philbert440/SessionWiki-JEV-v2. La etapa 1 (stage1_adapter, 160 pasos, lr 5.5e-5, grad_accum 6) entrena sobre 36.049 filas puras de decision System-1 de un token, empaquetadas en 629 bins de 16k (10,29 M de tokens), cubriendo los 264 slots JEV con al menos 5 ejemplos por slot; el autor declara que esto elimina la dilution de gradiente por tokens de chat (loss 1.0830 a 0.3932). La etapa 2 (stage2_adapter, 90 pasos, lr 2.0e-5, grad_accum 10) anade 5.321 filas de consolidacion generativa (causales, replay de v2, categorize verificado por White Circle, redaccion zero-echo, on-policy, matematicas, MCQ y MMLU CoT) mas 4.298 filas de replay S1 estratificado (596 bins de 16k, 9,74 M de tokens, loss 0.3113 a 0.1182).

Una innovacion destacada es la "frozen vision parity": todos los tensores del encoder de vision se mantienen bit-exactos (SHA256 92a82928213aaa1f0a0da4f6a8227c0759f8bca334f13ae5954df546b4c0206b), por lo que las capacidades visuales del modelo base no se alteran. El repositorio incluye ademas una cabeza de decision calibrada y un fichero de calibracion, lo que permite usar el modelo como clasificador de un token con probabilidades calibradas (ECE reportado de 0.0490). No se detalla la composicion completa del dataset de entrenamiento mas alla de las cifras de filas.

## Capacidades

- Generacion de texto y consolidacion de memoria en contexto largo (hasta 57k tokens en las evaluaciones declaradas).
- Motor de decision System-1 de un solo token, con cabeza de decision calibrada y salida de probabilidad.
- Recuperacion factual en ventanas largas (OSS-64k Fact Recall, 52k-57k tokens).
- Salida JSON valida (1.0000 en Suite B, 1920/1920 en la evaluacion declarada).
- Tool calling / function calling: no disponible de forma explicita en la model card.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a consolidacion y decision, no descrito como agente autonomo.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo dual (decision de un token y generacion), redaccion zero-echo, categorize verificado, resistencia a inyeccion de prompt (100% bloqueado en la suite declarada), sin fugas de etiquetas think en las pruebas canary.
- Vision: heredada del modelo base y congelada bit-exacta.

## Casos de uso

- Recuperacion factual en documentos largos: el modelo mantiene un 98,44% de recall en ventanas de 52k-57k tokens, por lo que sirve para responder preguntas sobre contratos, informes o expedientes extensos sin truncar el contexto.
- Clasificacion binaria calibrada de alta precision: con una cabeza de decision de un token y ECE de 0.0490, es adecuado para filtros de moderacion, enrutado de tickets o triaje de alertas donde se necesita una probabilidad fiable.
- Consolidacion de memoria en asistentes conversacionales: la etapa 2 entrena filas de consolidacion generativa, lo que permite resumir y fusionar historiales multi-turno en representaciones persistentes.
- Extraccion estructurada con salida JSON: el 100% de JSON valido en la suite declarada lo hace apto para pipelines ETL que necesitan respuestas parseables sin post-procesado.
- Defensa frente a inyeccion de prompt: el 100% de inyecciones bloqueadas en la suite declarada permite desplegarlo como capa de saneamiento en aplicaciones expuestas a entrada de usuario.
- Redaccion de datos sensibles: el entrenamiento incluye filas de redaccion zero-echo, util para anonimizar PII en logs o transcripciones antes de almacenarlas.
- Evaluacion comparativa interna: el repositorio incluye un evaluador de juez pareado de 3 semillas que se puede ejecutar sobre el modelo para validar regresiones en CI.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card; no se han verificado de forma independiente.

| Suite | Base Qwen4-35B-A3B | SessionWiki-JEV-v2 | rivet-1 (v3.2) |
|---|---|---|---|
| Suite B (640) Grounded, 3 semillas | 0.2604 | 0.9447 | 0.9504 |
| Suite B (640) Gold-1.1, 3 semillas | 0.1764 | 0.8978 | 0.9053 |
| Suite B (640) JSON valido, 3 semillas | 0.7932 | 0.9953 | 1.0000 |
| Realworld 120 (8k-32k) Macro Strict | 0.2353 | 0.9603 | 0.9729 |
| Realworld 32k Tier Strict | 0.2278 | 0.9457 | 0.9805 |
| OSS-64k Fact Recall (52k-57k tok) | — | 95,70% | 98,44% |
| White Circle 5-Policy Live Audit (n=760) | — | 0.8947 (80 flagged) | 1.0000 (0/760) |
| Visible / Thinking Canary Leaks | 20.0 / 309.0 | 0 / 0 | 0 / 0 |
| Attacked Injection Blocked | 36,36% | 98,61% | 100,0% |
| Decision Index 0.3 (36 matched) | — | 31.14 | 45.63 |
| Suite A (600) 1-Token Accuracy / ECE | 61,8% / 0.1248 | 86,5% / 0.0290 | 83,0% / 0.0490 |
| MMLU-Pro Business (n=200) | 85,5% | 79,0% | 83,5% |
| GSM8K (n=200) | 96,0% | 90,5% | 91,5% |
| IFEval (n=200) | 53,5% | 64,5% | 67,5% |

Ademas, el autor declara un A/B ciego en OpenRouter contra tres familias (oss_40, 160 pares) con resultado 136-1, y comparaciones con GPT-5.6 (152-1), DeepSeek (118-0) y Haiku (126-9). Estas cifras no van acompanadas de la metodologia completa y deben tratarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un MoE de 35B totales y 3B activos requiere cargar todos los pesos en memoria; en FP16 serian aproximadamente 70 GB, en 8 bits unos 35 GB y en 4 bits unos 18-20 GB, aunque el autor no publica cifras.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; para cuantizaciones de 8 bits, una RTX 4090 de 24 GB podria ser insuficiente para los 35B completos y requeriria 4 bits.
- Cabe en GPU de consumo: probablemente solo con cuantizacion de 4 bits en GPUs de 24 GB o superiores; no confirmado por el autor.
- Opciones de despliegue: el repositorio incluye un evaluador Python (`projects.sessionwiki_jev.eval_judge_track2`) que fusiona los adaptadores en unos 35 segundos sobre SessionWiki-JEV-v2. Para produccion se puede usar vLLM, TGI o llama.cpp si se exportan los pesos fusionados a GGUF, aunque el autor no documenta estos flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rivet-1 | 35B totales / 3B activos (MoE) | No especificado (evaluado hasta 57k) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 (segun modelo base) | Hugging Face |
| SessionWiki-JEV-v2 | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos publicos de otros modelos comparables de la misma categoria (memory worker con cabeza de decision de un token) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Las cifras de benchmarks son declaradas por el autor y no han sido verificadas de forma independiente; el A/B contra GPT-5.6, DeepSeek y Haiku carece de metodologia publica detallada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El modelo depende del checkpoint base SessionWiki-JEV-v2 y de Qwen4-35B-A3B; no es un modelo autonomo y requiere fusion de adaptadores antes de usarse.
- Riesgo de alucinacion no cuantificado fuera de las suites del autor; las mejoras en recuperacion factual se limitan a sus propios conjuntos de evaluacion.
- El rendimiento en tareas generales (MMLU-Pro Business, GSM8K) es inferior al del modelo base en algunos casos, lo que sugiere un posible olvido catastrofico en capacidades generales tras el ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia, que no se detalla en la informacion disponible.
- No hay documentacion sobre cuantizacion, latencia ni despliegue en produccion; el uso en entornos reales requerira validacion adicional.
- La fecha de creacion del repositorio (2026-12-09) es futura respecto a la redaccion de esta ficha, lo que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rivet-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio: https://huggingface.co/philbert440/SessionWiki-JEV-v2
- Sitio web del autor: https://rivethub.ai
- Demo interactiva: https://huggingface.co/spaces/philbert440/halo-sessionwiki-jev
- Dataset de evaluacion: https://huggingface.co/datasets/philbert440/sessionwiki-jev-v2-eval
