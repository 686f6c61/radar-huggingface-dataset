# primitive-ai/NemoChonk-Nano-95B-A7B-Preview-NVFP4A16

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4A16 es una cuantización NVFP4 del modelo mixto de expertos (MoE) mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por primitive-ai. El modelo base tiene 95.000 millones de parámetros totales con 7.000 millones activos por token, y esta variante redistribuye los pesos de los expertos enrutados de MXFP4 (escala de potencia de dos por cada 32 valores) a NVFP4 (escala E4M3 por cada 16 valores más una escala FP32 por matriz), un formato que los núcleos de las GPU RTX 50 y RTX PRO leen de forma nativa.

La relevancia de esta build es que permite ejecutar el modelo en GPUs de compute capability 12 (consumer Blackwell y RTX PRO), mientras que el motor de referencia de Mistral solo soporta Hopper y Blackwell de centro de datos. El repositorio incluye una receta de servicio completa en el directorio `sm120/` que construye una imagen Docker con un fork de vLLM de Mistral, un parche SM12x y FlashInfer 0.7.6.post1, con perfiles que ajustan el nivel de cuantización de las activaciones de los expertos (BF16 frente a 4 bits).

El modelo es multimodal (pipeline image-text-to-text), con soporte de razonamiento configurable (`reasoning_effort` con valores `low`, `high` y `max`), tool calling y decodificación especulativa MTP. El repositorio ocupa 66,2 GB y la licencia es mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal (linear-attention projections), atención dispersa (sparse attention) y MLPs densos; expertos enrutados y compartidos |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 65.536 tokens en la receta de servicio (`serve.sh`); no se indica la ventana máxima del modelo base |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por 16 valores y escala FP32 por matriz) en los expertos; FP8 en proyecciones de atención lineal, atención dispersa y MLPs densos; BF16 en `o_proj`, proyecciones latentes de expertos y expertos compartidos (perfil `mixed-a16`); perfiles alternativos: `a16` (todo BF16 en trunk), `w4a4-mixed`, `w4a4-fast`, `w4a4-bf16` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | Pesos cuantizados NVFP4 con escalas E4M3 y FP32; tamaño del repo 66,2 GB; librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B de parámetros totales y 7B activos por token. La arquitectura combina proyecciones de atención lineal, atención dispersa y MLPs densos, además de expertos enrutados y compartidos. Mistral entrenó los expertos enrutados como MXFP4 (valores E2M1 con una escala de potencia de dos por cada 32 valores) y no publicó pesos en BF16.

Esta variante de primitive-ai no reentrena el modelo: convierte los valores de los expertos de MXFP4 a NVFP4 (valores E2M1 con escala E4M3 cada 16 valores y escala FP32 por matriz) y deja el resto de tensores byte a byte idénticos a la release original. La conversión se verificó matriz a matriz: el 99,325 % de los bloques de expertos son bit-exactos frente a los valores MXFP4 de Mistral y la matriz con peor error tiene un error L2 relativo de 4,8×10⁻⁶.

La innovación técnica principal es el perfil `mixed-a16`: el motor de Mistral ejecuta los expertos con activaciones de 8 bits (W4A8), mientras que la ruta SM12x por defecto usa activaciones de 4 bits, lo que introduce 10,2×10⁻³ nats por token de deriva frente a la referencia BF16; `mixed-a16` reduce esa deriva a +1,2×10⁻³. El repositorio incluye además decodificación especulativa MTP (multi-token prediction) con 1 token borrador, un parche SM12x adaptado de la receta de DGX Spark de sojufx y un fork de vLLM de Mistral en el commit `16916ca`.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`reasoning_effort`: `low`, `high` por defecto, `max`).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Tool calling / function calling, con parsers `mistral` habilitados en la receta de servicio.
- Razonamiento separado del texto de respuesta (split reasoning) mediante parsers de Mistral.
- Razonamiento multi-paso y uso en agentes, con presupuesto de tokens de pensamiento (la suite de evaluación usa 16.384 tokens de presupuesto).
- Capacidad de abstención (abstain) medida en la suite de tool calling: 60,0 % en el perfil `mixed-a16`.
- Decodificación especulativa MTP para acelerar la generación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento con modo de pensamiento: el modelo permite ajustar `reasoning_effort` entre `low`, `high` y `max`, de modo que se puede usar `low` para consultas rápidas y `max` para problemas complejos de matemáticas o lógica, con un presupuesto de hasta 16.384 tokens de pensamiento.
- Agentes con tool calling en producción: la suite de 200 ítems de tool calling obtiene 78,0 de puntuación con 82,5 de precisión en llamadas y 60,0 de abstención, lo que lo hace adecuado para agentes que deben decidir cuándo llamar a una herramienta y cuándo no.
- Atención al cliente multimodal: al aceptar entrada de imagen y texto, puede gestionar conversaciones multi-turno con capturas de pantalla, documentos escaneados o fotos de producto, dentro de la ventana de 65.536 tokens configurada en `serve.sh`.
- Despliegue en estaciones de trabajo con RTX PRO 6000 Blackwell: la receta `sm120/` permite servir el modelo en una sola tarjeta de 96 GB con 126,5 tok/s en un solo stream y 1.136 tok/s con concurrencia 32, lo que encaja en entornos de desarrollo con GPU local en lugar de clústeres de centro de datos.
- Procesamiento de documentos largos con razonamiento: la ventana de 65.536 tokens y el modo de pensamiento permiten resumir o analizar contratos, informes o expedientes extensos en una sola pasada.
- Generación de código asistida por razonamiento: el modelo puede usarse en pipelines de CI/CD o en asistentes de IDE que requieren tool calling y razonamiento multi-paso, con la advertencia de que la evaluación de código no se ha publicado en la información disponible.
- Evaluación de conocimiento en dominios técnicos: la suite de conocimiento de 60 ítems (PQE) obtiene 88,3 puntos con el perfil `mixed-a16`, útil para tareas de respuesta a preguntas técnicas donde se prioriza la fidelidad sobre la velocidad.

## Benchmarks y rendimiento

Las mediciones se realizaron en una RTX PRO 6000 Blackwell (96 GB, driver 580.178). La deriva se mide como log-verosimilitud negativa adicional por token sobre 400 trazas de razonamiento generadas por el perfil `a16` (153.896 tokens de finalización, temperatura 0,6, top_p 0,95, top_k 20, límite de 3.072 tokens). El throughput usa MTP con 1 token borrador, pensamiento activado y 384 tokens generados por petición. PQE es un subconjunto de conocimiento de 60 ítems (un punto equivale a 1,7 %) y la suite de tool calling tiene 200 ítems.

| Perfil | Deriva vs `a16` (×10⁻³ nats/token) | tok/s @1 | tok/s @32 | Conocimiento (60) | Tool calls | Call | Abstain |
|---|---|---|---|---|---|---|---|
| `a16` | 0 (referencia) | 112,5 | 1.155 | no ejecutado | no ejecutado | no ejecutado | no ejecutado |
| `mixed-a16` | +1,2 | 126,5 | 1.136 | 88,3 | 78,0 | 82,5 | 60,0 |
| `w4a4-bf16` | +10,2 | 104,3 | 1.066 | 86,7 / 88,3 | 78,0 | 82,5 | 60,0 |
| `w4a4-mixed` | +10,4 | 115,0 | 1.110 | no ejecutado | no ejecutado | no ejecutado | no ejecutado |
| `w4a4-fast` | +17,2 | 131,5 | 1.129 | 86,7 | 77,5 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación con otros modelos no está disponible en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 66,2 GB, por lo que la inferencia requiere al menos ~70 GB de VRAM considerando pesos y overhead; la receta se probó en una RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta de referencia probada; las GPU RTX 50-series con compute capability 12 deberían ser compatibles con los núcleos NVFP4, aunque no se han probado en la información disponible. Las GPU Hopper y Blackwell de centro de datos son el objetivo del motor de referencia de Mistral, pero esta build SM12x está orientada a compute capability 12.
- Cabe en consumer GPU: no en tarjetas de 24 GB o 48 GB por el tamaño de los pesos (66,2 GB); se necesita una GPU de 80-96 GB o varias GPU.
- Opciones de despliegue: vLLM (fork de Mistral en el commit `16916ca` con el parche `nemochonk-sm12x.diff`), imagen Docker `nemochonk-rtx:sm120` construida con `build_image.sh`, servidor OpenAI-compatible en `127.0.0.1:8000` mediante `serve.sh`, FlashInfer 0.7.6.post1 y kernels Humming. La primera arrancada compila FlashInfer y Humming y tarda unos 5 minutos; la construcción de la imagen tarda unos 25 minutos.
- Latencia y throughput: 126,5 tok/s en un solo stream y 1.136 tok/s con concurrencia 32 para el perfil `mixed-a16`; 131,5 tok/s en un solo stream para `w4a4-fast`; 112,5 tok/s en un solo stream para `a16`. La re-puntuación de las mismas trazas en dos ejecuciones de un mismo perfil difiere en unos 0,3×10⁻³.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NVFP4A16 (esta build) | 95B totales / 7B activos | 65.536 tokens en la receta de servicio | 126,5 tok/s @1, 1.136 tok/s @32; PQE 88,3; tool calls 78,0 | mistral-5-ecosystem-open-weight-license | Hugging Face, repo de 66,2 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible en la información proporcionada | mistral-5-ecosystem-open-weight-license | Hugging Face; pesos MXFP4 sin BF16 |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; el modo de razonamiento con presupuesto de tokens puede aumentar el coste computacional sin garantizar corrección.
- Limitaciones de contexto o idioma: la ventana de 65.536 tokens es la configuración de la receta de servicio, no necesariamente el máximo del modelo base; los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license (etiqueta `other`) puede imponer condiciones para uso comercial; es necesario revisar el archivo `LICENSE.md` del repositorio antes de desplegar en producción.
- Dependencia de hardware específico: la receta SM12x solo se ha probado en una RTX PRO 6000 Blackwell; no hay garantía de funcionamiento en otras GPU de compute capability 12 ni en Hopper o Blackwell de centro de datos con esta build.
- Deriva de cuantización: los perfiles con activaciones de 4 bits (`w4a4-*`) introducen entre 10,2×10⁻³ y 17,2×10⁻³ nats/token de deriva frente a `a16`, lo que puede degradar tareas sensibles; se recomienda `mixed-a16` o `a16` para producción.
- Complejidad de despliegue: requiere construir una imagen Docker (~25 min), aplicar un parche a un fork de vLLM y compilar kernels FlashInfer y Humming (~5 min en el primer arranque); no es un despliegue estándar de `vllm serve`.
- Conversión de pesos: aunque el 99,325 % de los bloques son bit-exactos, existe un 0,675 % de bloques con diferencias menores (error L2 relativo máximo de 4,8×10⁻⁶), lo que puede afectar ligeramente la salida frente al modelo original.
- El modelo base no publica pesos BF16, por lo que no es posible comparar directamente contra una referencia de precisión completa de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/NemoChonk-Nano-95B-A7B-Preview-NVFP4A16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Web del autor: https://primitive.com
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Receta DGX Spark de sojufx (parche SM12x, Apache-2.0): https://github.com/sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark
