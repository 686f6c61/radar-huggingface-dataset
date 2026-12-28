# NeuralNotwerk/laya-typed-decisions-Glint-d1q

## Resumen

Laya typed decisions Glint d1q es una conversión a formato entero de 8 bits (`d1q`) del modelo `convaiinnovations/laya-typed-decisions`, una arquitectura de clasificación de texto orientada a responder preguntas tipadas (`noul`, `choice` y `score`) sobre un estado dado. La publica NeuralNotwerk y está pensada para ejecutarse únicamente en Glint Decision Server (`gds`), un servidor en Rust que resuelve esas consultas sobre CPU o sobre GPU Intel, AMD y NVIDIA mediante backends SYCL, HIP, CUDA y Vulkan.

El modelo se distribuye como un único fichero safetensors de 586 MB (el repositorio ocupa 0,6 GB) que reencoda como códigos enteros de 8 bits 120 matrices del encoder y su cabeza (almacenadas como 148 lineares). La cuantización se resuelve mediante GPTQ contra estadísticas de activación de 237 peticiones reales, sin redondeo de pesos, y la documentación del autor detalla la deriva frente al modelo original en float32 sobre 317 respuestas retenidas.

Es relevante porque ejemplifica una cuantización entera estricta (pesos y activaciones de 8 bits) validada bit a bit frente a una simulación en Python, con cifras de rendimiento medidas en RTX 4090, Radeon R9700 y Arc Pro B70. Su alcance es acotado: solo responde tipos `noul`, `choice` y `score`, no expone `act_probability` ni procesa medios, y no sustituye a un modelo generativo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder con cabeza de decisión (28 capas de encoder y 2 capas de cabeza; 148 lineares) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens por pregunta (incluye estado y opciones); el estado más largo se trunca sin avisar al llamador |
| Tipos de cuantizacion | Enteros de 8 bits en pesos y activaciones (W8A8) en 120 matrices; en float quedan embeddings, LayerNorms, sesgos, activaciones, productos de atención, vectores de tipo y scorer |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con formato `d1q` (fichas enteras para Glint Decision Server); carpeta `release/` con los ficheros del modelo original que lee `gds` |

## Arquitectura y entrenamiento

El modelo original es un encoder de 28 capas con una cabeza de 2 capas que produce decisiones tipadas sobre un estado de entrada. En esta versión se cuantizan las cuatro matrices de cada una de las 28 capas del encoder y las 2 capas de la cabeza; el resto de componentes (embedding, LayerNorm, sesgos, activaciones, productos de atención, vectores de tipo y scorer) permanecen en coma flotante. Los códigos enteros se resuelven con GPTQ contra estadísticas de activación recogidas de 237 peticiones reales de decisión (792 preguntas, 329.554 tokens), sin redondear ningún peso.

La conversión parte de la revisión `convaiinnovations/laya-typed-decisions@4d97aac55f30519d9a992818523e81cd33eedc94`, ejecutada originalmente con transformers 5.7.0 y torch 2.11.0. La validación compara el modelo cuantizado frente al original en float32 sobre 103 peticiones reales retenidas (317 respuestas: 245 `noul` y 72 `choice`, 219.797 tokens) y sobre peticiones sintéticas inventadas. Las sumas enteras coinciden bit a bit con la simulación en Python (148 de 148 productos de una petición dorada en todos los backends y tarjetas). No se informa de datos de entrenamiento del modelo original ni de fases de RLHF o DPO.

## Capacidades

- Clasificación de texto con esquema tipado: responde preguntas de tipo `noul` (sí/no), `choice` (selección entre opciones) y `score` (nivel entre 2 y 10).
- Decisión sobre un estado textual entregado junto con la pregunta y sus opciones.
- Ejecución en CPU y en GPU Intel, AMD y NVIDIA mediante backends SYCL, HIP, CUDA y Vulkan de Glint Decision Server.
- API HTTP concreto: `POST /v1/systemone`.
- Sumas enteras deterministas respecto a la simulación de referencia en todos los niveles y backends.
- No soporta medios, ni tool calling, ni agentes, ni razonamiento multi-paso, ni generación de texto libre.
- No expone la segunda salida del modelo original (`act_probability`).
- Idiomas soportados: no disponible.

## Casos de uso

- Moderación de contenido en pasarela de entrada: cada mensaje entrante se formula como pregunta `noul` ("¿cumple la política X?") sobre el estado del mensaje; el modelo devuelve un valor que se compara con 0,5, con deriva media de 0,0036 frente al modelo original en las peticiones retenidas.
- Enrutado de peticiones en atención al cliente: preguntas `choice` con 2 a 10 opciones para elegir departamento o cola, ejecutadas en CPU (369 tokens/s en 12 hilos de EPYC 7532) si no hay GPU disponible.
- Puntuación de satisfacción o prioridad: preguntas `score` con 2 a 10 niveles sobre transcripciones acotadas a 1.024 tokens; `gds` devuelve el nivel mediano, mientras que el original devuelve el valor esperado.
- Filtrado de altas a un servicio: clasificación binaria (`noul`) sobre formularios y notas internas en lotes procesados en una GPU de gama media, a 26.482 tokens/s con SYCL en Arc Pro B70.
- Evaluación de calidad de conjuntos de datos sintéticos: decisión `noul` o `choice` sobre pares (estado, pregunta) para descartar ejemplos; la ventana de 1.024 tokens fuerza a recortar prestaciones previas.
- Despliegue en infraestructura sin nodos NVIDIA: los backends Vulkan permiten ejecutar en Radeon R9700 (29.702 tokens/s) o Arc Pro B70 (23.137 tokens/s) con 0,3 a 0,6% de decisiones cambiadas frente al modelo float32 en las 317 respuestas retenidas.
- Verificación de coherencia de decisión entre entornos: al coincidir bit a bit con la simulación, sirve para reproducir una misma respuesta en CI y en producción sin dependencias de frameworks de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica únicamente una tabla de fidelidad respecto al original en float32:

| Ejecución | Respuestas | Diferencia media | Percentil 99 | Máximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, peticiones retenidas | 317 | 0,0036 | 0,015 | 0,020 | 2 (0,6%) |
| Arc Pro B70, SYCL | 317 | 0,0034 | 0,019 | 0,032 | 2 (0,6%) |
| Arc Pro B70, Vulkan | 317 | 0,0034 | 0,019 | 0,050 | 1 (0,3%) |
| Radeon R9700, HIP | 317 | 0,0036 | 0,017 | 0,046 | 2 (0,6%) |
| Radeon R9700, Vulkan | 317 | 0,0034 | 0,014 | 0,041 | 1 (0,3%) |
| RTX 4090, CUDA | 317 | 0,0036 | 0,019 | 0,025 | 2 (0,6%) |
| RTX 4090, Vulkan | 317 | 0,0036 | 0,019 | 0,026 | 2 (0,6%) |
| Simulación entera exacta (muestra) | 131 | 0,0046 | 0,018 | 0,019 | 2 (1,5%) |
| CPU, `score`, 40 peticiones inventadas | 120 | 0,0065 | 0,026 | 0,031 | 4 (3,3%) |
| CPU, `choice` de 11 a 23 opciones, 30 peticiones inventadas | 60 | 0,0196 | 0,253 | 0,253 | 1 (1,7%) |
| Tarjetas (6 ejecuciones), `score`, 40 inventadas | 120 | 0,0056 a 0,0063 | 0,019 a 0,028 | 0,024 a 0,029 | 0 a 2 |
| Tarjetas (6 ejecuciones), `choice` de 11 a 23 opciones | 60 | 0,0141 a 0,0209 | 0,169 a 0,286 | 0,169 a 0,286 | 0 a 1 |

Rendimiento en tokens por segundo, una petición a la vez:

| Plataforma y backend | Tokens/s |
|---|---|
| Arc Pro B70, SYCL | 26.482 |
| Arc Pro B70, Vulkan | 23.137 |
| Radeon R9700, HIP | 45.791 |
| Radeon R9700, Vulkan | 29.702 |
| RTX 4090, CUDA | 42.269 |
| RTX 4090, Vulkan | 25.264 |
| CPU, 12 hilos de EPYC 7532 | 369 |

## Requisitos de hardware

- Huella de pesos: 586 MB para el fichero `laya-typed-decisions-w8a8.d1q.safetensors`, más la carpeta `release/` del modelo original; VRAM adicional para embeddings, LayerNorm y estados intermedios no detallada.
- GPU probadas por el autor: NVIDIA RTX 4090 (CUDA y Vulkan), AMD Radeon R9700 (HIP y Vulkan), Intel Arc Pro B70 (SYCL y Vulkan).
- Execución en CPU viable con 369 tokens/s en 12 hilos de EPYC 7532, aunque el documento indica que el nodo estaba ocupado.
- Al tratarse de una carga de menos de 1 GB, encaja en GPU de consumo actuales con al menos 1 GB libre para pesos, si bien el autor solo ha publicado mediciones en las tarjetas citadas.
- Despliegue: exclusivamente Glint Decision Server (`gds`), compilado con Cargo y con kernels de backend independientes (`kernels/cpu`, `kernels/sycl`, `kernels/hip`, `kernels/cuda`, `kernels/vulkan`). No es cargable en vLLM, llama.cpp, Ollama ni TGI.
- API: `POST /v1/systemone`.
- No se han publicado datos de latencia por petición; el rendimiento se expresa en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|
| NeuralNotwerk/laya-typed-decisions-Glint-d1q | no disponible (586 MB en W8A8) | 1.024 tokens por pregunta | Apache-2.0 | Solo Glint Decision Server | Hugging Face, 0 descargas |
| convaiinnovations/laya-typed-decisions | no disponible | 1.024 tokens por pregunta | Apache-2.0 (según el autor) | transformers 5.7.0 / torch 2.11.0, float32 | Hugging Face (modelo base) |

No se dispone de información sobre otras alternativas de la misma categoría (clasificadores tipados de decisión) en la documentación consultada; el único comparador directo es el modelo base en float32, del que esta ficha es la versión cuantizada.

## Limitaciones y advertencias

- Límite de entrada: el modelo lee como máximo 1.024 tokens por pregunta, incluidas las opciones, y trunca el estado más largo sin avisar al llamador, igual que el original.
- Peticiones `choice` con 11 o más opciones: se responden a baja temperatura según la configuración del original, lo que amplifica cualquier error pequeño; el autor recomienda usar la opción elegida y no la probabilidad.
- Ninguna información se comparte entre preguntas: diez preguntas implican diez lecturas completas.
- Deriva fuera de umbral: en las 30 peticiones inventadas de `choice` con 11 a 23 opciones, todas las ejecuciones superan los límites fijados (media 0,0209 frente a límite 0,018; percentil 99 de 0,286 frente a 0,08; máximo de 0,286 frente a 0,28).
- Determinismo no absoluto entre backends: dos ejecuciones correctas (CPU y simulación) difieren en media 0,0050 (máximo 0,032, 131 respuestas) porque una diferencia de último bit en coma flotante cambia los códigos de activación.
- El autor no ha medido la calidad intrínseca de las respuestas del original: solo la distancia respecto a él, por lo que no hay garantía de corrección sobre tráfico fuera de su propia distribución.
- No se han probado peticiones ajenas a su tráfico; vectores dorados, peticiones de calibración y de evaluación son privados.
- La evaluación frente al original compara siempre texto recortado al mismo límite de 1.024 tokens, no el comportamiento con entradas más largas íntegras.
- No expone `act_probability` ni procesa medios aunque el original sí lo haga.
- Requiere Glint Decision Server: no puede ejecutarse en los frameworks convencionales (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- Licencia Apache-2.0 heredada del original, según declara el autor; no se informa de sesgos ni de idiomas evaluados.
- Modelo con 0 descargas y 0 likes en el momento de redactar esta ficha: no cuenta con validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/laya-typed-decisions-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Documentación de diferencias respecto al servidor original: `docs/laya.md` en el repositorio de Glint Decision Server
- Receta de cuantización: `RECIPE.md` en el repositorio del modelo en Hugging Face
