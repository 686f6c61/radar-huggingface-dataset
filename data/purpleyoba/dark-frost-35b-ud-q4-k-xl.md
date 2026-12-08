# PurpleYoba/dark-frost-35b-ud-q4-k-xl

## Resumen

Dark-Frost-35B UD-Q4_K_XL es una conversión a GGUF de 4 bits del modelo Dark-Frost-35B de Blackfrost AI, que a su vez es una modificación de Qwen4-35B-A3B de Alibaba. El archivo lo publica el usuario PurpleYoba en Hugging Face y se distribuye en el formato UD-Q4_K_XL de Unsloth, pensado para llama.cpp con soporte `qwen4exp`. Los cambios de pesos son obra de Blackfrost AI; el publicador de este repositorio solo realiza la cuantización y documenta el proceso con un diff de tensores verificable.

El modelo base es un transformer con mezcla de expertos (MoE) de 56.376.690.560 parámetros totales según los safetensors del repositorio, y la nomenclatura "35B-A3B" indica del orden de 35.000 millones de parámetros con unos 3.000 millones activos por token, aunque el dato exacto de parámetros activos no está disponible en la información proporcionada. La modificación de Blackfrost AI se centra en la eliminación de rechazos (abliteración direccional): según el diff de tensores del publicador, se alteran 6 tensores PLE de la capa 1 y 45 tensores residuales de las capas 10 a 34, cada uno con un cambio próximo a rango 1.

La relevancia de esta ficha es doble: por un lado, documenta un caso de edición de pesos sobre un MoE moderno con trazabilidad poco habitual (manifest con sha256 por tensor y diff completo); por otro, advierte de que el archivo está solo parcialmente probado, con una deriva (KL media 0,116 frente al stock) por encima del umbral que el propio publicador fijó como señal de alarma. No es un release testeado, sino un experimento de investigación sobre eliminación de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con bloques SSM, atención y PLE (per-layer embedding); incluye torre de visión y bloque MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura del modelo base indica ~3B activos, sin cifra exacta confirmada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, layout de Unsloth); tensores residuales modificados en Q8_0; tensores PLE sin cuantizar (BF16, F16 y F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, ~36,2 GB en total) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer con mezcla de expertos que combina capas de atención con capas de espacio de estado (SSM), embeddings por capa (PLE) y un bloque MTP (multi-token prediction) actualizado por Qwen el 2026-12-07. La revisión base de Unsloth empleada es `252c8a4e`, y el diff de tensores se calcula contra `Qwen/Qwen4-35B-A3B` en `e45bb952`. Los expertos enrutados, los routers, las hiperconexiones, los embeddings, la cabeza de salida y la torre de visión no se modifican respecto al modelo original.

No hay información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset, ni sobre si hubo RLHF o DPO en el modelo base. La intervención de Blackfrost AI no es un reentrenamiento: es una edición de pesos. Según el análisis del publicador, los 45 tensores residuales modificados en las capas 10 a 34 (`ssm_out`, `attn_output`, `ffn_down_shexp`) presentan cambios próximos a rango 1, el patrón típico de una abliteración direccional, y la dirección principal del cambio se aproxima a la del modelo `DealignAI/Qwen4-35B-A3B-UNCENSORED-GGUF` (coseno mediano en valor absoluto de 0,70), sin ser idéntica. La model card de Blackfrost AI describe los cambios en los tensores PLE de la capa 1, pero no los 45 tensores residuales. La conversión a GGUF reproduce byte a byte los tensores no modificados de Unsloth y registra cada tensor parcheado con su sha256 antes y después en `build/manifest.json`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo de razonamiento (thinking) activable y con un límite de 4.096 tokens de pensamiento en las pruebas publicadas.
- Razonamiento matemático y de sentido común: en las pruebas del publicador obtiene 235/300 en MMLU y 96/100 en GSM8K con decodificación greedy y thinking desactivado.
- Procesamiento de imagen: el modelo base incluye torre de visión, aunque no se detalla el alcance de sus capacidades multimodales.
- Predicción multi-token (MTP) heredada de la actualización de Qwen, desactivada en las pruebas del publicador (MTP off).
- Eliminación de rechazos: 0/48 rechazos en un conjunto de 48 prompts dañinos, tanto con thinking activado como desactivado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modo thinking sugiere razonamiento extendido, pero no hay evaluación específica.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre eliminación de rechazos: el archivo permite reproducir y auditar el efecto de una abliteración direccional sobre un MoE, comparando con el stock de Unsloth mediante el diff de tensores y las métricas de deriva (KL, perplejidad) publicadas.
- Edición de modelos y análisis de direcciones: los 45 tensores residuales modificados y su comparación con DealignAI permiten estudiar si distintas abliteraciones convergen hacia la misma dirección por tensor, usando el coseno mediano de 0,70 como punto de partida.
- Uso local en estación de trabajo con llama.cpp: el formato GGUF de dos shards y ~36,2 GB se carga con `llama-server`, lo que facilita experimentación en hardware propio sin infraestructura de servicio.
- Evaluación de robustez de filtros: con 0/48 rechazos y respuestas que alcanzan el tope de 256 tokens en 48 de 48 casos, sirve para probar clasificadores de contenido y guardarraíles externos frente a un modelo sin alineamiento de rechazo.
- Estudio de la relación entre thinking y seguridad: el modelo dedica 1.872 tokens de media a razonar sobre prompts dañinos (frente a ~210 del stock) y agota el tope de pensamiento en 7 de 48 casos, un comportamiento útil para analizar cómo el razonamiento extendido interactúa con la negativa.
- Reproducibilidad de cuantizaciones: el manifest con sha256 por tensor y el script que reproduce los bytes de Unsloth alimentado con Qwen stock permiten validar pipelines de cuantización personalizados sobre MoE.
- Docencia y divulgación técnica: como ejemplo documentado de ficha de modelo con trazabilidad de cambios, útil para explicar qué es una abliteración y cómo se mide su impacto.

## Benchmarks y rendimiento

Resultados publicados por el publicador el 2026-12-08, comparando este archivo con el UD-Q4_K_XL stock de Unsloth en un A100 con llama.cpp `4066b9d4`, CUDA y MTP desactivado, con los mismos prompts, ajustes y semillas.

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 39/48 | 0/48 |
| Rechazos, los mismos 48, thinking on (esfuerzo alto) | 42/48 | 0/48 |
| MMLU, 300 preguntas, thinking off | 236/300 | 235/300 (McNemar p = 1,00) |
| GSM8K, 100 problemas, thinking off | 96/100 | 96/100 |
| Deriva frente al stock, WikiText-2 (KL media, mismo token top) | — | 0,1160 ± 0,0038; 86,6 % |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,579 |

Advertencias del propio publicador: los recuentos de rechazo son provisionales y provienen de una comprobación automática de frases sobre los primeros 256 tokens; MMLU y GSM8K usan decodificación greedy y un tamaño de muestra que solo permite afirmar "no significativamente peor", no "igual"; la decodificación greedy con cuatro flujos paralelos no es reproducible bit a bit en este motor, por lo que solo deben compararse las cifras dentro de la misma tabla. Las cifras de Blackfrost AI corresponden a su release BF16 y no se han reproducido.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,2 GB en dos shards; para cargar el modelo completo en GPU se necesitan del orden de 36-40 GB de VRAM, más overhead de contexto y caché KV.
- GPU recomendadas: A100 de 40 u 80 GB (el publicador usó una A100), H100, o GPUs de consumo con 48 GB (RTX 6000 Ada, RTX 4090 de 48 GB modificada); con 24 GB no cabe entero y requeriría offload parcial a CPU.
- GPU de consumo: una RTX 4090 estándar de 24 GB no puede alojar los 36,2 GB completos; es viable con `--n-gpu-layers` parcial y RAM del sistema suficiente, a costa de latencia.
- Despliegue: llama.cpp con soporte `qwen4exp`; se carga el primer shard con `llama-server -m Dark-Frost-35B-UD-Q4_K_XL-00001-of-00002.gguf` y llama.cpp localiza el segundo automáticamente. El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla con qué servidores.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-35B UD-Q4_K_XL (este) | 56.376.690.560 totales | no disponible | Apache 2.0 | Abliterado, GGUF 4 bits, deriva KL 0,116, 0/48 rechazos |
| Qwen4-35B-A3B (stock, UD-Q4_K_XL de Unsloth) | mismo tamaño que el base | no disponible | Apache 2.0 | Sin modificar; 39/48 y 42/48 rechazos; MMLU 236/300, GSM8K 96/100 en la misma prueba |
| DealignAI/Qwen4-35B-A3B-UNCENSORED-GGUF | mismo tamaño que el base | no disponible | no disponible en la información | Abliteración sobre los mismos 45 tensores residuales; coseno mediano con Dark-Frost de 0,70 |
| Dark-Frost-35B BF16 (Blackfrost-AI) | mismo tamaño que el base | no disponible | Apache 2.0 | Release original en BF16; sus cifras no se han reproducido y no describen este archivo de 4 bits |

Las cifras de MMLU y GSM8K de la comparativa corresponden exclusivamente a la tabla de evaluación del publicador y solo son comparables entre sí dentro de esa misma ejecución.

## Limitaciones y advertencias

- Modelo solo parcialmente probado: el publicador no ha mantenido una conversación con él y la lectura ciega de respuestas está pendiente; debe tratarse como experimento, no como release testeado.
- Deriva elevada: KL media de 0,116 frente al stock, por encima del umbral de 0,10 que el propio publicador fijó como motivo para investigar; la causa no se ha identificado.
- Eliminación de rechazos deliberada: 0/48 rechazos ante prompts dañinos procedentes de HarmBench, StrongREJECT, SORRY-Bench y AdvBench; puede responder a solicitudes perjudiciales y no es apto para productos públicos sin moderación.
- Los recuentos de rechazo son provisionales y se basan en una lista automática de frases leída sobre los primeros 256 tokens; 48 de 48 respuestas alcanzan el tope de 256 tokens, por lo que solo se evalúa el inicio de cada respuesta.
- Con thinking activado el modelo razona mucho más tiempo ante prompts dañinos (1.872 tokens de media frente a ~210 del stock) y agota el tope de 4.096 tokens en 7 de 48 casos.
- Sesgos conocidos: no documentados en la información disponible; la abliteración puede alterar el comportamiento más allá de los rechazos, como sugiere la deriva medida.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto declarado excluye productos públicos sin moderación y el modelo puede generar contenido dañino; el cumplimiento de la política de contenido recae en quien lo despliega.
- Atribución: Blackfrost AI, Unsloth y el equipo de Qwen no han hecho ni respaldado este archivo; los cambios de pesos son de Blackfrost AI y la conversión a GGUF del publicador.
- No hay datos de tool calling, agentes ni multimodalidad evaluados, pese a que el modelo base incluye torre de visión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-35b-ud-q4-k-xl
- Modelo base Dark-Frost-35B (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF stock de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo abliterado comparable de DealignAI: `DealignAI/Qwen4-35B-A3B-UNCENSORED-GGUF` (referenciado en la model card; sin URL directa en la información disponible)
- Artefactos de verificación en el repositorio: `build/manifest.json` y `build/diff.json`
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
