# NeuralNotwerk/decider-0.8b-Glint-d1q

## Resumen

decider-0.8b-Glint-d1q es una conversión cuantizada del modelo Mapika/decider-0.8b realizada por NeuralNotwerk para el Glint Decision Server (gds), un servidor especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo original es un decision-model de 0,8B parámetros orientado a clasificación de texto, y esta variante redistribuye sus 150 matrices del tronco (almacenadas como 156 linears enteros) en formatos de código de 8 y 4 bits, enteros o de coma flotante pequeña.

La relevancia de esta release radica en su enfoque de calibración: todos los ficheros están calibrados mediante GPTQ, resolviendo cada código de peso contra estadísticas de activación de peticiones reales, sin redondeo directo de pesos. Además, el autor publica métricas de divergencia frente al modelo en float32 (número de respuestas cambiadas de 251) y tasas de throughput por backend de hardware (CPU, SYCL, HIP, CUDA, Vulkan, Metal y NPU Rockchip), lo que permite evaluar el compromiso precisión/rendimiento antes de desplegar.

El modelo solo se ejecuta dentro de Glint, no es un modelo de generación de texto general y su licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques gdn (gated delta network), attention y feed-forward; detalles completos de la arquitectura original no disponibles |
| Parametros totales | 0,8B (modelo base Mapika/decider-0.8b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int8 x int8 con modelo ecualizado (w8a8e), int4 x int8 (w4a8), int4 x int4 mixto (int4, con secciones críticas en int8), int4 x int4 completo (int4-all), FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con extensión `.d1q` (formato propietario de Glint Decision Server) |

## Arquitectura y entrenamiento

El modelo base es un decision-model de 0,8B parámetros con una arquitectura de tipo transformer que incluye capas de atención, capas feed-forward y bloques denominados `gdn_in` y `gdn_out` (gated delta network), segun la nomenclatura de matrices de la model card. El tronco contiene 150 matrices almacenadas como 156 linears enteros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

La innovación técnica de esta release reside en el proceso de cuantización: cada código de peso se resolvió mediante GPTQ contra estadísticas de activación de peticiones reales, y las escalas de peso provienen de una búsqueda sobre esas mismas estadísticas. Los ficheros enteros emplean un factor de paso calibrado por matriz; los ficheros de coma flotante derivan el paso de cada fila de su valor máximo en tiempo de ejecución, contando en la resolución de pesos el ruido que esto introduce. En el fichero `int4` mixto, el 16% del trabajo de multiplicación (4% del fichero) usa int4 x int4 en las capas feed-forward L16-L22, mientras que el 84% restante (43% del fichero) mantiene int8 x int8 en bloques gdn, atención y capas feed-forward L0-L15 y L23.

## Capacidades

- Clasificación de texto y toma de decisiones tipadas: responde preguntas de tipo `noul`, `choice` y `score` sobre un estado dado.
- Evaluación calibrada de umbrales: los formatos cuantizados permiten controlar la divergencia respecto al modelo en float32 (por ejemplo, `int4` mixto solo cambia 1 de 251 respuestas en el peor caso).
- Ejecución en hardware de matrices enteras: soporte nativo en CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada), Vulkan (Intel, AMD, NVIDIA), Metal (Apple) y NPU Rockchip RK3588.
- Ejecución en GPU Blackwell con NVFP4: el formato es nativo en Blackwell, aunque el autor indica que no lo ha probado en ese hardware.
- No es un modelo generativo de texto ni soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Enrutamiento de peticiones en un servidor de decisiones: el modelo puede clasificar cada petición entrante en una de varias categorías (`choice`) o puntuarla (`score`) para derivarla al backend adecuado, aprovechando su ejecución nativa en SYCL, HIP o CUDA.
- Filtrado de contenido en tiempo real: con 23.544 tokens/s en CUDA (NVIDIA hasta Ada) y 15.167 tokens/s en HIP, el modelo puede evaluar flujos continuos de texto y emitir una decisión binaria o puntuada por elemento.
- Clasificación de tickets de soporte en CPU: el fichero w8a8 corre de forma nativa en CPU a 337 tokens/s, lo que permite desplegar clasificación de tickets en entornos sin GPU con un footprint de 1,01 GB.
- Verificación de estados en sistemas de control: el modelo responde preguntas tipadas sobre un estado (`noul`, `choice`, `score`), adecuado para validar invariantes o condiciones en pipelines de automatización.
- Despliegue en dispositivos embebidos con NPU Rockchip RK3588: el formato `int4` mixto está pensado para ejecutarse de forma nativa en int4 como opción, lo que habilita clasificación en el borde con 0,97 GB de peso.
- Evaluación de umbrales de calidad en pipelines de datos: la publicación de métricas de divergencia (respuestas cambiadas de 251) permite seleccionar el formato (w8a8, w4a8, int4, int4-all) según la tolerancia de error aceptable en cada etapa.
- Servicio de decisiones de bajo coste en GPU consumer: el fichero w8a8 a 1,01 GB cabe en GPUs con 8 GB o menos y ofrece 8.027 tokens/s en Vulkan sobre NVIDIA, lo que facilita prototipado local.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de divergencia frente al modelo en float32 sobre 251 respuestas y throughput por backend:

| Fichero | Tamano | Peor ejecucion (media / p99 / max, respuestas cambiadas de 251) | CPU | SYCL (Intel) | HIP (AMD) | CUDA (NVIDIA hasta Ada) | Vulkan (NVIDIA) | Vulkan (AMD) | Vulkan (Intel) | Metal | Rockchip NPU |
|---|---|---|---|---|---|---|---|---|---|---|---|
| w8a8 | 1,01 GB | 0,0145 / 0,080 / 0,104; 5 cambiadas (2,0%) | 337 tok/s | 14.128 tok/s | 15.167 tok/s | 23.544 tok/s | 8.027 tok/s | 6.229 tok/s | 7.297 tok/s | shader aritmetico, sin probar | nativo, sin probar |
| w8a8e | 1,01 GB | 0,0121 / 0,076 / 0,123; 5 cambiadas (2,0%) | 298 tok/s | 14.075 tok/s | 15.132 tok/s | 23.384 tok/s | 8.049 tok/s | 6.230 tok/s | 7.308 tok/s | shader aritmetico, sin probar | nativo, sin probar |
| w4a8 | 0,76 GB | 0,0546 / 0,326 / 0,473; 17 cambiadas (6,8%) | no juzgado, ensanchado a int8 | 17 cambiadas | sin probar | sin probar | sin probar | sin probar | sin probar | shader aritmetico, sin probar | ensanchado a int8 |
| int4 (mixto) | 0,97 GB | 0,0164 / 0,088 / 0,112; 1 cambiada (0,4%) | no juzgado, ensanchado a int8 | 1 cambiada | sin probar | sin probar | sin probar | sin probar | sin probar | ensanchado a int8 | ensanchado a int8, nativo opcional |
| int4-all | 0,76 GB | 0,1891 / 0,721 / 0,828; 54 cambiadas (21,5%) | no juzgado, ensanchado a int8 | 54 cambiadas | sin probar | sin probar | sin probar | sin probar | sin probar | ensanchado a int8 | ensanchado a int8, nativo opcional |
| fp8 (E4M3) | 1,01 GB | 0,0257 / 0,132 / 0,168; 11 cambiadas (4,4%) | no juzgado, a float32 | — | — | — | — | — | — | — | — |

Todos los formatos son declarados "fuera de nuestros límites" por el autor salvo en lo relativo a la ejecución: se indica explícitamente que `int4-all` no está recomendado por cambiar 54 de 251 respuestas (21,5%).

## Requisitos de hardware

- VRAM estimada: entre 0,76 GB (w4a8, int4-all) y 1,01 GB (w8a8, w8a8e, fp8) de pesos, más overhead de activaciones y runtime de Glint.
- GPU recomendadas: NVIDIA hasta Ada con CUDA (23.544 tok/s con w8a8), AMD con HIP (15.167 tok/s) e Intel con SYCL (14.128 tok/s). En Blackwell el formato NVFP4 es nativo, pero no se ha probado.
- Cabe en GPU consumer: sí, cualquier GPU con 4 GB de VRAM o más puede cargar los ficheros de 0,76-1,01 GB. En Vulkan el rendimiento es menor (8.027 tok/s en NVIDIA, 6.229 en AMD, 7.297 en Intel).
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI; el modelo solo se ejecuta en Glint.
- Latencia y throughput: 337 tok/s (CPU, w8a8) y 23.544 tok/s (CUDA hasta Ada, w8a8). En SYCL el formato w4a8 nativo reporta 17 respuestas cambiadas; en ROCm/SYCL los formatos no probados se indican como tal.
- Apple Silicon: Metal soporta shader aritmético, sin resultados de rendimiento publicados.
- Dispositivos embebidos: NPU Rockchip RK3588 soporta ejecución nativa de w8a8 y opcionalmente int4, sin probar.

## Comparativa con modelos similares

No se han encontrado modelos directamente comparables en la información disponible: decider-0.8b-Glint-d1q es una conversión propietaria de Glint y no compite con clasificadores genéricos de Hugging Face ni con LLMs estándar. Se compara únicamente consigo mismo (tabla de formatos):

| Aspecto | w8a8 | w4a8 | int4 (mixto) | int4-all |
|---|---|---|---|---|
| Tamano | 1,01 GB | 0,76 GB | 0,97 GB | 0,76 GB |
| Respuestas cambiadas (peor caso) | 5/251 (2,0%) | 17/251 (6,8%) | 1/251 (0,4%) | 54/251 (21,5%) |
| Soporte nativo | CPU, SYCL, HIP, CUDA, Vulkan | SYCL | SYCL (nativo); resto ensanchado | SYCL (nativo); resto ensanchado |
| Recomendado por el autor | sí (con caveat de límites) | sí (con caveat) | sí (con caveat) | no recomendado |

## Limitaciones y advertencias

- El modelo solo se ejecuta dentro de Glint Decision Server; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Todos los formatos cuantizados están declarados por el autor como "fuera de nuestros límites" en precisión frente al float32.
- `int4-all` está explícitamente no recomendado: cambia 54 de 251 respuestas (21,5%) en el peor caso.
- NVFP4 es nativo en Blackwell pero nunca se ha probado en ese hardware, según el autor.
- Los formatos w4a8, int4 e int4-all solo están probados de forma nativa en SYCL (Intel); en CUDA, HIP, Vulkan y Metal se ensanchan antes de multiplicar, con sobrecoste de rendimiento.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está restringido a un runtime específico (Glint), lo que condiciona la portabilidad.
- Capacidades limitadas a clasificación y decisión: no es un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/decider-0.8b-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversión: `RECIPE.md` (incluido en el repositorio del modelo)
