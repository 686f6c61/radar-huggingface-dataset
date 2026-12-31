# NeuralNotwerk/d3-edge-Glint-d1q

## Resumen
d3-edge-Glint-d1q es una versión cuantizada del modelo base vllm-sr/d3-edge, publicada por NeuralNotwerk el 28 de diciembre de 2026. Su finalidad no es servir como modelo de lenguaje autónomo, sino funcionar como motor de decisión (decision-model) dentro del Glint Decision Server (gds), un servidor ligero que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado y que solo ejecuta este formato. Los pesos están re-codificados en los formatos `d1q` del servidor, tanto enteros (int8, int4) como de coma flotante pequeña (FP8 E4M3, MXFP8), con calibración mediante GPTQ.

El repositorio ocupa 12,4 GB e incluye varias variantes de cuantización del backbone de lenguaje (78 matrices re-codificadas como 84 lineares enteras) más `d3-edge.vision.safetensors`, la torre de visión y su proyector copiados sin cuantizar del original. La variante recomendada de partida es `d3-edge-w8a8.d1q.safetensors` (1,26 GB), la única documentada como "runs cleanly" y "native" en las principales plataformas. Su relevancia actual reside en que permite ejecutar decisiones tipificadas en hardware matricial entero de Intel, AMD, NVIDIA, Apple Metal o NPU Rockchip, con rendimientos declarados de hasta decenas de miles de tokens por segundo en GPU.

La arquitectura subyacente combina atención con bloques GDN (`gdn_in`/`gdn_out`), atención clásica y capas feed-forward por niveles (L0-L11). No se dispone de especificaciones de parámetros totales, longitud de contexto ni idiomas, y la licencia Apache 2.0 permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer con bloques GDN (`gdn_in`, `gdn_out`), atención y feed-forward por niveles L0-L11; torre de visión con proyector (copia sin cuantizar) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 x int8 (W8A8), int4 x int8 (W4A8), int4 x int4 con secciones críticas en int8 x int8, int4 x int4 completo, FP8 E4M3, MXFP8 (E4M3 con escala potencia de 2 cada 32); calibración GPTQ sobre estadísticas de activación |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | d1q safetensors (propietario del Glint Decision Server); safetensors originales de visión y `release/` |

Tamaños de los ficheros publicados:

| Fichero | Formato | Tamaño |
|---|---|---|
| `d3-edge-w8a8.d1q.safetensors` | int8 x int8 | 1,26 GB |
| `d3-edge-w4a8.d1q.safetensors` | int4 x int8 | 1,14 GB |
| `d3-edge-int4.d1q.safetensors` | int4 x int4 con secciones críticas int8 | 1,23 GB |
| `d3-edge-int4-all.d1q.safetensors` | int4 x int4 completo | 1,14 GB |
| `d3-edge-fp8.d1q.safetensors` | FP8 E4M3 x FP8 | 1,26 GB |
| `d3-edge-mxfp8.d1q.safetensors` | MXFP8 x FP8 | 1,27 GB |

## Arquitectura y entrenamiento
El backbone procede de vllm-sr/d3-edge y conserva una división por capas en la que se distinguen bloques GDN de entrada y salida (`gdn_in`, `gdn_out`), matrices de atención y matrices feed-forward de entrada y salida repartidas por niveles L0 a L11. La torre de visión y su proyector se mantienen en los bytes originales del modelo base, sin cuantización, y solo son necesarios para entradas de imagen o vídeo.

La cuantización se realizó con GPTQ: cada código de peso se resolvió contra estadísticas de activación de peticiones reales y las escalas se obtuvieron mediante una búsqueda sobre esas mismas estadísticas, sin redondeo directo. Los ficheros enteros usan un factor de paso calibrado por matriz; los de coma flotante pequeña calculan la escala de cada fila a partir de su máximo valor en tiempo de ejecución y sus pesos se resolvieron contabilizando el ruido que introduce ese cálculo dinámico. En la variante `int4`, solo el 28 % del trabajo de multiplicación (3 % del fichero) usa int4 × int4: feed-forward de entrada y salida en L6-L11; el 72 % restante (14 % del fichero) son secciones críticas en int8 × int8 que cubren `gdn_in`/`gdn_out` en L0-L1, L3-L4 y L6-L7, feed-forward L0-L5 y las matrices de atención en L2, L5 y L8-L11. El fichero `RECIPE.md` documenta los comandos empleados.

## Capacidades
- Clasificación de texto y toma de decisiones tipificadas: responde a las peticiones `noul`, `choice` y `score` de una operación sobre un estado.
- Motor de decisión de bajo nivel: orientado a ejecución dentro de Glint Decision Server, no a chat abierto.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida en `d3-edge.vision.safetensors`.
- Ejecución en hardware de multiplicación entera: Intel (SYCL/Vulkan), AMD (HIP/Vulkan), NVIDIA (CUDA hasta Ada; Blackwell para tipos nativos), Apple Metal y NPU Rockchip RK3588.
- Formatos admitidos por plataforma con ensanchado funcional: por ejemplo, int4 se ensancha a int8 en CPU, Ampere/HIP o Metal; FP8 se ensancha a FP16 salvo en SYCL NITRO y CUDA Blackwell.
- Capacidad de tool calling, agentes, razonamiento multi-paso o conversación multi-turno: no disponible en la información.

## Casos de uso
- Clasificación operativa dentro de Glint Decision Server: el modelo atiende las consultas tipadas `noul`, `choice` y `score` y devuelve una decisión etiquetada desde el servidor, sin necesidad de infraestructura de inferencia LLM completa.
- Enrutado de peticiones en un pipeline de producción: usar `choice` para seleccionar una rama de procesamiento a partir del estado recibido; conviene validar con la variante W8A8, que mantiene 1,1 % de respuestas cambiadas frente al float32.
- Filtrado y priorización de colas en tiempo real: con 24 138 tokens/s en SYCL Intel, 36 609 en HIP AMD y 53 574 en CUDA NVIDIA clásica para W8A8, es apto para decisiones por petición a latencias de milisegundos.
- Despliegue en dispositivos embebidos: la NPU Rockchip RK3588 admite int8 nativo (sin probar) y ensancha int4; útil para clasificación local en hardware sin GPU.
- Automatización documental con imagen: procesar capturas o vídeos mediante la torre de visión y tomar decisiones tipificadas sobre la escena resultante.
- Evaluación de sensibilidad de cuantización: el repositorio ofrece, por cada formato, la tasa de respuestas cambiadas sobre 180 ejecuciones (de 1,1 % en W8A8 a 20,6 % en `int4-all`), lo que permite sustituir el float32 de referencia por una variante más ligera con métrica conocida.
- Control de calidad en servidores CPU: `w8a8` corre en CPU a 670 tokens/s con 1 cambio de 180; suficiente para verificación offline o procesos batch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Sí hay tasas de acuerdo con el modelo float32 sobre 180 ejecuciones:

| Fichero | Media / P99 / máximo de desviación | Respuestas cambiadas (de 180) | Estado |
|---|---|---|---|
| `d3-edge-w8a8.d1q.safetensors` | 0,0111 / 0,091 / 0,105 | 2 (1,1 %) | Dentro de límites |
| `d3-edge-w4a8.d1q.safetensors` | 0,0431 / 0,239 / 0,313 | 6 (3,3 %) | Fuera de límites |
| `d3-edge-int4.d1q.safetensors` | 0,0365 / 0,201 / 0,273 | 3 (1,7 %) | Fuera de límites |
| `d3-edge-int4-all.d1q.safetensors` | 0,1845 / 0,792 / 0,812 | 37 (20,6 %) | Fuera de límites; no recomendado |
| `d3-edge-fp8.d1q.safetensors` | 0,0198 / 0,125 / 0,258 | 0 (0,0 %) | Fuera de límites |
| `d3-edge-mxfp8.d1q.safetensors` | 0,0184 / 0,112 / 0,143 | 2 (1,1 %) | Fuera de límites |

Rendimiento en `w8a8` declarado en la model card:

| Plataforma | Estado | Tokens/s | Cambios de 180 |
|---|---|---|---|
| CPU | Ejecuta nativo | 670 | 1 |
| SYCL (Intel) | Nativo | 24 138 | 2 |
| HIP (AMD) | Nativo | 36 609 | 1 |
| CUDA (NVIDIA hasta Ada) | Nativo | 53 574 | 1 |
| Vulkan (Intel) | Nativo | 18 304 | 2 |
| Vulkan (AMD) | Nativo | 16 271 | 2 |
| Vulkan (NVIDIA) | Nativo | 19 969 | 1 |
| CUDA Blackwell | Nativo, sin probar | no disponible | no disponible |
| Metal (Apple) | Sin probar, aritmética shader | no disponible | no disponible |
| Rockchip RK3588 | Sin probar, nativo | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada en inferencia: entre 1,14 GB (`w4a8`, `int4-all`) y 1,27 GB (`mxfp8`) por fichero de pesos, más los pesos de visión sin cuantizar si se procesan imágenes; el tamaño del repo completo (12,4 GB) incluye todas las variantes y no es el requisito de ejecución.
- GPU recomendadas: NVIDIA (Ada o anterior para int8 nativo, Blackwell para FP8/FP4 nativos), AMD con HIP, Intel con SYCL o Vulkan, Apple con Metal (previa validación).
- Consumer GPU: cabe en cualquier GPU de partida de 8 GB y en equipos con NPU Rockchip RK3588; la variante W8A8 funciona también en CPU a 670 tokens/s.
- Opciones de despliegue: únicamente Glint Decision Server (gds); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `d1q` es propietario del servidor.
- Latencia y rendimiento: los tokens/s indicados en la tabla de benchmarks; con 16 000-53 000 tokens/s en GPU, las decisiones individuales quedan en el orden de sub-milisegundo a pocos milisegundos según la plataforma.
- NVFP4 no se ha probado en Blackwell y requiere hardware específico.

## Comparativa con modelos similares
La model card solo referencia al modelo base sin cuantizar, `vllm-sr/d3-edge`. No se dispone de alternativas equivalentes de decisión tipificada con el mismo formato.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `d3-edge-Glint-d1q` (este repo) | no disponible | no disponible | 24 000-53 000 tokens/s en GPU con W8A8 (1,1 % de cambios) | Apache 2.0 | Hugging Face, ejecución solo en Glint |
| `vllm-sr/d3-edge` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de decisión `d1q` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo se ejecuta en Glint Decision Server (`gds`); los pesos `d1q` no son intercambiables con otros runtime.
- Solo la variante `w8a8` está dentro de los límites de fidelidad definidos por el autor; el resto se etiqueta como "outside our limits".
- `int4-all` no está recomendado: altera un 20,6 % de las decisiones en la peor ejecución.
- La variante `intro` (`int4`) solo ahorra un 3 % del fichero en operaciones int4; la ganancia real de tamaño es limitada y la fidelidad queda fuera de límites.
- La cobertura de prueba es reducida: 180 ejecuciones, sin datos de sesgos, alucinación, multilingüismo ni robustez.
- Varios hardware no están probados: CUDA Blackwell, Metal Apple y NPU Rockchip solo figuran como "untested".
- No se dispone de contexto, idiomas ni número de parámetros; no es posible hacer estimaciones fuera de la model card.
- La torre de visión no está cuantizada, por lo que el requisito de memoria crece cuando se pasa de texto a imagen o vídeo.
- El repo pesa 12,4 GB por incluir todas las variantes y el material original; hay que seleccionar solo el fichas `d1q` que se va a usar.
- Licencia Apache 2.0 sin restricciones adicionales de uso comercial, pero la licencia del modelo base debe verificarse por separado (no disponible en esta información).

## Enlaces
- Hugging Face: https://huggingface.co/NeuralNotwerk/d3-edge-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Glint Decision Server (gds): https://github.com/NeuralNotwerk/Glint-Decision-Server
