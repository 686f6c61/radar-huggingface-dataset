# thestashthai/En-Sane-MiniCPM5-15B-A2.5B-GGUF

## Resumen

En-Sane-MiniCPM5-15B-A2.5B es una conversión experimental del modelo base openbmb/MiniCPM5-15B-A2.5B (Apache-2.0) realizada por el usuario thestashthai. El autor toma los pesos congelados del modelo original y transforma sus 18 capas centrales (L5-L22) en un núcleo recurrente de profundidad 2 mediante un adaptador de puerta cruzada (CrossPassGate) de 18,95 millones de parámetros en FP32, inspirado en propuestas como inkling2_loop y WebBrain-LingLoop. El resultado se distribuye exclusivamente en formato GGUF con tres niveles de cuantización propios (LoopUD v2).

El modelo hereda la arquitectura del MiniCPM5-15B-A2.5B: 28 capas con una capa densa inicial (L0) y 27 capas MoE con 160 expertos y 16 activos, dimensión oculta de 2048 y aproximadamente 15.021 millones de parámetros totales, de los cuales 2.500 millones se activan por token. La innovación principal es el bucle de profundidad conmutables en tiempo de ejecución: con LLAMA_LOOP_COUNT=1 se ejecuta el modelo base sin tocar y con LLAMA_LOOP_COUNT=2 se activa la segunda pasada recurrente.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento abierto de conversión de transformers en modelos recurrentes de profundidad, una línea de investigación activa para reducir parámetros manteniendo capacidad efectiva. Por otro, introduce una receta de cuantización específica (Anchor-First LoopUD v2) que protege las capas de anclaje del bucle a mayor precisión, algo poco habitual en el ecosistema GGUF. Es un lanzamiento de investigación temprano (solo SFT de etapa 1, entrenado 6,15 horas en una única RTX 4070 Ti SUPER de 16 GB) y debe tratarse como línea base de ingeniería, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de profundidad (looped transformer), 28 capas: 1 densa (L0) + 27 MoE (160 expertos, 16 activos), hidden=2048; L5-L22 convertidas en núcleo recurrente T=2 |
| Parametros totales | 15.021.504.736 (aprox. 15,02 B) |
| Parametros activos | Aprox. 2,5 B por token (16 de 160 expertos activos) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo del autor con `-c 32768`); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF LoopUD v2: Q6_v2 (11,28 GB), IQ4_NL (8,59 GB), IQ3_XS (7,56 GB); referencia Q8_0 (16,05 GB) |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el modelo base es de openbmb, sin lista explícita) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador en safetensors FP32 (75,8 MB) |

## Arquitectura y entrenamiento

El modelo parte del MiniCPM5-15B-A2.5B congelado, un transformer MoE de 28 capas con una capa densa inicial y 27 capas de mezcla de expertos (160 expertos, 16 activos por token) y dimensión oculta 2048. La conversión sustituye las 18 capas centrales (L5-L22) por un núcleo recurrente de profundidad T=2 mediante un adaptador CrossPassGate de 18,95 millones de parámetros en FP32 (75,8 MB, 0,12 % de los parámetros base). El adaptador se inicializa a cero (W_forget = W_gain = 0), de modo que en el paso 0 la salida con T=2 es idéntica bit a bit a la de T=1, garantizando identidad exacta en la inicialización. El número de pasadas es conmutable en tiempo de ejecución mediante la variable de entorno LLAMA_LOOP_COUNT.

El entrenamiento consistió en un SFT de etapa 1 (sin RLVR) durante 6,15 horas en una única RTX 4070 Ti SUPER de 16 GB, con la base congelada en NF4 solo para expertos (9,95 GB) y los 18,95 M de parámetros del puente en FP32, con router-lora-rank 0. Se realizaron 1.300 pasos de optimizador sobre aproximadamente 3,61 millones de tokens etiquetados como asistente en múltiples dominios, con un pico de VRAM de 14,3 GiB sin desbordamiento WDDM. La NLL de validación en held-out cayó un 32,0 % (de 0,72323 a 0,49153). La cuantización LoopUD v2 aplica una matriz de importancia multi-dominio (imatrix/miniloop-calibmix.imatrix) y protege la zona de anclaje (Prelude L1-L4 y Early Core L5-L8) a mayor precisión, mantiene ffn_down_exps un escalón por encima de gate/up cuando los niveles se separan, fija la infraestructura (attn_*, L0 densa, expertos compartidos) en Q8_0 y deja los puentes loop_*, routers y normas en F32.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento de varios pasos con modo de profundidad recurrente conmutable (T=1 o T=2) en tiempo de ejecución.
- Seguimiento de instrucciones: el SFT de etapa 1 mejoró el cumplimiento estricto de prompt de 44,0 % a 56,0 % y el estricto de instrucciones de 42,3 % a 57,7 % en IFBench (n=25).
- Razonamiento científico y de dominio STEM (evaluado en GPQA-Diamond, n=50), con una reducción del 34,3 % en tokens de razonamiento en modo T=2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la model card; el modelo base podría soportarlo, pero no se confirma.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades especiales: bucle de profundidad conmutable, adaptador de puente intercambiable en caliente (`--swap-only`), cuantización con protección de capas de anclaje.

## Casos de uso

- Investigación sobre transformers recurrentes de profundidad: el modelo permite comparar directamente T=1 frente a T=2 sobre los mismos pesos, aislando el efecto del bucle recurrente en tareas de razonamiento y seguimiento de instrucciones. Es adecuado porque la identidad exacta en el paso 0 elimina la variable de inicialización.
- Evaluación de recetas de cuantización GGUF: los tres niveles LoopUD v2 (Q6_v2, IQ4_NL, IQ3_XS) permiten medir el impacto de la protección de capas de anclaje en perplejidad y KLD frente a cuantizaciones estándar (Q6_K reduce Wiki KLD un 38,6 % y Code KLD un 37,5 % frente a Q6_K estándar, ahorrando 1,22 GB).
- Despliegue en GPU de consumo con VRAM limitada: la variante IQ3_XS (7,56 GB) cabe en GPUs de 8 GB y la IQ4_NL (8,59 GB) en 10-12 GB, lo que permite ejecutar un modelo de 15 B con 2,5 B activos en hardware de gama media.
- Generación de código asistida en local: la perplejidad de código en T=2 es 2,2779 (Q6_v2) y 2,3878 (IQ4_NL), lo que indica un ajuste razonable al dominio de código para un modelo cuantizado de este tamaño.
- Razonamiento científico con presupuesto de tokens ajustado: en GPQA-Diamond, el modo T=2 reduce los tokens de razonamiento un 34,3 % (de 3.120 a 2.049 de mediana) manteniendo una precisión prácticamente plana (52,0 % frente a 54,0 %), útil cuando la latencia importa más que la precisión marginal.
- Servicio de conversación con llama-server: el autor proporciona una receta de despliegue con `llama-server`, contexto de 32.768 tokens, caché KV en q8_0 y flash attention activada, adecuada para prototipos de chat multi-turno.
- Reproducción de experimentos de bajo presupuesto: el entrenamiento completo cabe en 6,15 horas en una RTX 4070 Ti SUPER de 16 GB, lo que sirve como plantilla para investigadores con hardware de consumo.

## Benchmarks y rendimiento

Resultados de la suite de sanidad del autor (LoopUD-Q6_v2, @4k, temp=0.6, top_p=0.95, sin solapamiento con entrenamiento):

| Modo | IFBench Prompt-Strict (n=25) | IFBench Instr-Strict | GPQA-Diamond (n=50) | Tokens de razonamiento GPQA (mediana) |
|---|---:|---:|---:|---:|
| T=1 (base sin tocar) | 11/25 (44,0 %) | 42,3 % | 27/50 (54,0 %, 21 cortados) | 3.120 |
| T=2 (s1300) | 14/25 (56,0 %, +12,0 pts) | 57,7 % (+15,4 pts) | 26/50 (52,0 %, 19 cortados) | 2.049 (−34,3 %) |

Perplejidad de cuantización (T=2):

| Fichero | Tamano | Wiki32 PPL | Code32 PPL |
|---|---:|---:|---:|
| LoopUD-Q6_v2 | 11,28 GB | 8,3317 ± 0,246 | 2,2779 ± 0,044 |
| LoopUD-IQ4_NL | 8,59 GB | 8,5995 ± 0,256 | 2,3878 ± 0,048 |
| LoopUD-IQ3_XS | 7,56 GB | 8,8682 ± 0,265 | 2,5088 ± 0,052 |
| Referencia s1300-Q8_0 (T=2) | 16,05 GB | 8,2905 ± 0,245 | 2,2731 ± 0,044 |
| Referencia step0-Q8_0 (T=1 base) | 16,05 GB | 8,3600 ± 0,250 | 2,2594 ± 0,045 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB (IQ3_XS, 7,56 GB), 10-12 GB (IQ4_NL, 8,59 GB), 12-16 GB (Q6_v2, 11,28 GB). La referencia Q8_0 requiere 16,05 GB.
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB (usada por el autor para entrenar y validar), RTX 4080/4090, A100, H100 para la referencia Q8_0 o contextos largos con caché KV grande.
- Cabe en GPU de consumo: sí, desde una GPU de 8 GB con IQ3_XS; la Q6_v2 es la opción recomendada para 12-16 GB.
- Opciones de despliegue: llama.cpp con el parche `patches/phase2-minicpm5-moe-loop.patch` (la arquitectura `minicpm5_moe_loop` no está en upstream); se compila con `-DGGML_CUDA=ON -DLLAMA_BUILD_SERVER=ON` y se ejecuta con `llama-server` o `llama-cli`. No hay soporte confirmado en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles de forma explícita. El autor reporta un pico de 14,3 GiB de VRAM durante el entrenamiento, pero no cifras de inferencia. El modo T=2 duplica el cómputo del núcleo recurrente respecto a T=1.
- Configuración de ejemplo del autor: `-ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --jinja --temp 0.6 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| En-Sane-MiniCPM5-15B-A2.5B (este) | 15,02 B | 2,5 B | 32.768 (config. autor) | Apache-2.0 | GGUF | Núcleo recurrente T=2, cuantización LoopUD v2, solo SFT etapa 1 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,02 B | 2,5 B | No disponible | Apache-2.0 | safetensors (y GGUF de terceros) | Modelo original sin bucle recurrente; referencia T=1 |
| Modelos MoE de ~15 B con ~2-3 B activos (categoría) | ~15 B | ~2-3 B | Variable | Variable | Variable | No se dispone de comparativas numéricas verificadas en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada; la única comparación directa disponible es contra el propio modelo base en modo T=1 (ver sección de benchmarks).

## Limitaciones y advertencias

- Lanzamiento de investigación temprano: solo SFT de etapa 1, sin RLVR; el autor planea una actualización BF16 con RLVR de etapa 2. No debe considerarse un modelo listo para producción.
- Las cifras de evaluación provienen de suites de sanidad pequeñas (n=25 en IFBench, n=50 en GPQA-Diamond, 32 chunks en perplejidad) y el propio autor pide tratarlas como líneas base de ingeniería, no como resultados de leaderboard.
- Falta un control T=1 con adaptador de capacidad equivalente: parte de la caída del 32 % en NLL de validación puede deberse a alineación de estilo y distribución, no solo a la profundidad recurrente extra.
- La precisión en STEM duro (GPQA-Diamond) se mantuvo plana (−1 ítem, dentro del ruido con temp=0.6) al pasar de T=1 a T=2; no hay mejora demostrada en razonamiento científico.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de 15 B con 2,5 B activos y solo SFT, es esperable un riesgo no despreciable en dominios factuales.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles; el autor no publica lista de idiomas ni evaluaciones multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también la licencia del modelo original de openbmb (Apache-2.0), sin restricciones adicionales conocidas.
- Requiere un parche no upstream de llama.cpp (`minicpm5_moe_loop`); sin él, el modelo no carga en herramientas estándar (Ollama, vLLM, TGI no confirmados).
- El modo T=2 duplica el cómputo del núcleo recurrente, lo que afecta a latencia y throughput frente a T=1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/En-Sane-MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Parche de llama.cpp: `patches/phase2-minicpm5-moe-loop.patch` (incluido en el repositorio)
- Receta Q6_v2: `recipes/miniloop_loopud_q6_v2.rules` (incluida en el repositorio)
- Receta IQ4_NL: `recipes/ensane_minicpm5_loopud_iq4_nl.rules` (incluida en el repositorio)
- Receta IQ3_XS: `recipes/ensane_minicpm5_loopud_iq3_xs.rules` (incluida en el repositorio)
- Matriz de importancia: `imatrix/miniloop-calibmix.imatrix` (incluida en el repositorio)
- Adaptador: `adapter/adapter_best.safetensors` (incluido en el repositorio)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
