# oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA

## Resumen

Gemma-4-E2B-it-SoloSpec-LoRA es un adaptador LoRA de 34,1 MiB desarrollado por oneiron-dev que convierte el modelo google/gemma-4-E2B-it en un "drafter" utilizable con la técnica SoloSpec de NVIDIA para decodificación especulativa en una sola pasada. El adaptador se activa durante la fase de generación de borradores y se desactiva durante la verificación dentro de un mismo bucle de 16 filas, con visibilidad raíz (*root-only*) del borrador, todo ello sin cargar un segundo modelo en memoria.

El adaptador se distribuye con un runner CUDA temporal para RTX 4090 (W4A16, greedy, un único usuario, respuestas de hasta 64 tokens), y según las métricas declaradas por el autor logra 529,79 tok/s end-to-end frente a 397,28 tok/s sin el adaptador (1,33x), y 585,02 tok/s en decode frente a 425,79 tok/s (1,37x), con 1,5072 tokens aceptados de media por ronda.

Su relevancia práctica es acotada pero directa para quien quiera aprovechar un stack de decodificación especulativa sin presupuesto de VRAM para un modelo drafter separado: el pico de memoria del conjunto (adaptador + pesos base W4A16 + cachés KV + head + runner) fue de 10.806 MiB en una tarjeta de 24 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre google/gemma-4-E2B-it (revisión 4adf15748de9e1a0097b6274cee9c15836c41c37), orientado a drafter SoloSpec |
| Parametros totales | 34,1 MiB en F32 (adaptador); parámetros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor solo valida respuestas de hasta 64 tokens nuevos y no prueba contextos largos) |
| Tipos de cuantizacion | Base W4A16 (weights 4-bit, activations 16-bit) en el runner de referencia; adaptador en F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), más un runner CUDA incluido en el repositorio |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT/LoRA (`library_name: peft`) de tipo LoRA combinado (v2: `o_proj`-only, rango 64) que se inyecta sobre el modelo base Gemma 4 E2B instruct. La utilización es la de SoloSpec, un método de NVIDIA para decodificación especulativa en una sola pasada: el modelo base "adivina hacia delante" con el adaptador activado y verifica las conjeturas anteriores con el adaptador desactivado dentro de una misma pasada de 16 filas, usando visibilidad raíz del borrador y un árbol de predicción `P=(1,2)`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si hubo RLHF o DPO; el autor únicamente declara que el adaptador solo sirve para la revisión exacta indicada del modelo base y que nunca debe fusionarse (*merge*) con los pesos base, porque las filas de verificación deben ejecutarse con el adaptador desactivado. Tampoco se documenta qué librerías upstream soportan el adaptador: según el autor, llama.cpp, vLLM, SGLang y mlx-lm no incluyen solo-spec de SoloSpec para Gemma 4 E2B a fecha de 23 de diciembre de 2026, de ahí el runner CUDA propio.

## Capacidades

- Decodificación especulativa en una sola pasada junto con el modelo base Gemma 4 E2B (activando y desactivando el adaptador dentro del mismo bucle, sin segundo modelo drafter).
- Generación de texto con decodificación greedy, un solo usuario, batch = 1, hasta 64 tokens nuevos.
- Prefill y decoce completos dentro del runner CUDA W4A16 (el autor informa de 529,79 tok/s end-to-end incluyendo prefill; 585,02 tok/s solo en decode).
- Se evaluó sobre un panel de 581 prompts held-out (541 IFEval, 20 HumanEval, 20 GSM8K), aunque el adaptador no añade capacidades nuevas al modelo base más allá de la generación acelerada.
- No soporta (según el autor, "skip this adapter"): sampling no determinista, varios usuarios simultáneos, contextos largos, modo thinking, entradas de imagen ni audio, ni GPU distinta de la RTX 4090.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el adaptador declara únicamente inglés).

## Casos de uso

- Aceleración de inferencia local en una RTX 4090: el adaptador permite pasar de ~397 tok/s a ~530 tok/s end-to-end en un único usuario greedy, aprovechando la VRAM libre de la tarjeta (10.806 MiB de pico sobre 24 GiB) sin levantar un segundo modelo drafter.
- Benchmarking de métodos de decodificación especulativa: el panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) y las métricas acept_len, throughput y speedup permiten replicar experimentos de SoloSpec sobre Gemma 4 E2B, comparando variantes de LoRA (r, proyecciones objetivo, árbol de predicción P).
- Investigación en ruido de verificación: la propiedad de 0/581 diferencias frente al propio camino greedy sin adaptador lo hace útil para medir coste de la clase de métodos que condicionan el logit de aceptación sin cambiar el token emitido, y para testear a posteriori compatibilidades con kernels de cuantización.
- Generación batch-1 determinista en producción de bajo paralelismo: tareas como autocompletado controlado, dictados cortos, respuestas de hasta 64 tokens o generación de estructura JSON simple se benefician de la velocidad extra siempre que la GPU sea una RTX 4090.
- Prototipado en entornos alquilados: al estar validado en un host Salad low tier (Ryzen 7 8840U, 16 CPUs, RTX 4090), es directamente aplicable a pipelines experimentales sobre infraestructura cloud alquilada.
- Validación de adaptadores LoRA de decodificación en investigación de aceleración: útil como punto de referencia para trabajar en la integración futura de SoloSpec en motores como vLLM o llama.cpp, sirviendo el runner como oráculo de corrección.
- Evaluación de cuantización W4A16 frente a BF16/cuBLAS: aunque el autor entrega solo comparaciones de su propio runner contra su propio camino greedy, sirve como base para diseñar campañas de medida de cuantización a posteriori.

## Benchmarks y rendimiento

Resultados declarados por el autor en su model-index (`verified: false`), sobre un panel de 581 prompts held-out (541 IFEval, 20 HumanEval, 20 GSM8K), greedy, single user, batch 1, respuestas hasta 64 tokens nuevos, RTX 4090 en host Salad low tier, runner CUDA W4A16:

| Métrica | Valor con SoloSpec LoRA | Valor sin adaptador | Speedup |
|---|---|---|---|
| End-to-end throughput (tok/s) | 529,79 | 397,28 | 1,3335x |
| Decode throughput (tok/s) | 585,02 | 425,79 | 1,3740x |
| Tokens aceptados de media por ronda | 1,5072 | — | — |
| Coincidencia de tokens | 0 diferencias sobre 581 prompts (gap máximo 0,0 nats, peor rango 1) | — | — |
| Pico de VRAM | 10.806 MiB | — | — |

Notas: v2 (24 de diciembre de 2026) mejora un +6,10% end-to-end sobre v1 (1,2568x → 1,3335x) con LoRA `o_proj`-only rango 64, `root_only` y árbol `P=(1,2)`. Los datos comparan el runner consigo mismo; no se compara con otros motores ni con BF16.

## Requisitos de hardware

- VRAM estimada: 10.806 MiB de pico en el runner de referencia (adaptador F32 34,1 MiB + pesos base W4A16 + cachés KV + head + runner) sobre una tarjeta RTX 4090 de 24 GiB.
- GPU recomendada: NVIDIA GeForce RTX 4090. El autor advierte explícitamente que otras GPU no han sido probadas ("skip this adapter if you need ... a GPU other than an RTX 4090").
- Compatibilidad con GPU de consumo: sí, en una RTX 4090; no hay datos para 4080, 4070, A100, H100 ni otros modelos.
- Opciones de despliegue: runner CUDA incluido en el repositorio (ejecutado con `infer.py` tras descargar el adaptador y verificar `SHA256SUMS`); no hay soporte upstream en llama.cpp, vLLM, SGLang ni mlx-lm a fecha de 23 de diciembre de 2026.
- Latencia y throughput: 529,79 tok/s end-to-end (con prefill) y 585,02 tok/s en decode, greedy, batch 1, hasta 64 tokens nuevos, en el host indicado.
- Nota de descarga: el `hf download` descarga el adaptador LoRA (34,1 MiB) y el runner CUDA, pero no los pesos base de Gemma 4 E2B, que deben cachearse aparte desde `google/gemma-4-E2B-it`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA (este) | LoRA drafter sobre Gemma 4 E2B | 34,1 MiB (LoRA), base no disponible | no disponible | 529,79 tok/s E2E y 585,02 tok/s decode (RTX 4090, W4A16, greedy, 581 prompts) | Apache 2.0 | Hugging Face, runner CUDA manual |
| google/gemma-4-E2B-it (base, sin adaptador) | Modelo base instruct | no disponible | no disponible | 397,28 tok/s E2E y 425,79 tok/s decode en el mismo runner (según el autor) | no disponible en la ficha | Hugging Face |
| Drafters SoloSpec genéricos / otros adaptadores de decodificación especulativa | LoRA/PEFT u otros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establece comparativas cuantitativas con otros adaptadores o métodos de decodificación especulativa como EAGLE, Medusa o drafters separados.

## Limitaciones y advertencias

- Acotado a greedy con un solo usuario, batch 1, respuestas de hasta 64 tokens nuevos y sin contextos largos: el autor recomienda evitar el adaptador si se requiere sampling, múltiples usuarios, contextos extensos, modo thinking, imagen o audio.
- Atado a una revisión concreta del modelo base (`google/gemma-4-E2B-it`, revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`): no funciona con otras versiones.
- No fusionar el LoRA con los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado; fusionarlo rompe la semántica de SoloSpec.
- Validado únicamente en una NVIDIA GeForce RTX 4090 sobre un host alquilado (Salad low tier, Ryzen 7 8840U, 16 CPUs); el comportamiento en otras GPU y configuraciones es desconocido.
- Idiomas: solo inglés; sesgos concretos (sociales, culturales, de género o dialectales) no documentados, aunque heredados del modelo base.
- Riesgo de alucinación: no evaluado por el autor; solo se reporta coincidencia exacta de tokens frente a su propio runner sin adaptador sobre 581 prompts, implementaciones de terceros no se han validado.
- Resultados no verificados (`verified: false` en el model-index) y obtenidos con el propio runner del autor, no con un motor upstream; la cifra de 0/581 coincidencias no garantiza nada fuera del panel probado.
- Dependencia de un método propietario de NVIDIA (SoloSpec) y de un runner CUDA temporal sin soporte upstream en llama.cpp, vLLM, SGLang o mlx-lm a la fecha de publicación.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base google/gemma-4-E2B-it no se detallan en la ficha y deberían revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA
- Repositorio del adaptador y runner: https://huggingface.co/oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA (contiene `infer.py`, `SHA256SUMS` y `oneiron-release.json`)
- Metadatos JSON de la release: https://huggingface.co/oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Implementación de SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
