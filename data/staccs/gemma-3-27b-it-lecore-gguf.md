# staccs/gemma-3-27b-it-lecore-GGUF

## Resumen

`staccs/gemma-3-27b-it-lecore-GGUF` es una cuantizacion GGUF experimental del modelo `google/gemma-3-27b-it` de Google DeepMind, publicada por el usuario staccs bajo el formato de "open bake". El modelo base es un transformer denso de 27.009.346.304 parametros, con licencia Gemma y entrenado para generacion de texto conversacional en ingles. Esta version concreta redistribuye los pesos en dos ficheros cuantizados: `lecore-mix` (10,88 GiB) y `Q4_K_M` (15,41 GiB).

La relevancia de esta ficha es doble. Por un lado, permite ejecutar en local un modelo de 27B con calidad cercana a bf16 en GPUs de consumo de 24 GB (el fichero `lecore-mix` ocupa 10,88 GiB). Por otro, la model card documenta de forma inusualmente transparente el estado de un "bake" abierto: el autor retira afirmaciones previas sobre circuitos internos en los pesos y deja constancia de que las comprobaciones de integridad con el modelo base estan en estado "pending" por un error 403 al acceder al repositorio gated de Google.

El repositorio se actualizo en diciembre de 2026 y acumula 2.268 descargas. La cuantizacion `lecore-mix` es una mezcla de precisiones propietaria del autor, con un loader aun no verificado en llama.cpp, mientras que `Q4_K_M` funciona con el loader estandar de llama.cpp para arquitectura gemma3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura gemma3 en llama.cpp) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `lecore-mix` (10,88 GiB), `Q4_K_M` (15,41 GiB) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF |
| Tamano del repositorio | 31,3 GB |
| Modelo base | google/gemma-3-27b-it |
| Libreria | gguf |
| Pipeline | text-generation |
| Abliterado | no (base stock) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-27b-it`, un transformer denso de 27B parametros desarrollado por Google DeepMind. La model card de esta cuantizacion no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha oficial de `google/gemma-3-27b-it`.

La innovacion tecnica de este repositorio no esta en la arquitectura sino en el proceso de cuantizacion. El autor denomina `lecore-mix` a una mezcla de precisiones cuyo loader especifico no esta verificado en llama.cpp (el fichero se carga con el loader generico de gemma3, pero el autor advierte que el resultado no esta confirmado). El repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, y el autor indica explicitamente que el "circuit" no esta probado en los pesos de este commit. Las comprobaciones de integridad frente al modelo base (`stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant`) aparecen como "pending" porque el acceso al repositorio gated de Google devuelve un error 403.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat (`-it` en el nombre del modelo base).
- Razonamiento y matematicas: los benchmarks reportados incluyen GSM8K con un 89,0% en modo estricto y flexible sobre los primeros 100 problemas del conjunto de test.
- Conocimiento general: MMLU 5-shot reportado en 75,1% sobre un subconjunto de 10 preguntas por asignatura (57 asignaturas).
- Capacidades multilingues limitadas: la etiqueta de idioma del repositorio es unicamente `en`, aunque el modelo base Gemma 3 tiene soporte multilingue mas amplio.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el fichero `lecore-mix` de 10,88 GiB cabe en una GPU de 24 GB (RTX 3090, RTX 4090) y en un Mac de 36 GB, permitiendo ejecutar un modelo de 27B sin depender de la nube.
- Asistente conversacional en ingles: el modelo base es instruction-tuned y el repositorio incluye plantilla de chat, por lo que puede usarse en aplicaciones de chat multi-turno mediante Ollama o llama.cpp.
- Evaluacion de tecnicas de cuantizacion: el repositorio compara `lecore-mix` frente a una cuantizacion affine de 3 bits simulada, lo que lo hace util como banco de pruebas para investigar el impacto de esquemas de cuantizacion en modelos de 27B.
- Prototipado de pipelines de generacion de texto en entornos con VRAM limitada: con `Q4_K_M` (15,41 GiB) se puede servir el modelo en una GPU de 24 GB con margen para el contexto KV.
- Investigacion sobre integridad de pesos cuantizados: la model card documenta explicitamente las comprobaciones pendientes, lo que convierte al repositorio en un caso de estudio sobre trazabilidad de cuantizaciones.
- Despliegue en equipos con 128 GB de memoria unificada (Strix Halo): ambos ficheros caben holgadamente, permitiendo ejecutar el modelo con contextos largos.
- Educacion y experimentacion con llama.cpp, Ollama y LM Studio: el repositorio incluye instrucciones concretas para las tres herramientas.

## Benchmarks y rendimiento

Datos reportados por el autor con lm-eval-harness 0.4.9, ejecutado sobre los pesos publicados des-cuantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte que son subconjuntos y que cabe esperar ±2-4 puntos de ruido de muestreo.

| Modelo | MMLU (5-shot) | GSM8K estricto | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1% | 89,0% | 89,0% |
| stock 3-bit affine, grupo 64 (simulado) | 75,3% | 68,0% | 74,0% |

La comparativa muestra que la cuantizacion `lecore-mix` mantiene el rendimiento de MMLU practicamente identico al de una cuantizacion affine de 3 bits simulada, pero mejora notablemente GSM8K (89,0% frente a 68,0% estricto y 74,0% flexible). No se han publicado resultados de benchmarks del modelo base en bf16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: `lecore-mix` ocupa 10,88 GiB de pesos; `Q4_K_M` ocupa 15,41 GiB. Hay que sumar el espacio del contexto KV, que depende de la longitud de contexto configurada (no disponible en la informacion proporcionada).
- GPU recomendadas: el autor indica compatibilidad con builds de llama.cpp sobre HIP, Vulkan y Metal. Ambos ficheros caben en GPU de 24 GB (RTX 3090, RTX 4090, A6000) y en GPU de 36 GB.
- Cabe en consumer GPU: si, en RTX 3090/4090 de 24 GB con `lecore-mix` (10,88 GiB) y con `Q4_K_M` (15,41 GiB, con margen reducido para contexto). En un Mac de 36 GB el autor recomienda explicitamente `lecore-mix`.
- Opciones de despliegue: llama.cpp (loader estandar gemma3 para `Q4_K_M`; loader de `lecore-mix` sin verificar), Ollama (`ollama run hf.co/staccs/gemma-3-27b-it-lecore-GGUF:Q4_K_M`), LM Studio (buscar `staccs/gemma-3-27b-it-lecore-GGUF`). TensorFold para ROCm, MLX y MPS esta en PRs abiertos y sin tokens generados aun.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| staccs/gemma-3-27b-it-lecore-GGUF | 27,0B | no disponible | 75,1% (subconjunto) | 89,0% (subconjunto) | gemma | GGUF |
| google/gemma-3-27b-it | 27,0B | no disponible | no disponible | no disponible | gemma | safetensors |
| Cuantizacion affine 3-bit simulada (referencia del autor) | 27,0B | no disponible | 75,3% (subconjunto) | 68,0% / 74,0% | gemma | simulada |

No se dispone de datos de benchmarks del modelo base en bf16 ni de otras cuantizaciones comparables en la informacion proporcionada, por lo que la comparativa se limita a las cifras publicadas por el autor.

## Limitaciones y advertencias

- Estado del bake: el autor retira explicitamente las afirmaciones previas sobre circuitos internos en los pesos. Las comprobaciones de integridad frente al modelo base estan en estado "pending" por un error 403 al acceder al repositorio gated de Google, por lo que no hay verificacion independiente de que los pesos correspondan al modelo base.
- Loader de `lecore-mix` sin verificar: el autor advierte que el loader especifico de `lecore-mix` no esta confirmado en llama.cpp; solo `Q4_K_M` usa el loader estandar gemma3.
- Fichero huerfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que anade incertidumbre sobre el contenido del repo.
- Idiomas: la etiqueta de idioma es unicamente `en`; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribucion. Verificar antes de uso en produccion.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es inherente a los modelos de lenguaje de esta escala.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Benchmarks sobre subconjuntos: las cifras de MMLU y GSM8K provienen de subconjuntos reducidos (10 preguntas por asignatura, 100 problemas de GSM8K) con ±2-4 puntos de ruido de muestreo, por lo que no son directamente comparables con evaluaciones completas.
- Contexto: la longitud de contexto no esta documentada en la ficha de esta cuantizacion; debe consultarse en la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Radio del autor (enlazada en la model card): https://fullstacc.fun
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas homonimo sin relacion con este modelo.
