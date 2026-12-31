# NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q

## Resumen

`NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q` es una conversión cuantizada del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, preparada por el autor NeuralNotwerk para ejecutarse exclusivamente dentro de Glint Decision Server (`gds`), un servidor ligero orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado. No es un modelo de propósito general: el repositorio redistribuye los pesos re-codificados en formato `d1q` (códigos enteros de 8 y 4 bits y formatos de coma flotante reducida) con el objetivo de aprovechar las unidades de matriz entera de GPU Intel, AMD y NVIDIA, así como CPU y NPU.

El modelo base pertenece a la familia "decider" de Perplexity AI, orientada a tareas de decisión y clasificación; el pipeline declarado en Hugging Face es `text-classification`. La conversión mantiene el componente de visión sin cuantizar (`pplx-decider-flash-v1.3.vision.safetensors`), por lo que el soporte de imágenes depende de cargar ese archivo aparte. El repositorio ocupa 54,5 GB e incluye múltiples builds con distintos compromisos de precisión y velocidad; según la model card, la torre de lenguaje contiene 200 matrices (almacenadas como 208 capas lineales) re-codificadas a 8 y 4 bits.

Su relevancia ahora es acotada pero específica: permite ejecutar un modelo de decisión grande sobre hardware de matriz entera no convencional, con calibración GPTQ frente a estadísticas de activación reales y código de inferencia propio. La licencia Apache 2.0 facilita el uso comercial, aunque la dependencia de `gds` limita la portabilidad a vLLM, llama.cpp u otros runners estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `perplexity-ai/pplx-decider-flash-v1.3`; la model card menciona capas de atención y secciones `gdn_in`/`gdn_out` por bloques L0-L31) |
| Parametros totales | no disponible (la model card indica 200 matrices del modelo de lenguaje, almacenadas como 208 capas lineales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `d1q`: int8 x int8 (w8a8), int4 x int8 (w4a8), int4 x int4 (int4, int4-all), FP8 E4M3, MXFP8 (escala potencia de 2 cada 32), NVFP4 (no probado en hardware) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`*.d1q.safetensors`) y `release/` con archivos originales que lee `gds` |

Builds incluidos y tamaño:

| Archivo | Descripcion | Tamano |
|---|---|---|
| `pplx-decider-flash-v1.3-w8a8.d1q.safetensors` | pesos y activaciones int8 | 6,13 GB |
| `pplx-decider-flash-v1.3-w4a8.d1q.safetensors` | pesos int4, activaciones int8 | 4,35 GB |
| `pplx-decider-flash-v1.3-int4.d1q.safetensors` | int4 x int4 con secciones críticas en int8 | 5,34 GB |
| `pplx-decider-flash-v1.3-int4-all.d1q.safetensors` | int4 x int4 en todas las matrices | 4,35 GB |
| `pplx-decider-flash-v1.3-fp8.d1q.safetensors` | FP8 E4M3 x FP8 | 6,13 GB |
| `pplx-decider-flash-v1.3-mxfp8.d1q.safetensors` | MXFP8 x FP8 | 6,24 GB |
| `pplx-decider-flash-v1.3.vision.safetensors` | torre de visión y proyector sin cuantizar | no disponible |

## Arquitectura y entrenamiento

La model card solo describe la conversión, no el entrenamiento del modelo base. Según esa información, las 200 matrices del modelo de lenguaje (208 capas lineales) se re-codifican como códigos enteros de 8 y 4 bits o formatos de coma flotante reducida. Todos los builds están calibrados: GPTQ resuelve cada código de peso frente a estadísticas de activación procedentes de peticiones reales, y las escalas de peso son resultado de una búsqueda sobre esas mismas estadísticas, sin redondeo directo. En los archivos enteros se calibra además un factor de paso por matriz para las entradas; en los archivos de coma flotante, el factor de paso por fila se calcula en tiempo de ejecución a partir del máximo de la fila, y los pesos se resuelven contemplando el ruido que introduce ese cálculo.

El build `int4` aplica una división de precisión: 44 % del trabajo de multiplicación en int4 x int4, que ocupa el 15 % del archivo (salida feed-forward en L9-L31 y entrada feed-forward en L10-L31), y el 56 % restante en int8 x int8 (28 capas de salida y 28 de entrada `gdn`, entradas feed-forward en L0-L9 y salidas en L0-L8, más entradas y salidas de atención en L3, L7, L11, L15, L19, L23, L27 y L31). Esto sugiere una estructura por bloques con 32 capas numeradas de L0 a L31, pero ni el tipo de bloque ni el tamaño de los parámetros aparecen en la información disponible.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: la model card indica que `gds` contesta preguntas de tipo `noul`, `choice` y `score`.
- Clasificación de texto: el pipeline declarado en Hugging Face es `text-classification`.
- Procesamiento de imágenes: el repositorio incluye una torre de visión y su proyector sin cuantizar, necesaria solo si se usan imágenes.
- Ejecución nativa en unidades de matriz entera en hardware Intel (SYCL), AMD (HIP), NVIDIA (CUDA hasta Ada), CPU, Vulkan y Apple Metal, según la tabla de la model card.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento en la información disponible.
- El modelo "solo funciona en Glint", por lo que las capacidades efectivas son las que ese servidor expone.

## Casos de uso

- Enrutado y clasificación de peticiones dentro de un servicio propio: utilizando el pipeline `text-classification` y las preguntas `choice`, el modelo puede decidir a qué categoría o handler pertenece una entrada antes de despacharla; `pplx-decider-v1.3-Glint-d1q` es adecuado porque expone pesos int8 y FP8 de solo 6,13 GB que caben en GPU de consumo o en CPU.
- Puntuación (`score`) de candidatos generados por otro modelo: el servidor puede recibir varios textos y devolver una puntuación tipada para reordenar respuestas, con la ventaja de que el build w8a8 mantiene las respuestas en un 0,5 % de casos cambiados frente al modelo en float32 (1 de 185) y con una media de desviación de 0,0073.
- Servicios de decisión sobre estado en equipos sin GPU: el build w8a8 funciona en CPU con 74 tokens/s sin cambios en las respuestas medidas, lo que sirve para validar y operar el modelo en máquinas modestas.
- Despliegue en PC con GPU Intel o AMD mediante SYCL o HIP: el w8a8 alcanza 5.347 tokens/s en SYCL y 7.158 tokens/s en HIP con nativas y cero cambios observados, útil para servidores de decisión de baja latencia.
- Despliegue en NVIDIA hasta Ada con CUDA: el w8a8 llega a 9.006 tokens/s de forma nativa, y el int4 x int4 completo a 1 cambio de 185 durante una ejecución medida, adecuado para entornos donde se requiere agregar decisiones dentro de un pipeline GPU existente.
- Evaluación de cuantización en hardware heterogéneo: el repositorio ofrece seis builds con su desviación respecto a float32, por lo que serve para decidir qué formato usar según la precisión tolerada y el hardware disponible (por ejemplo, MXFP8 con 6,24 GB y 0,5 % de cambios, o int4 x int8 con 4,35 GB pero marcado "fuera de nuestros límites").
- Integración de decisiones con imagen: cargando el archivo de visión sin cuantizar junto al build de lenguaje, un servidor puede recibir una imagen y un estado y responder preguntas tipadas sobre ella.
- Pruebas de compresión GPTQ para otros modelos: `RECIPE.md` documenta los comandos empleados, útil como referencia interna de un equipo que quiera replicar el proceso en modelos propios.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. Lo único que reporta es la desviación de respuestas frente a float32 en una ejecución de 185 casos ("Worst run": media / percentil 99 / mayor valor, y número de respuestas cambiadas) junto con tasas de tokens por segundo en algunas plataformas:

| Build | Media / p99 / maximo | Respuestas cambiadas de 185 | Tasa observada |
|---|---|---|---|
| w8a8 | 0,0073 / 0,049 / 0,054 | 1 (0,5 %) | CPU 74 tok/s; SYCL 5.347 tok/s; HIP 7.158 tok/s; CUDA hasta Ada 9.006 tok/s; Vulkan Intel 2.843 tok/s; Vulkan AMD 2.799 tok/s; Vulkan NVIDIA 3.185 tok/s (1 cambiada) |
| w4a8 | 0,0170 / 0,260 / 0,307 | 3 (1,6 %), fuera de los límites admitidos | SYCL 3 cambios; otros sin probar |
| int4 (int4 x int4 con secciones int8) | 0,0251 / 0,198 / 0,224 | 1 (0,5 %), fuera de los límites admitidos | SYCL 1 cambio; otros sin probar |
| int4-all | 0,0809 / 0,497 / 0,522 | 12 (6,5 %), fuera de los límites admitidos | SYCL 12 cambios; otros sin probar |
| fp8 (E4M3) | 0,0060 / 0,049 / 0,068 | 0 (0,0 %) | SYCL (a float16) 0 cambios; otros sin probar |
| mxfp8 | 0,0063 / 0,054 / 0,066 | 1 (0,5 %) | datos completos no disponibles |

Nota: "fuera de nuestros límites" es una declaración del autor sobre la distancia admisible respecto al modelo en float32; los archivos se incluyen igualmente.

## Requisitos de hardware

- VRAM estimada: entre 4,35 GB (w4a8 e int4-all) y 6,24 GB (mxfp8) para los pesos y las activaciones con las escalas incluidas, sin contar el archivo de visión.
- GPU recomendadas: NVIDIA desde Ada o anterior con CUDA (w8a8 nativo, 9.006 tok/s), Intel con SYCL (5.347 tok/s en w8a8) y AMD con HIP (7.158 tok/s en w8a8). Blackwell tiene soporte nativo para NVFP4 e int4, pero el autor indica que nunca lo ha ejecutado en esa plataforma.
- Cabe en GPU de consumo: los builds de 4,35 a 6,24 GB son compatibles con tarjetas de 8 GB en adelante, aunque la model card no da cifras de rendimiento para esas tarjetas concretas; el build w8a8 en CPU también funciona.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), compilado para CPU, SYCL, HIP, CUDA, Vulkan y Metal. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los únicos datos son 74 tokens/s en CPU, 2,8-3,2 k tok/s en Vulkan, 5,3 k en SYCL, 7,2 k en HIP y 9,0 k en CUDA (hasta Ada) para w8a8; para el resto de builds no hay cifras completas. Rockchip RK3588 (NPU), Metal y NVFP4 aparecen como no probados.

## Comparativa con modelos similares

No hay datos de benchmarks públicos que permitan comparar rendimiento con modelos de la misma categoría. A continuación se comparan las alternativas más cercanas identificables en la información disponible:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q` (este) | no disponible (200 matrices re-codificadas) | no disponible | solo métricas de desviación y tasa de tokens | Apache 2.0 | Hugging Face; solo Glint |
| `perplexity-ai/pplx-decider-flash-v1.3` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de decisión genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia total de Glint Decision Server: el propio autor declara que "solo funciona en Glint", de modo que no se puede cargar en frameworks habituales sin re-convertir.
- Los builds marcados "fuera de nuestros límites" (w4a8, int4 e int4-all) producen respuestas más alejadas del float32 de referencia: 3 cambios de 185 en w4a8, 1 en int4 y 12 en int4-all (6,5 %). El build int4-all es el de menor fidelidad observada.
- Gran parte de las combinaciones hardware/formato no están probadas: Metal, Rockchip RK3588, Vulkan con int4, CUDA con int4 y varios formatos FP8 no tienen medición publicada. El autor señala explícitamente que NVFP4 nunca se ha ejecutado en Blackwell.
- En w4a8, int4 e int4-all, las plataformas AMD (HIP) y Apple Metal ensanchan los datos a int8 en lugar de ejecutar de forma nativa.
- La torre de visión se distribuye sin cuantizar y no se documenta su tamaño ni el modelo que la acompaña, por lo que el consumo total de memoria en modo imagen no se puede estimar con los datos disponibles.
- No hay información publicada sobre idiomas soportados, sesgos, riesgo de alucinación, longitud de contexto ni comportamiento fuera del dominio de decisión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `perplexity-ai/pplx-decider-flash-v1.3` antes de producción, dado que la información disponible no las detalla.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 28 de diciembre de 2026 y actualizado el 30) sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Información de benchmark adicional: no disponible
