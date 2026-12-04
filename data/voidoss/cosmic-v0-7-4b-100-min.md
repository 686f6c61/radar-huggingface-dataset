# VoidOSS/Cosmic-v0.7-4B-100-min

## Resumen

Cosmic v0.7 (checkpoint `100-min`) es un modelo de lenguaje de 4,13 mil millones de parametros totales con arquitectura Sparse MoE y 499,41 millones de parametros activos, desarrollado por Talmeez Ahmad bajo el paraguas del proyecto VoidOSS. Se trata de un experimento de entrenamiento desde cero (from-scratch) escrito integramente en Rust con kernels CUDA nativos, sin dependencia de PyTorch, y con una innovacion arquitectonica central: la eliminacion completa de la atencion tradicional `Q × K^T` y de la cache KV, sustituida por un mecanismo propietario denominado ScopedAttention v2 con estado lento de 1024 tokens.

El modelo se entrena en una unica GPU de consumo (NVIDIA GeForce RTX 4060 Ti de 8 GB) durante 100 minutos de reloj de pared, acumulando 742 pasos y aproximadamente 6,08 millones de tokens. Este checkpoint corresponde a la etapa 4 (`--aligned`) del entrenamiento, que corrige una fuga de estado entre ejemplos (cross-example state bleed) presente en las etapas anteriores y alinea la inferencia con el estado inicial `t = 0`.

Su relevancia es fundamentalmente metodologica: demuestra que es viable entrenar y desplegar un MoE de 4,13B parametros con 499M activos en 8 GB de VRAM (5,21 GB activos, 5,78 GB pico) sin PyTorch ni atencion cuadratica, y publica el codigo fuente completo en Rust y CUDA. No obstante, el volumen de entrenamiento (6,08M tokens) es extremadamente reducido para un modelo de este tamano, por lo que sus capacidades practicas son muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con trunk compartido BF16, expertos Block-64 INT8-SR y ScopedAttention v2 (sin `Q × K^T`, sin KV cache) |
| Parametros totales | 4.132.721.664 (4,13B) |
| Parametros activos | 499,41M (24 expertos, top-2) |
| Longitud de contexto | Estado lento de 1.024 tokens (ScopedAttention v2); no se especifica ventana de contexto formal |
| Tipos de cuantizacion | Checkpoint de despliegue 4-bit propietario (`ccosmic-cb`, 3,85 GB); entrenamiento BF16 + expertos INT8-SR |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario: `cosmic_v07_4b_omni_100m_cb4.ccosmic-cb` (4-bit, 3,85 GB) y `cosmic_v07_4b_omni_100m.ccosmic` (checkpoint completo CSM7, 8,21 GB); tokenizer BPE-6144 en `cosmic_bpe_6144.cbpe` |

## Arquitectura y entrenamiento

La arquitectura combina un trunk compartido en BF16 con 24 expertos dispersos de tipo top-2, cada uno con dimension de expansion F_exp = 1792, sobre L = 20 capas y D = 1536. El componente diferenciador es ScopedAttention v2, un mecanismo que mantiene un estado lento de 1024 tokens en lugar de una cache KV tradicional y que prescinde por completo del producto `Q × K^T` de la atencion estandar. El optimizador propietario Cosmic Optimizer v4 opera con expertos fijados en RAM (pinned-RAM) para reducir el consumo de VRAM. La verificacion de causalidad estricta reporta `past_diff = 0.00e0` y `future_diff = 12,1550`, lo que confirma el aislamiento del futuro respecto al pasado.

El entrenamiento se realizo integramente desde cero, sin datos de FineWeb-Edu, sin datos de DeepSeek y sin destilacion de ningun LLM externo. El checkpoint `100-min` corresponde a la etapa 4, que introduce el flag `--aligned`: todos los ejemplos comienzan en `t = 0` con `state = 0`, coincidiendo bit a bit con la inferencia en vivo, y se aplica una perdida CE enmascarada solo sobre la respuesta (mascara `0xFFFF` sobre tokens de prompt `User:` y padding). El resultado es una caida del `val_BPC` alineado en `t = 0` de 1,8659 a 0,6910 (una mejora de 1,1749 BPC en una sola etapa de 25 minutos). El total acumulado es de 742 pasos y unos 6,08M tokens sobre un dataset propio denominado `cosmic_omni_v4`, con tokenizer BPE de 6144 entradas.

## Capacidades

- Generacion de texto en ingles a partir de prompts cortos, condicionada por el escaso entrenamiento (6,08M tokens).
- Generacion de codigo en dominios concretos observados durante el entrenamiento: Python (funciones de palindromo con tipado) y JavaScript/Three.js (escenas con `Scene`, `PerspectiveCamera`, `PCFSoftShadowMap`, `OrbitControls`).
- Razonamiento aritmetico basico en dominios acotados (el ejemplo de la model card menciona problemas de manzanas).
- Formato de dialogo con marcadores `User:` y `<|eot|>`, con enmascaramiento de perdida sobre la respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo thinking no disponible; vision no disponible; audio no disponible. El modelo implementa causalidad estricta verificada y compresion 4-bit sin perdida apreciable (RMSE = 0,00127).

## Casos de uso

- Investigacion sobre arquitecturas sin atencion cuadratica: el modelo sirve como banco de pruebas reproducible para estudiar ScopedAttention v2 y el estado lento de 1024 tokens en tareas de lenguaje, ya que todo el codigo Rust y CUDA es publico.
- Estudio de entrenamiento en hardware de consumo: permite reproducir el pipeline completo (742 pasos, 6,08M tokens, 100 minutos) en una RTX 4060 Ti de 8 GB y analizar el impacto del flag `--aligned` en la estabilidad del estado inicial.
- Validacion de tecnicas de compresion 4-bit: el checkpoint `ccosmic-cb` (3,85 GB frente a 7,70 GB en BF16, RMSE = 0,00127, delta de BPC +0,0059) es un caso de estudio para evaluar compresion post-entrenamiento en modelos MoE.
- Benchmarking de kernels CUDA nativos en Rust: el repositorio incluye `cuda/cosmic_gpu.cu` y `build_cosmic_gpu.bat`, utiles para medir rendimiento de kernels propios frente a implementaciones de referencia.
- Docencia y divulgacion: como ejemplo didactico de un transformer MoE completo escrito sin PyTorch, con tokenizer BPE propio y verificacion de causalidad estricta.
- Pruebas de integracion de pipelines de inferencia alternativos: el formato propietario `.ccosmic` y el tokenizer `.cbpe` permiten experimentar con cargadores y runtimes no estandar.
- Generacion de snippets acotados en Python y Three.js: dentro de los dominios vistos en entrenamiento, el modelo mantiene la continuacion tematica (segun la model card, 3 de 4 prompts no vistos permanecen en dominio).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `val_BPC` alineado en `t = 0` (final) | 0,6910 |
| `val_BPC` alineado en `t = 0` (etapa 3, 75-min) | 1,8659 |
| Mejora de BPC en etapa 4 | -1,1749 |
| Pasos acumulados | 742 |
| Tokens de entrenamiento | ~6,08M |
| VRAM activa / pico | 5,21 GB / 5,78 GB |
| Uso de GPU | 91-100% |
| Temperatura | 57-70 °C |
| Spillover WDDM | 0 |
| Verificacion de causalidad | `past_diff = 0.00e0`, `future_diff = 12,1550` |
| Compresion 4-bit: tamano | 3,85 GB (frente a 7,70 GB BF16, 2,00x) |
| Compresion 4-bit: RMSE | 0,00127 |
| Compresion 4-bit: `val_BPC` post-compresion | 0,6969 (delta +0,0059) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,21 GB activos y 5,78 GB pico con el checkpoint 4-bit `ccosmic-cb` (3,85 GB en disco).
- GPU de referencia del autor: NVIDIA GeForce RTX 4060 Ti de 8 GB, con utilizacion del 91-100% y temperaturas de 57-70 °C.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM; el entrenamiento completo se realizo en una RTX 4060 Ti de 8 GB.
- GPU recomendadas: RTX 4060 Ti 8 GB como minimo verificado; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente el runtime propietario del proyecto Cosmic (Rust + CUDA, flag `--infer`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.ccosmic` y la ausencia de atencion estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic v0.7 4B (100-min) | 4,13B / 499,41M | Estado lento de 1.024 tokens | Apache-2.0 | `.ccosmic` propietario | Hugging Face + GitHub |
| Modelos MoE de referencia tipo Mixtral 8x7B | 46,7B / 12,9B | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Ecosistema amplio |
| Modelos densos de ~4B (p. ej. Phi-3-mini) | 3,8B / 3,8B | 4.096-128.000 tokens | MIT | safetensors, GGUF | Ecosistema amplio |

La comparacion con modelos de produccion no es directa: Cosmic v0.7 se entrena con 6,08M tokens frente a los billones de tokens de los modelos comerciales, y utiliza un formato y runtime propietarios sin integracion en el ecosistema estandar. Su interes es experimental, no competitivo.

## Limitaciones y advertencias

- Volumen de entrenamiento extremadamente bajo (6,08M tokens, 742 pasos): las capacidades de generalizacion son muy limitadas y el modelo fallara fuera de los dominios vistos.
- Riesgo elevado de alucinacion y de deriva fuera del prompt; la propia model card documenta deriva en 1 de cada 4 prompts no vistos incluso tras la correccion `--aligned`.
- Solo soporta ingles; no hay capacidades multilingues.
- Estado de contexto limitado a 1.024 tokens en ScopedAttention v2; no se especifica una ventana de contexto extendida.
- Formato de pesos y tokenizer propietarios (`.ccosmic`, `.cbpe`): no es compatible con herramientas estandar como transformers, llama.cpp o vLLM, lo que limita su integracion en produccion.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K): no es posible comparar su calidad de forma objetiva con otros modelos.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion de sesgos y la escasez de datos hacen desaconsejable su uso en produccion sin auditoria adicional.
- El checkpoint `100-min` corrige la fuga de estado entre ejemplos de etapas anteriores; los checkpoints `50-min` y `75-min` presentan ese problema y no deben usarse para inferencia desde `state = 0`.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Checkpoint anterior 50-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint anterior 75-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Codigo fuente: https://github.com/TerminalDev-1/Cosmic
