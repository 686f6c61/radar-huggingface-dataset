# NeuralNotwerk/SenseNova-Decision-4B-Glint-d1q

## Resumen

SenseNova-Decision-4B-Glint-d1q es una conversión cuantizada a 8 bits del modelo SenseNova-Decision-4B de SenseNova, publicada por NeuralNotwerk para el Glint Decision Server (`gds`). Se trata de un modelo de decisión y clasificación de texto que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado o contexto dado, y que está diseñado para ejecutarse sobre hardware de matrices enteras de Intel, AMD y NVIDIA, así como en CPU.

La build reencodea 200 matrices del trunk como códigos enteros de 8 bits (almacenados como 208 lineales enteros), dejando en coma flotante el embedding, la cabeza de clasificación de 255 filas, las normas y algunos componentes del gated-delta-net y de la atención. Frente al original, esta versión elimina la torre de visión y las dos cabezas de localización (cajas y tramos temporales), por lo que solo procesa texto.

Su relevancia radica en que demuestra una cuantización GPTQ de activaciones y pesos a 8 bits calibrada con tráfico real de decisión (161 peticiones, 401 preguntas, 345.467 tokens) que conserva el comportamiento del modelo en float32 con una diferencia media de 0,0101 a 0,0108 en los backends evaluados, a cambio de cambiar entre el 0,8 % y el 2,5 % de las decisiones en umbrales de 0,5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Trunk híbrido de 32 capas con atención completa cada cuarta capa y bloques gated-delta-net; cabeza de clasificación separada de 255 filas |
| Parametros totales | 4B (modelo base); el tamaño del repo es de 6,1 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos de 8 bits por activaciones de 8 bits (formato `d1q`, 208 lineales enteros) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`sensenova-decision-4b-w8a8.d1q.safetensors`); solo ejecutable en Glint Decision Server |

## Arquitectura y entrenamiento

El modelo base SenseNova-Decision-4B es un transformer híbrido de 32 capas en el que cada cuarta capa aplica atención completa sobre la secuencia y el resto de bloques emplean gated-delta-net, junto con matrices de proyección de feed-forward y una cabeza de clasificación separada de 255 filas. En esta build se mantienen en entero las proyecciones de gated-delta-net y atención y las matrices de feed-forward de las 32 capas; permanecen en float el embedding, la cabeza de clasificación, las normas, la convolución del gated-delta-net, las puertas, la recurrencia, la norma de salida y los productos de atención.

La cuantización se realizó mediante GPTQ: cada código se resolvió contra estadísticas de activación obtenidas de 161 peticiones reales de decisión (401 preguntas y 345.467 tokens, con una matriz Hessiana sobre 102.446 filas de tokens por cada entrada) y ninguna ponderación fue redondeada. La build se generó desde la revisión `f48ea9667c425ceb47a5caff4fcd4946a59f1020` del modelo original, ejecutando la referencia con transformers 5.7.0 y torch 2.11.0, mientras que el original fija transformers 5.13.1. No se aplicó ecualización de canales. Las peticiones de calibración se seleccionaron mediante una regla escrita que ajusta el presupuesto de tokens y que está documentada en `docs/sensenova.md` del repositorio de Glint.

## Capacidades

- Clasificación de texto y respuesta de preguntas tipadas sobre un estado: `noul` (sí/no), `choice` (de 1 a 255 opciones) y `score` (de 1 a 10 niveles entregados como array).
- Modelo de decisión orientado a puntuación con umbral configurable y perfil de respuesta `raw`, el predeterminado del original.
- Ejecución sobre backends CPU, CUDA, HIP, SYCL y Vulkan a través de Glint Decision Server.
- Soporte multilingüe en inglés y chino.
- Modelo solo de texto: no procesa imagen ni vídeo, y no atiende preguntas `box` ni `temporal_grounding` (devuelve HTTP 400).
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación binaria de textos candidatos o solicitudes en pipelines de moderación: el modelo responde preguntas `noul` sobre un estado y permite aplicar un umbral alejado de 0,5 para compensar la variación entre backends.
- Enrutamiento entre opciones acotadas: con preguntas `choice` de hasta 255 opciones se puede seleccionar la categoría de una petición o de un documento sin reentrenar la cabeza de salida.
- Priorización mediante puntuaciones graduadas: las preguntas `score` de 1 a 10 niveles permiten ordenar tickets, leads o solicitudes según un criterio definido en la propia petición.
- Evaluación de prompts y modelos con hardware heterogéneo: al descargar la inferencia sobre matrices enteras, permite verificar en CPU, GPU Intel, AMD y NVIDIA que el comportamiento numérico se mantiene, con sumas enteras idénticas bit a bit a la simulación en Python (208 de 208 productos de una petición de referencia).
- Despliegue en entornos sin GPU: el backend CPU ejecuta el modelo a unos 44 tokens por segundo en 10 hilos ocupados, suficiente para volúmenes bajos de decisiones por lotes.
- Servicio de decisión de baja latencia: con una mediana de 132 ms en CUDA (RTX 4090) para peticiones de menos de 1.500 tokens y 8.030 tokens por segundo, es adecuado para clasificación en línea de contenido corto.
- Investigación sobre cuantización W8A8 calibrada con datos reales: la build incluye la receta de generación (`RECIPE.md`) y perfiles de error respecto a float32, lo que sirve de referencia para evaluar el impacto de la cuantización de activaciones en arquitecturas híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos reportados son de fidelidad numérica frente al modelo original en float32, medida sobre 106 peticiones reales retiradas de la calibración (399 respuestas: 333 `noul` y 66 `choice`; 219.395 tokens):

| Run | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|
| Glint, CPU | 0,0101 | 0,061 | 0,092 | 3 (0,8 %) |
| Glint, CUDA (RTX 4090) | 0,0108 | 0,058 | 0,113 | 4 (1,0 %) |
| Glint, HIP (Radeon AI PRO R9700) | 0,0105 | 0,071 | 0,092 | 10 (2,5 %) |
| Glint, SYCL (Arc Pro B70) | 0,0106 | 0,065 | 0,112 | 5 (1,3 %) |
| Glint, Vulkan (las tres tarjetas) | 0,0099 a 0,0104 | 0,062 a 0,075 | 0,08 a 0,10 | 6 a 8 |

Mediciones de velocidad para las mismas 106 peticiones (219.395 tokens), ejecutadas de una en una, con otro servicio cargado en cada tarjeta y con las GPU AMD y NVIDIA limitadas a 210 W y 150 W:

| | CUDA, RTX 4090 | HIP, R9700 | SYCL, Arc Pro B70 | Vulkan, 4090 / B70 / R9700 |
|---|---|---|---|---|
| 106 peticiones | 27,3 s | 32,4 s | 39,0 s | 71,6 / 76,6 / 80,0 s |
| Tokens por segundo | 8.030 | 6.760 | 5.620 | 3.070 / 2.860 / 2.740 |
| Mediana por peticion (<1.500 tokens) | 132 ms | 142 ms | 176 ms | 331 / 336 / 357 ms |

## Requisitos de hardware

- Tamaño del peso cuantizado: 6,1 GB en un único archivo safetensors; no se indica la VRAM exacta necesaria para inferencia en cada backend.
- GPU recomendadas según las mediciones publicadas: RTX 4090 (CUDA), Radeon AI PRO R9700 (HIP) y Arc Pro B70 (SYCL); también se ha validado Vulkan sobre las tres.
- CPU: ejecución funcional a unos 44 tokens por segundo con 10 hilos ocupados.
- No se indica si cabe en GPU de consumo; la RTX 4090 (24 GB) es la única GPU de gama de consumo citada en las pruebas y ejecuta el modelo íntegramente.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), con backends CPU, CUDA, HIP, SYCL y Vulkan; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 132 a 357 ms por petición de menos de 1.500 tokens y de 2.740 a 8.030 tokens por segundo según backend y tarjeta.
- Coste computacional: el coste de una petición es el tamaño del estado multiplicado por el número de preguntas, ya que el estado se relee para cada pregunta.
- Requisito de backend: el backend debe declarar soporte de full-attention (los cinco lo hacen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B-Glint-d1q (este) | 4B, W8A8 | no disponible | safetensors `d1q`, solo Glint | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en la fecha de creación |
| sensenova/SenseNova-Decision-4B (base) | 4B | no disponible | float original | Apache 2.0 | Hugging Face; incluye visión y cabezas de localización |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa publicada es frente al modelo base en float32: la diferencia media de salida es de 0,0101 a 0,0108 según backend, con entre el 0,8 % y el 2,5 % de decisiones cambiadas en un umbral de 0,5. Dos ejecuciones correctas de la propia build en backends distintos difieren entre sí una media de 0,012 a 0,014, ligeramente más que cada una respecto al modelo en float.

## Limitaciones y advertencias

- No sirve entrada multimodal: imágenes, vídeo, preguntas `box` y `temporal_grounding` han sido eliminadas y se rechazan con HTTP 400; para esas tareas debe usarse el modelo original.
- Solo se ejecuta en Glint Decision Server: no se puede cargar en frameworks estándar como transformers, vLLM o llama.cpp.
- Existe un 128 cuantizadores de activación de 8 bits en un trunk de 32 capas, de modo que una diferencia en el último bit de un float cambia códigos y provoca que entre el 1 % y el 3 % de las decisiones cambien con umbral 0,5, con variación según el backend. La recomendación del autor es usar umbrales alejados de 0,5 o el modelo en float cuando ese margen importe.
- No se ha medido el comportamiento de preguntas `score` sobre tráfico real: las 12 peticiones sintéticas en CPU dieron una media de 0,009 respecto a float32 sin cambios de nivel; tampoco se ha medido la simulación entera exacta más allá de 10 peticiones y falta validación con peticiones ajenas al tráfico del autor.
- Idiomas limitados a inglés y chino; no hay datos de rendimiento en castellano.
- El modelo es una versión cuantizada de un modelo de decisión; no se documentan evaluaciones de sesgo, robustez o alucinación.
- Los archivos de vectores de referencia y las peticiones de calibración y evaluación son privados porque provienen de tráfico real, lo que impide reproducir la evaluación completa.
- El repositorio presenta 0 descargas y 0 likes en la fecha de creación (27 de diciembre de 2026), por lo que no hay validación de la comunidad.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones de atribución e inclusión de aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/SenseNova-Decision-4B-Glint-d1q
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Repositorio del servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Documentación de la build en el repositorio (`docs/sensenova.md`): https://github.com/NeuralNotwerk/Glint-Decision-Server/blob/main/docs/sensenova.md
