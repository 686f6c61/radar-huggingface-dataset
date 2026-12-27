# NeuralNotwerk/laya-Glint-d1q

## Resumen

Laya-Glint-d1q es una conversión a enteros de 8 bits del modelo `convaiinnovations/laya`, publicada por NeuralNotwerk. No es un modelo de propósito general: es un artefacto de inferencia pensado exclusivamente para el Glint Decision Server (`gds`), un servidor que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado de texto. El modelo base es un encoder de decisión con 28 capas y 2 capas de cabeza; la conversión reencoda 120 matrices (almacenadas como 148 capas lineales enteras) en códigos de 8 bits con activaciones también de 8 bits.

La relevancia de esta versión está en el formato: permite ejecutar el encoder sobre matrices enteras en hardware de Intel, AMD y NVIDIA, o en CPU, con un peso total de 586 MB en safetensors. Cada código se resolvió mediante GPTQ usando estadísticas de activación de 273 peticiones reales de decisión (1065 preguntas, 311.585 tokens), en lugar de redondear pesos. La licencia es Apache-2.0, heredada del modelo original.

Conviene tener presente desde el principio que el modelo solo funciona dentro de Glint, que lee como máximo 512 tokens por pregunta y que la propia model card advierte de que entre un 1 % y un 3 % de las decisiones cambian de umbral respecto al modelo en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 28 capas con cabeza de 2 capas (derivado de `convaiinnovations/laya`); matrices lineales en enteros de 8 bits |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens por pregunta, incluidas la pregunta y sus opciones (el exceso se trunca sin avisar al llamador) |
| Tipos de cuantizacion | W8A8 (pesos de 8 bits y activaciones de 8 bits) en formato `d1q`; embedding, LayerNorm, sesgos, activaciones, productos de atención, vectores de tipo y scorer permanecen en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `laya-w8a8.d1q.safetensors` (586 MB) y directorio `release/` con los ficheros del modelo original que lee `gds` |

## Arquitectura y entrenamiento

El modelo base es un encoder con 28 capas más una cabeza de 2 capas que produce respuestas tipadas sobre un estado: `noul` (binaria), `choice` (selección entre opciones) y `score` (nivel, de 2 a 10). En esta conversión, las cuatro matrices de cada una de las 28 capas del encoder y las 2 capas de la cabeza se reencodan como códigos enteros de 8 bits; el resto de la red mantiene precisión de coma flotante, incluidas las normativas, los sesgos, las activaciones, los productos de atención, los vectores de tipo y el scorer.

La cuantización no usa redondeo: cada código se resolvió con GPTQ contra estadísticas de activación extraídas de 273 peticiones reales de decisión (1065 preguntas, 311.585 tokens). La revisión de origen es `convaiinnovations/laya@ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`; el original se ejecutó con transformers 5.7.0 y torch 2.11.0 y se guardó con transformers 5.0.0. Las sumas enteras son idénticas bit a bit a las de la simulación en Python (148 de 148 productos de una petición dorada, en todos los backends y tarjetas). No se ha convertido la variante multilingüe ni el checkpoint `typed-decisions`, y no existe versión de 4 bits ni build ecualizado.

## Capacidades

- Clasificación de texto y decisión tipada: responde preguntas `noul` (sí/no), `choice` (selección entre opciones) y `score` (nivel de 2 a 10).
- Ejecución sobre matrices enteras en hardware Intel, AMD y NVIDIA, además de CPU, a través de los backends SYCL, HIP, CUDA, Vulkan y CPU de Glint.
- API HTTP dedicada: el endpoint `POST /v1/systemone` del servidor `gds`.
- Sumas enteras verificadas bit a bit frente a la simulación en Python en todos los backends y niveles.
- No soporta: tool calling, agentes, multimodalidad (media no servida), ni la segunda salida del original `act_probability`.
- No hay memoria entre preguntas: diez preguntas requieren diez lecturas completas del contexto.

## Casos de uso

- Enrutado de peticiones en un sistema propio: usar `choice` para elegir entre 2 y 10 opciones discretas (por ejemplo, departamento o categoría) con el estado como contexto; adecuado porque la respuesta es una opción concreta y el coste por decisión es bajo.
- Moderación o verificación binaria: usar `noul` para comprobar si un estado cumple una condición, con un umbral alejado de 0.5 para compensar la deriva de probabilidad del 1-3 %.
- Puntuación graduada de calidad: usar `score` para asignar un nivel de 2 a 10 a un texto; la model card indica que en 120 respuestas inventadas las tarjetas movieron entre 1 y 7 niveles respecto al original, todos a menos de 0,03 de una frontera, por lo que conviene usar niveles robustos.
- Clasificación sobre hardware modesto: desplegar en CPU (317 tokens/s en 16 hilos de un EPYC 7532) o en GPU de consumo mediante Vulkan, con 586 MB de pesos.
- Evaluación de flujos de decisión en lote: procesar muchas preguntas independientes aprovechando el rendimiento de tarjetas, con la salvedad de que cada pregunta se lee por separado.
- Sustitución de un servicio de clasificación por reglas: servir decisiones tipadas desde el mismo proceso `gds` sin dependencias de Python en producción, siempre dentro de los límites de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas equivalentes; solo mide la desviación respecto al modelo original en float32 sobre 545 respuestas de 175 peticiones reales retenidas (411 `noul`, 134 `choice`; 219.979 tokens):

| Ejecucion | Respuestas | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, peticiones retenidas | 545 | 0,0093 | 0,051 | 0,138 | 11 (2,0 %) |
| Arc Pro B70, SYCL | 545 | 0,0087 | 0,041 | 0,086 | 14 (2,6 %) |
| Arc Pro B70, Vulkan | 545 | 0,0087 | 0,044 | 0,072 | 16 (2,9 %) |
| Radeon R9700, HIP | 545 | 0,0090 | 0,046 | 0,095 | 11 (2,0 %) |
| Radeon R9700, Vulkan | 545 | 0,0084 | 0,044 | 0,127 | 12 (2,2 %) |
| RTX 4090, CUDA | 545 | 0,0090 | 0,051 | 0,106 | 16 (2,9 %) |
| RTX 4090, Vulkan | 545 | 0,0088 | 0,045 | 0,067 | 13 (2,4 %) |
| Simulacion entera exacta (muestra) | 132 | 0,0077 | 0,025 | 0,031 | 2 (1,5 %) |
| Glint, CPU, `score`, 40 peticiones inventadas | 120 | 0,0115 | 0,044 | 0,047 | 3 (2,5 %) |
| Glint, CPU, `choice` de 11 a 23 opciones, 30 peticiones inventadas | 60 | 0,0094 | 0,199 | 0,199 | 0 (0,0 %) |

La propia model card aclara que no se ha medido la calidad de las respuestas del original, solo la distancia de este fichero respecto a ellas. Dos ejecuciones correctas de este mismo fichero (CPU frente a simulación) difieren de media en 0,0088 (máximo 0,044, 132 respuestas), porque una diferencia de último bit en coma flotante cambia los códigos de activación.

## Requisitos de hardware

- Huella de pesos: 586 MB en `laya-w8a8.d1q.safetensors`, más los ficheros complementarios de `release/`.
- GPU compatibles con backends de Glint: Intel Arc (SYCL, Vulkan), AMD Radeon (HIP, Vulkan) y NVIDIA RTX 4090 (CUDA, Vulkan). El modelo cabe en cualquier GPU de gama media o alta de las tres familias citadas; no se detalla el requisito mínimo de VRAM.
- CPU: funciona sin GPU; se han medido 317 tokens/s en 16 hilos de un EPYC 7532 con carga.
- Rendimiento medido (una petición a la vez): Arc Pro B70 con SYCL 22.914 tokens/s; Arc Pro B70 con Vulkan 22.914; Radeon R9700 con HIP 37.285; Radeon R9700 con Vulkan 26.188; RTX 4090 con CUDA 26.827; RTX 4090 con Vulkan 24.174.
- Despliegue: exclusivamente con Glint Decision Server (`gds`), compilado con `cargo build --release` y `make -C kernels/cpu`; los backends de dispositivo se compilan desde `kernels/<nombre>/`. No hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuralNotwerk/laya-Glint-d1q | Encoder de decisión W8A8, solo Glint | 512 tokens | Apache-2.0 | Hugging Face, 586 MB |
| convaiinnovations/laya | Encoder de decisión en float32 (modelo original) | 512 tokens | Apache-2.0 | Hugging Face |
| convaiinnovations/laya `typed-decisions` | Variante del original, no convertida | no disponible | Apache-2.0 (segun el original) | no convertida a `d1q` |
| convaiinnovations/laya `multilingual` | Variante multilingüe del original, no convertida | no disponible | Apache-2.0 (segun el original) | no convertida a `d1q` |

No se dispone de modelos comparables de terceros en la información proporcionada; la comparación útil es frente al original en float32, que sirve `choice`, `score` con valor esperado y la salida `act_probability`, mientras que la versión `d1q` se limita a `noul`, `choice` y `score` con mediana de nivel.

## Limitaciones y advertencias

- Solo funciona dentro de Glint Decision Server: no es un checkpoint estándar ni es cargable con transformers de la misma forma que el original.
- Deriva de decisión: entre el 1 % y el 3 % de las decisiones cruzan el umbral 0.5 respecto al modelo en float32, todas ellas con margen inferior a 0,1. Se recomienda alejar los umbrales de 0.5 o usar el original cuando la decisión sea sensible.
- Preguntas con 11 o más opciones: la respuesta del modelo se genera a temperatura 0.10, lo que multiplica por diez los logits y cualquier error; entre dos ejecuciones correctas una probabilidad llegó a moverse 0,45. Se debe usar la opción elegida, no la probabilidad.
- Truncado silencioso: el contexto máximo es de 512 tokens por pregunta; 326 de las 545 secuencias retenidas se truncaron y el llamador no recibe aviso. Las comparaciones se hicieron sobre el mismo texto truncado.
- Sin memoria entre preguntas: diez preguntas implican diez lecturas completas, sin reutilización de estado.
- Capacidad lingüística no documentada: el campo de idiomas está vacío y la variante multilingüe no se ha convertido ni probado.
- No se han probado peticiones fuera del tráfico propio del autor; los vectores dorados y las peticiones de calibración y evaluación son privados.
- No hay build de 4 bits ni ecualizado; la variante `typed-decisions` no está convertida.
- Riesgo de alucinación y sesgos: no documentados en la model card; no se ha medido la calidad intrínseca del original, solo su proximidad a la versión cuantizada.
- Licencia Apache-2.0 según el modelo original; no se detalla ninguna restricción adicional de uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/laya-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revisión de origen del modelo base: `convaiinnovations/laya@ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`
