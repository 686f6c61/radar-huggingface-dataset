# Soulfate24/NeoHorse-1-4B-MTP-Paretrix-GGUF

## Resumen

NeoHorse-1-4B-MTP-Paretrix-GGUF es una distribución de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-4B, un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) orientado a tareas agénticas, uso de herramientas, generación de código y razonamiento. El autor de la cuantización es Soulfate24, que aplica su suite propia Paretrix, un esquema de cuantización híbrida guiado por mediciones de activaciones y logits en lugar de un bitwidth uniforme por red.

La relevancia de esta ficha no está en el modelo base en sí, sino en el método de compresión: Paretrix planifica cada nivel (rung) mediante un problema de mochila exacto sobre mediciones por clase de tensor, comparando perplejidad (PPL), divergencia KL (KLD) y RMS de la diferencia de probabilidades frente a los logits en BF16. El resultado son archivos que, según la model card, igualan o superan a las cuantizaciones estándar de llama.cpp en la misma horquilla de tamaño.

El repositorio incluye además una versión con decodificación especulativa MTP (multi-token prediction) y un módulo draft ligero de 32K tokens que acelera la inferencia en GPUs de consumo. El tamaño total del repo es de 153,1 GB, lo que refleja la acumulación de todos los niveles de cuantización publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base NeoHorse-1-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la version MTP se probo con prefijos de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, IQ3_M-imx, Pico-24pc, Femto-21pc, mas un modulo MTP en BF16 y Balanced |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye safetensors del modelo base en el ecosistema transformers; el repo distribuido es GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4,2 mil millones de parámetros. La model card no documenta la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Lo que sí se documenta es el pipeline de cuantización, que constituye la aportación técnica principal de esta distribución.

Paretrix funciona en cuatro fases: se parte de cuatro bases de referencia (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); se mueve cada clase de tensor de forma aislada a cada tipo de cuantización y se mide la desviación frente a los logits en BF16; un problema de mochila exacto planifica cada nivel a partir de esas celdas de medición; y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón previo. La suite reporta 27 dominaciones estrictas de Pareto. El régimen de evaluación usa llama.cpp build 12420.

La variante MTP añade una capa de predicción multi-token tomada de Qwen3.5-4B, junto con el embedding propio del modelo y una cabeza de vocabulario recortada a los 32.768 tokens más generados mediante una tabla `d2t` (PR #29143 de llama.cpp, disponible desde el build b13009). El módulo `mtp-lite32K-Paretrix-Balanced.gguf` pesa 654 MiB, de los cuales 497 MiB de embedding permanecen en memoria host, ocupando unos 155 MiB de VRAM en el draft.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento e instruction-following, según los tags del repositorio.
- Uso de herramientas y function calling (tag `tool-use`).
- Flujos agénticos y razonamiento multi-paso (tag `agentic`).
- Generación de código (tag `coding`).
- Capacidades de visión declaradas en los tags (`vision`), aunque la model card no detalla el adaptador ni el formato de entrada multimodal.
- Decodificación especulativa mediante MTP con módulo draft de 32K tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: con 4,2B parámetros y cuantizaciones desde 1,8 GiB (Femto-21pc), el modelo cabe en GPUs de consumo y puede integrarse en editores o CLI para autocompletado y generación de funciones sin salir a la nube.
- Agente con tool calling en producción: los tags `agentic` y `tool-use` indican soporte de llamadas a funciones; el nivel Quality-36pc (2.940 MiB) ofrece un equilibrio razonable para orquestadores que encadenan varias herramientas por petición.
- Despliegue en servidor con llama.cpp: el formato GGUF y la compatibilidad con `llama-server` permiten servir el modelo con cuantización Q6_K-imx o Quality-36pc en una sola GPU, con KV cache configurable.
- Aceleración de inferencia en tiempo real: la variante MTP con `mtp-lite32K` alcanza 121,6 t/s frente a 97,6 t/s del cabezal fusionado en una RTX 4060 de 8 GB, un factor ×2,03 sobre el modelo objetivo solo, útil para chat interactivo.
- Prototipado en hardware limitado: los niveles Nano-27pc (2.253 MiB) y Pico-24pc (2.024 MiB) permiten ejecutar el modelo en GPUs de 4-6 GB o en CPU con llama.cpp, a costa de mayor KLD (0,0523 y 0,0970 respectivamente).
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas PPL, KLD, RMS Δp y top-p por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de la compresión en modelos de 4B.
- Investigación sobre decodificación especulativa: el módulo draft de 32K con tabla `d2t` sirve como caso de estudio reproducible de MTP en llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Lo que sí publica son métricas de fidelidad de cuantización frente a los logits en BF16, en régimen de contexto 4096×8:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4275 | 9,1250 | −0,0031 | 0,0041 | 1,69% | 98,2% |
| Fidelity-48pc | 3865 | 9,1030 | −0,0251 | 0,0044 | 1,91% | 97,9% |
| Precision-42pc | 3393 | 9,1072 | −0,0209 | 0,0064 | 2,15% | 96,9% |
| Q6_K-imx (stock) | 3304 | 9,2024 | +0,0742 | 0,0095 | 2,88% | 96,8% |
| Q5_K_M-imx (stock) | 2948 | 9,2892 | +0,1611 | 0,0196 | 3,64% | 95,3% |
| Quality-36pc | 2940 | 9,0807 | −0,0474 | 0,0153 | 3,29% | 95,5% |
| Compact-33pc | 2709 | 9,1196 | −0,0085 | 0,0239 | 4,18% | 94,7% |
| Mini-30pc | 2482 | 9,2070 | +0,0789 | 0,0366 | 5,23% | 92,2% |
| IQ4_XS-imx (stock) | 2435 | 9,5070 | +0,3789 | 0,0570 | 6,25% | 90,9% |
| Nano-27pc | 2253 | 9,2727 | +0,1445 | 0,0523 | 6,12% | 90,5% |
| IQ3_M-imx (stock) | 2095 | 9,5645 | +0,4364 | 0,1372 | 10,22% | 85,6% |
| Pico-24pc | 2024 | 9,5943 | +0,4662 | 0,0970 | 8,21% | 86,5% |
| Femto-21pc | 1794 | 9,7033 | +0,5751 | 0,1639 | 11,17% | 83,1% |

Rendimiento de la decodificación especulativa MTP (RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, n_max 5, KV q8_0):

| Objetivo | MTP | Modulo | n_max | Velocidad |
|---|---|---:|---:|---:|
| Quality-36pc | cabeza fusionada (`mtp/`) | 90 MiB | 5 | 97,6 t/s · ×1,60 |
| Quality-36pc | `mtp-lite32K` | 654 MiB | 5 | 121,6 t/s · ×2,03 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 1,8 GiB (Femto-21pc) hasta 4,2 GiB (Q8_0), sin contar KV cache ni overhead de contexto.
- Niveles recomendados por equilibrio calidad/tamaño: Quality-36pc (2.940 MiB) y Nano-27pc (2.253 MiB, marcado con estrella en la model card).
- GPU de consumo: cabe en RTX 4060 8 GB con holgura; también en GPUs de 4-6 GB con los niveles Nano, Pico o Femto.
- GPU de datacenter: A100, H100 y L40S sobran para el modelo; útiles si se sirven muchas réplicas o contextos largos.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF. La variante MTP requiere llama.cpp build b13009 o superior; la cabeza de 32K exige b13009+.
- Latencia y throughput: 121,6 t/s con MTP lite32K y 97,6 t/s con la cabeza fusionada en RTX 4060 8 GB, sobre un prefijo de 16.000 tokens.
- Configuración recomendada para MTP: KV cache `q5_1` y draft cache `q8_0`; no ejecutar simultáneamente con un draft DFlash o DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTP-Paretrix | 4,2B | no disponible | GGUF multinivel (1,8-4,2 GiB) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | GGUF estandar | no disponible | Hugging Face |
| Llama 3.2 3B | 3,2B | 128K (segun modelo base) | GGUF estandar | Llama 3.2 Community License | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: la model card no publica benchmarks de tareas que permitan situar a NeoHorse-1-4B frente a Qwen3.5-4B o Llama 3.2 3B. La ventaja diferencial de esta distribución es el esquema Paretrix, que según las métricas publicadas reduce el tamaño entre un 10% y un 20% respecto a la cuantización estándar equivalente manteniendo KLD y PPL comparables o mejores.

## Limitaciones y advertencias

- No hay benchmarks de tareas publicados; el rendimiento real en código, matemáticas o agentes no está verificado de forma independiente.
- Las métricas PPL y KLD se midieron en un régimen concreto (contexto 4096×8, llama.cpp build 12420); pueden no extrapolarse a contextos largos o a otros runtimes.
- La licencia Apache 2.0 del repositorio de cuantización no garantiza que el modelo base TokenRhythm/NeoHorse-1-4B tenga la misma licencia; conviene verificar la del modelo original antes de uso comercial.
- La capa MTP se toma de Qwen3.5-4B; su licencia y condiciones deben revisarse por separado.
- Los niveles de cuantización agresivos (Pico-24pc, Femto-21pc) elevan la KLD por encima de 0,09 y el RMS Δp por encima del 8%, con degradación perceptible en top-p (86,5% y 83,1%).
- El módulo `mtp-lite32K` solo funciona con llama.cpp b13009 o superior; builds anteriores rechazan su cabeza de 32K.
- No debe combinarse la variante MTP con un draft DFlash o DSpark simultáneo.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera del inglés.
- Riesgo de alucinación inherente a un modelo de 4B sin datos de alineación publicados.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-4B-MTP-Paretrix-GGUF
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #29143 (tabla `d2t`, build b13009): no disponible como URL directa en la información proporcionada
- PR de llama.cpp #31372 (build b13024): no disponible como URL directa en la información proporcionada
