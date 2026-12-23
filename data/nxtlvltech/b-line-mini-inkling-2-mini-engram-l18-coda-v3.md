# nxtlvltech/B-Line-Mini-Inkling-2-Mini-Engram-L18-Coda-V3

## Resumen

B-Line-Mini-Inkling-2-Mini-Engram-L18-Coda-V3 es un adaptador de tipo "engram graft" publicado por nxtlvltech (Mark Abass) sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con bucles de razonamiento (looped transformer) de 26,4B parametros totales y aproximadamente 3B activos. El adaptador anade una capa de memoria condicional dispersa (sparse engram) en el punto de enganche Post-Loop Coda Layer 18, es decir, inmediatamente despues del Prelude (L0..5) y de las tres pasadas de los Core Reasoning Loops (L6..17 x 3), antes de las capas finales L18..23. El modelo base ejecuta 24 capas fisicas sobre 48 visitas en bucle.

El problema que resuelve es el de inyectar conocimiento factual mediante una tabla n-grama de DeepSeek-V4.1 (tabla Engram de Layer 1) sin degradar tareas de QA. El autor documenta que enganchar la tabla en el Prelude L1 (variante V2) mejora la perplejidad de prosa factual un 6,33% pero hunde el exact match de QA factual del 88,33% al 65,83% por un prior estatico que se dispara antes de que el modelo razone. La variante V3, enganchada en L18 tras los bucles, elimina esa regresion (0 victorias / 0 derrotas en 180 items de QA) y mantiene mejoras positivas en las tres particiones de prosa evaluadas.

Es relevante ahora porque propone una ley arquitectonica concreta para transformers con bucles (donde insertar memoria externa: despues del razonamiento, no antes) y porque distribuye solo los pesos del adaptador (54,04 MiB) bajo licencia Apache-2.0 en regimen clean-room, sin redistribuir los pesos base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sparse engram sobre transformer con bucles (looped transformer) de 24 capas fisicas / 48 visitas; enganche en Post-Loop Coda Layer 18 |
| Parametros totales | 56.667.048 bytes de pesos de adaptador (54,04 MiB); parametros del modelo base: 26,4B totales |
| Parametros activos | Aproximadamente 3B en el modelo base (arquitectura dispersa); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador, clean-room); los pesos base no se redistribuyen |
| Formato de pesos | safetensors (inkling2_engram_l18_coda_v3.safetensors, 56.667.048 bytes, sha256 c28f4154c69f1eb9409d55acf9de727dd398907296943a331cbeebfcd4077416) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con bucles: un Prelude de 6 capas (L0..5), tres pasadas completas por un nucleo de razonamiento de 12 capas (L6..17 x 3) y una Coda posterior al bucle de 6 capas (L18..23). El adaptador V3 anade, en la capa 18 (visita 42 = (18, 0)), una proyeccion y una compuerta dispersa condicional que consultan una tabla n-grama Engram de DeepSeek-V4.1 (Layer-1) y modulan el estado oculto h_18 ya razonado. El motor de ejecucion es B-Line Mini, construido sobre B-Line, a su vez basado en Xenithium de Niluthon (Apache-2.0).

El entrenamiento del adaptador es clean-room y solo afecta a la Coda L18..23: la retropropagacion no atraviesa los bucles, lo que el autor cifra en un entrenamiento 2,5 veces mas rapido. Los hiperparametros de la version publicada son conservadores (conf_gate_weight = 0.25, kl_weight = 0.30) para garantizar cero regresion en QA. Se realizo una ablacion controlada de 4 ejecuciones (V1-V4) sobre 4x Intel Arc Pro B70 con FAULT_DELTA = 0. En la ablacion V4, con compuertas mas laxas (conf_gate_weight = 0.05, kl_weight = 0.15), la perplejidad de prosa factual baja un 2,152% y la de prosa general un 0,342%, pero aparece un +0,449% en prosa de codigo y 1 fallo en 120 items de QA factual; por eso se publica V3. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con el modelo base Inkling-2-Mini, que incorpora razonamiento iterativo mediante tres pasadas por el nucleo L6..17.
- Mejora de modelado de lenguaje (perplejidad) en prosa factual, prosa de codigo y prosa general mediante memoria n-grama condicional.
- Compuerta dispersa con tasa de activacion muy baja (0,265% a 1,553% segun la particion en la variante V3), lo que limita la interferencia con el comportamiento base.
- Control de falsos positivos: 0,00000% de activaciones con tabla de hashes aleatorizada (SHUFFLED_HASH) en todas las particiones evaluadas.
- Preservacion del comportamiento de QA factual y de QA de codigo/CAD: 0 victorias / 0 derrotas en 180 items de QA con puntuacion invariante a puntuacion (norm_ans_v2).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el razonamiento por bucles es interno al modelo base.
- Capacidades multilingues: solo ingles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision, audio: no disponibles.

## Casos de uso

- Modelado de lenguaje con memoria factual en dominios cerrados: el adaptador inyecta una tabla n-grama de DeepSeek-V4.1 en L18 para reducir la perplejidad en prosa factual (-0,799% en la particion Gate 3B de 120 items y 30.552 tokens) sin tocar los pesos base, lo que permite actualizar conocimiento factual sustituyendo la tabla Engram.
- Asistentes de QA factual de alta precision: al mantener 88,33% de Entity EM y 82,50% de Strict EM (0W/0L) respecto al base, es adecuado para pipelines donde no se tolera regresion por memoria externa, como extraccion de entidades o respuesta a preguntas sobre documentacion tecnica.
- Generacion asistida de codigo con vocabulario de proyecto: la particion Gate 4A.2 (60 items, 15.287 tokens) muestra una mejora de perplejidad del 0,072% y +0,07 pp de Top-1, util para autocompletado o continuacion de codigo con nomenclatura especifica cargada en la tabla n-grama.
- QA sobre codigo y CAD 3D: la particion Gate 4A.1 (60 items, 53,33% Entity EM, 48,33% Strict EM) no sufre regresion, por lo que el adaptador puede integrarse en asistentes de consulta sobre ficheros CAD o APIs sin degradar la exactitud.
- Investigacion en arquitecturas con bucles: el adaptador sirve como banco de pruebas reproducible para estudiar donde insertar memoria externa en transformers con bucles (Prelude L1 frente a Coda L18), con metricas de ablacion publicadas y control de hashes aleatorizados.
- Despliegue en hardware Intel Arc: el autor valida el adaptador en 4x Intel Arc Pro B70 con backend SYCL, lo que lo hace apto para entornos con GPU Intel Arc B60/B70 y stack oneAPI, ademas de CUDA y ROCm.
- Evaluacion de seguridad de memoria externa: el control SHUFFLED_HASH con 0,00000% de activaciones permite auditar si una tabla Engram introduce sesgo o ruido antes de llevarla a produccion.

## Benchmarks y rendimiento

Evaluacion retenida de 420 items (59.779 tokens de prosa no-QA y 180 items de QA con puntuacion norm_ans_v2 invariante a puntuacion) sobre 4x Intel Arc Pro B70, tau = 0.10:

| Particion | Metrica | Base Inkling-2-Mini | V3 +Engram (L18) | Control SHUFFLED_HASH | Tasa de activacion (True / Shuf) |
|---|---|---:|---:|---:|---:|
| Gate 1 (alpha = 0.0, 10 seq) | max abs dlogit / Greedy | 0.0 / 10 de 10 | 0.0 / 10 de 10 (split = 0.0) | — | PASS |
| Dev 64 seq (dificil) | NLL (PPL delta %) | 1,92220 | 1,90360 (-1,84%) | 1,92220 (0,00000) | 1,553% / 0,000% |
| Gate 3B (120 prosa factual, 30.552 tok) | PPL / Top-1 | 6,4086 / 56,51% | 6,3574 (-0,799%) / 56,64% (+0,13 pp) | 6,4086 / 56,51% (0,000%) | 1,211% / 0,000% |
| Gate 4A.2 (60 prosa de codigo, 15.287 tok) | PPL / Top-1 | 1,7433 / 85,06% | 1,7420 (-0,072%) / 85,13% (+0,07 pp) | 1,7433 / 85,06% (0,000%) | 1,204% / 0,000% |
| Gate 4B (60 prosa general, 13.940 tok) | PPL / Top-1 | 3,6547 / 68,21% | 3,6511 (-0,098%) / 68,19% | 3,6547 / 68,21% (0,000%) | 0,904% / 0,000% |
| Gate 3A (120 QA factual, punct-fixed) | Entity EM / Strict EM | 88,33% / 82,50% | 88,33% / 82,50% (0W/0L) | 88,33% / 82,50% (0,00%) | 0,265% / 0,000% |
| Gate 3A (120 QA factual, 352 tok de respuesta) | Token F1 / Answer NLL | 0,8055 / 0,39842 | 0,8055 / 0,39846 | 0,8055 / 0,39842 | 0,265% / 0,000% |
| Gate 4A.1 (60 QA codigo/CAD, punct-fixed) | Entity EM / Strict EM | 53,33% / 48,33% | 53,33% / 48,33% (0W/0L) | 53,33% / 48,33% (0,00%) | 0,000% / 0,000% |
| Gate 4A.1 (60 QA codigo/CAD, 304 tok de respuesta) | Token F1 / Answer NLL | 0,4280 / 0,68498 | 0,4280 / 0,68498 | 0,4280 / 0,68498 | 0,000% / 0,000% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas internas de perplejidad y QA del autor, no comparables directamente con benchmarks publicos.

## Requisitos de hardware

- El adaptador ocupa 54,04 MiB en safetensors; el requisito real de VRAM lo determina el modelo base Inkling-2-Mini (26,4B totales, aproximadamente 3B activos) mas la tabla Engram de DeepSeek-V4.1 de Layer 1, cuyo tamano no se especifica.
- VRAM estimada de inferencia: no disponible en la informacion proporcionada.
- GPUs recomendadas: no disponible. El autor valida en 4x Intel Arc Pro B70 (tag intel-arc-pro-b70, intel-b70, intel-b60).
- Compatibilidad de backends: CUDA (NVIDIA), ROCm (AMD) y SYCL (Intel Arc), segun los tags del repositorio.
- Cabe en GPU de consumo: no disponible; no se documenta el modelo base en GPUs consumer.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El repositorio incluye make-engram-json.py (constructor de manifiesto y validador del adaptador), config.json, LICENSE y SHA256SUMS, con libreria PyTorch.
- Latencia y throughput: no disponibles. El autor indica que el entrenamiento de la Coda L18..23 es 2,5 veces mas rapido que el enganche en Prelude L1, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B-Line-Mini-Inkling-2-Mini-Engram-L18-Coda-V3 | Adaptador de 54,04 MiB sobre base de 26,4B totales / ~3B activos | No disponible | PPL factual -0,799%; QA factual 88,33% EM sin regresion (evaluacion propia) | Apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Inkling-2-Mini (thinkingmachines) | 26,4B totales / ~3B activos | No disponible | Base de referencia de la evaluacion anterior | No disponible | Modelo base requerido aparte |
| DeepSeek-V4.1-Flash-1214 (deepseek-ai) | No disponible | No disponible | No disponible | No disponible | Fuente de la tabla Engram y del tokenizer |
| Variante V2 (Prelude L1) del mismo autor | Adaptador equivalente | No disponible | PPL factual -6,33%; QA factual cae de 88,33% a 65,83% | Apache-2.0 | No publicada como release |

Los datos de los modelos comparables en contexto y parametros no estan disponibles en la informacion proporcionada; la comparativa se limita a lo documentado por el autor.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta ningun otro idioma.
- El adaptador no es autonomo: requiere un checkpoint local propio de thinkingmachines/Inkling-2-Mini, un directorio local de la tabla Engram de DeepSeek-V4.1 (engram-L1.json o engram.json, shard de Layer 1) y el tokenizer.json del donante. Sin esos artefactos no se puede ejecutar.
- Las mejoras de perplejidad son pequenas en la version publicada (-0,072% a -0,799% en prosa), a cambio de garantizar cero regresion en QA; la variante V4 con compuertas mas laxas da mas ganancia en prosa (-2,152% factual) pero introduce un fallo de QA y un empeoramiento de +0,449% en prosa de codigo.
- Riesgo de alucinacion: no documentado por el autor. La compuerta dispersa con tasa de activacion de 0,265% a 1,553% limita la influencia de la tabla, pero no hay evaluacion de factualidad generativa mas alla de QA de respuesta corta.
- La tabla Engram proviene de DeepSeek-V4.1 y su licencia y condiciones de uso no se detallan en el repositorio; el usuario debe verificarlas por su cuenta, ya que no se redistribuyen.
- Los pesos base de Inkling-2-Mini tampoco se redistribuyen; sus condiciones de licencia son responsabilidad del usuario.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-23), por lo que no hay validacion independiente de la comunidad.
- Las metricas publicadas son evaluaciones internas del autor sobre 420 items, sin comparacion con benchmarks estandar; la generalizacion a otros dominios no esta verificada.
- La longitud de contexto, las cuantizaciones soportadas y los requisitos de VRAM no se documentan, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-Engram-L18-Coda-V3
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo donante de la tabla Engram: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
