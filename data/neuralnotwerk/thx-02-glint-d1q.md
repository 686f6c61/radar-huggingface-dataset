# NeuralNotwerk/THX-02-Glint-d1q

## Resumen

THX-02-Glint-d1q es una conversión cuantizada a 8 bits del modelo de decisión HAL-X-AI/THX-02, publicada por NeuralNotwerk. No es un modelo de generación de texto al uso: es un "decision model" que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado, es decir, devuelve códigos de respuesta en lugar de texto libre. La build está pensada para ejecutarse exclusivamente en el Glint Decision Server (`gds`), un servidor escrito en Rust con backends de kernels para CPU, Intel (SYCL), AMD (HIP) y NVIDIA (CUDA), además de Vulkan.

La pieza clave es que 200 matrices del modelo de lenguaje (208 linears) se re-codifican como enteros de 8 bits mediante GPTQ, calibrado con estadísticas de activación de 245 peticiones reales (705 preguntas, 321.170 tokens). El resultado pesa 6,1 GB en un único fichero `d1q.safetensors`, frente a los 6,8 GB totales del repositorio, que incluye además la torre de visión en punto flotante sin cuantizar. La relevancia práctica está en el despliegue: permite ejecutar un modelo multimodal de decisiones sobre hardware de matriz entera de consumo y profesional, con desviaciones medidas frente al modelo original en float32 de en torno a 0,007 puntos de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base THX-02 con proyecciones de atención, gated-delta-net y feed-forward; incluye torre de visión con proyector. Arquitectura exacta del original no disponible |
| Parametros totales | No disponible (la build cuantiza 200 matrices del LM, equivalentes a 208 linears) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 en formato propietario `d1q` (pesos y activaciones int8), calibrado con GPTQ; la torre de visión queda en punto flotante sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`thx-02-w8a8.d1q.safetensors`, 6,1 GB) y `thx-02.vision.safetensors`; carga solo mediante Glint Decision Server |

## Arquitectura y entrenamiento

El modelo base THX-02 emplea bloques de atención combinados con redes de delta gated, un mecanismo de estado recurrente, más proyecciones feed-forward. En esta build se mantienen en entero de 8 bits las proyecciones de atención, de gated-delta-net y de feed-forward de todas las capas; quedan en coma flotante los embeddings, la matriz de códigos de respuesta, las normas, la convolución, la decaimiento y las compuertas de escritura de las gated delta nets, los productos de atención y toda la parte de visión. La conversión se hizo sobre la revisión `HAL-X-AI/THX-02@9d140f41f7c847ce7b43c3b61cd4de6a03988f68`, ejecutando el original bajo transformers 5.17.0 y torch 2.11.0.

Ningún peso se redondeó: cada código entero se resolvió con GPTQ usando estadísticas de activación extraídas de 245 peticiones reales de decisión (705 preguntas, 321.170 tokens). La precisión se valida por fidelidad frente al original en float32, no por calidad absoluta de las respuestas. Los autores indican explícitamente que no midieron lo buenas que son las respuestas del original, solo cuánto se aleja esta build de ellas. El conjunto de validación son 79 peticiones reales retenidas (236 respuestas: 183 `noul`, 53 `choice`; 219.863 tokens) más peticiones sintéticas para cubrir tipos de tráfico ausentes.

## Capacidades

- Respuesta a preguntas tipadas de decisión: `noul` (booleano sobre un umbral), `choice` (hasta 255 opciones) y `score` (puntuación numérica).
- Entrada de texto y de imagen: la torre de visión permitía procesar peticiones con fotografías, aunque el calibrado se hizo solo con texto y la validación con imágenes fue limitada a 23 peticiones sintéticas y una fotografía.
- Ejecución sobre hardware de matriz entera en GPU Intel (SYCL), AMD (HIP), NVIDIA (CUDA) y Vulkan, además de CPU.
- No realiza generación de texto libre: el autor indica que la función `locate` del original (devolución de fragmentos literales) no está cubierta por la información disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multipaso; el modelo está diseñado para una única consulta de decisión por petición.
- Multilingüismo: no disponible; la model card no declara idiomas.

## Casos de uso

- Enrutado de peticiones en un backend de servicio: el modelo puede resolver preguntas `choice` con hasta 255 opciones sobre el contexto de una petición para elegir la ruta, el modelo o el worker adecuado, siempre que la latencia de una consulta por petición encaje en el pipeline.
- Moderación y filtrado por umbral: los tipos `noul` y `score` permiten implementar clasificadores binarios con umbral (0,5 para `noul`) calibrados frente al modelo original; el autor documenta que el 0 % de las decisiones cambiaron en las corridas de CUDA sobre RTX 4090.
- Sistemas de recomendación con vision: al soportar peticiones con imagen, puede puntuar estados que incluyen una fotografía, por ejemplo relevancia de contenido visual en una cola, aunque la fiabilidad en imágenes está menos validada que en texto.
- Control de calidad en pipelines automatizados: con `score` se puede asignar una puntuación a un estado y disparar acciones cuando cruza un umbral, aprovechando el formato int8 para ejecutarse en el mismo servidor que el resto del servicio.
- Despliegue en hardware heterogéneo: los backends SYCL, HIP, CUDA, Vulkan y CPU permiten correr la misma build en tarjetas Intel Arc, AMD Radeon, NVIDIA RTX o en CPU de servidor, lo que facilita homogeneizar un microservicio de decisión entre proveedores.
- Evaluación de cadenas de decisión: al tener una fidelidad medida frente al original en float32 (diferencia media en torno a 0,007), puede emplearse como sustituto de bajo presupuesto del modelo original en entornos de investigación cuando se acepta el riesgo de cambio de decisión documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica, en su lugar, métricas de fidelidad frente al original en float32 sobre peticiones de decisión:

| Corrida | Respuestas | Diferencia media | Percentil 99 | Máxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, muestra de peticiones retenidas | 60 | 0,0087 | 0,049 | 0,049 | 0 (0,0 %) |
| Arc Pro B70, SYCL, todas las retenidas | 236 | 0,0072 | 0,048 | 0,066 | 1 (0,4 %) |
| Arc Pro B70, Vulkan, todas las retenidas | 236 | 0,0075 | 0,050 | 0,071 | 1 (0,4 %) |
| Radeon R9700, HIP, todas las retenidas | 236 | 0,0067 | 0,045 | 0,061 | 1 (0,4 %) |
| Radeon R9700, Vulkan, todas las retenidas | 236 | 0,0073 | 0,057 | 0,066 | 3 (1,3 %) |
| RTX 4090, CUDA, todas las retenidas | 236 | 0,0077 | 0,052 | 0,075 | 0 (0,0 %) |
| RTX 4090, Vulkan, todas las retenidas | 236 | 0,0084 | 0,093 | 0,116 | 4 (1,7 %) |
| Simulación entera exacta, misma muestra que CPU | 60 | 0,0061 | 0,038 | 0,038 | 0 (0,0 %) |
| Tarjetas (6 corridas), `score`, 40 peticiones inventadas | 120 | 0,0081 a 0,0096 | 0,030 a 0,036 | 0,035 a 0,045 | 1 a 4 |
| Tarjetas (6 corridas), `choice` de 11 a 23 opciones, 30 inventadas | 60 | 0,0118 a 0,0160 | 0,058 a 0,106 | 0,058 a 0,106 | 0 a 2 |
| Tarjetas (6 corridas), 23 peticiones con imágenes | 117 | 0,0044 a 0,0053 | 0,023 a 0,031 | 0,025 a 0,045 | 0 a 0 |

Rendimiento en tokens por segundo, una petición a la vez en tarjetas: Arc Pro B70 con SYCL 3.804 y con Vulkan 2.516; Radeon R9700 con HIP 6.563 y con Vulkan 2.633; RTX 4090 con CUDA 8.173 y con Vulkan 2.794. En CPU, con 12 hilos de un EPYC 7532 bajo carga, 58 tokens por segundo.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero de pesos pesa 6,1 GB en int8 y hay que sumar el fichero de visión sin cuantizar más las activaciones en flotante de la torre de visión.
- GPU validadas por el autor: Intel Arc Pro B70 (SYCL, Vulkan), AMD Radeon R9700 (HIP, Vulkan) y NVIDIA RTX 4090 (CUDA, Vulkan).
- Cabe en GPU de consumo: sí, en RTX 4090 según la validación del autor; no hay datos publicados para tarjetas de menos memoria.
- Despliegue: exclusivamente mediante Glint Decision Server (`gds`), con backends `sycl`, `hip`, `cuda`, `vulkan` y CPU compilados desde `kernels/<nombre>/`. No hay soporte publicado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: entre 2.516 y 8.173 tokens por segundo en tarjetas y 58 en CPU (12 hilos de EPYC 7532), medidos con una petición a la vez; la latencia por petición no se publica.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada: la build depende del formato propietario `d1q` y del servidor `gds`, y no se ofrecen alternativas de la misma categoría en la model card.

| Modelo | Relación | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| HAL-X-AI/THX-02 (original) | Modelo base en float32 | Safetensors para transformers | No disponible | Hugging Face |
| NeuralNotwerk/THX-02-Glint-d1q | Build cuantizada objeto de esta ficha | `d1q` int8 W8A8 | Apache 2.0 | Hugging Face + Glint Decision Server |
| Alternativas de "decision models" de terceros | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo funciona en Glint Decision Server. El autor lo indica de forma explícita: no se carga con transformers ni con herramientas estándar de inferencia.
- La cuantización cambia decisiones reales: en la peor corrida documentada se alteraron 4 de 120 respuestas (3,3 %, `score` con HIP en Radeon R9700), por encima del límite de 2 % que se marcan los propios autores.
- Dos corridas clasificadas como dentro de límites quedan fuera en los conjuntos sintéticos: Vulkan en RTX 4090 supera el percentil 99 en peticiones retenidas (0,093 frente a 0,07) y Harley, es decir, HIP y Vulkan en R9700, superan el 2 % de decisiones cambiadas en `score`.
- El calibrado se hizo solo con texto y las peticiones con imágenes se validaron con 23 casos sintéticos y una fotografía; el comportamiento con imágenes reales diversas no está medido.
- La simulación entera exacta difiere de laCPU en una media de 0,0067 (máxima 0,057, 60 respuestas): pequeñas diferencias en el último bit de los flotantes cambian los códigos de activación y dispersan las respuestas.
- No se ha medido la calidad absoluta de las respuestas del modelo original, solo la distancia de esta build respecto a él; un error del original se hereda intacto.
- No se documenta la ventana de contexto. Si las peticiones reales de calibración ya iban con 219.863 tokens para 236 respuestas, no se informa de la longitud máxima soportada.
- Riesgo de sesgo y de alucinación: no evaluado en la información disponible. Al tratarse de un modelo de decisión con preguntas tipadas, una respuesta fuera de umbral no produce texto, pero sí una decisión incorrecta.
- Licencia Apache 2.0: permite uso comercial, pero el software de ejecución (Glint Decision Server) tiene su propia licencia que habría que revisar en el repositorio.
- El repositorio no tiene descargas ni likes y fue publicado el 2026-12-28; no hay comunidad ni pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/THX-02-Glint-d1q
- Modelo base: https://huggingface.co/HAL-X-AI/THX-02
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversión: `RECIPE.md` en el repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
