# NeuralNotwerk/strands-decider-2B-hobson-v21-Glint-d1q

## Resumen
`strands-decider-2B-hobson-v21-Glint-d1q` es una build cuantizada a 8 bits en el formato `d1q` del modelo `StrandsAgents/strands-decider-2B-hobson-v21`, publicada por el usuario NeuralNotwerk. No es un modelo de generacion de texto, sino un modelo de decision pensado para responder preguntas tipadas (`noul`, `choice` y `score`) sobre un estado dado, y solo funciona dentro del servidor Glint Decision Server (`gds`).

El modelo original es un adaptador LoRA de rango 16 mas una cabeza tipo pointer sobre `Qwen/Qwen3.5-2B-Base` (revision `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`). En esta version, el adaptador se ha fusionado en la base en float32 y 150 matrices del tronco se han re-codificado como enteros de 8 bits (156 linears enteros) mediante GPTQ, calibrado sobre 416 peticiones reales de decision (1.594 preguntas, 329.059 tokens).

Es relevante porque demuestra una via alternativa a la cuantizacion habitual: pesos y activaciones enteros con sumas reproducibles bit a bit, soporte para CPU y para los backends de GPU SYCL, HIP, CUDA y Vulkan, y una desviacion media frente al original en float32 de aproximadamente 0,005 puntos, con menos del 1,3 % de decisiones modificadas. El repo ocupa 2,4 GB en un unico safetensors w8a8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con gated-delta-net y atencion (24 capas), adaptador LoRA rango 16 fusionado mas cabeza pointer |
| Parametros totales | No disponible (nombre comercial "2B"; el repo de pesos ocupa 2,4 GB en w8a8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (estado y pregunta combinados; el servidor rechaza peticiones mayores con HTTP 400) |
| Tipos de cuantizacion | int8 pesos x int8 activaciones (w8a8), formato d1q de Glint |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato d1q (`strands-decider-2b-hobson-v21-w8a8.d1q.safetensors`, 2,4 GB) |

## Arquitectura y entrenamiento
El tronco es el de Qwen3.5-2B-Base, con 24 capas que combinan proyecciones de gated-delta-net (state-space recurrente) y proyecciones de atencion, mas las matrices feed-forward. Sobre esa base se aplica un adaptador LoRA de rango 16 y una cabeza pointer con su layer norm, que es lo que convierte el modelo en un decisor de preguntas tipadas en lugar de un generador de texto.

En la build d1q, las proyecciones gated-delta-net y de atencion y las matrices feed-forward de las 24 capas se almacenan como enteros de 8 bits. Permanecen en coma flotante el embedding, las normas, la convolucion gated-delta-net, los gates, la recurrencia, la norma de salida, los productos de atencion y la cabeza pointer con su layer norm. Segun la model card, cada codigo se resolvio con GPTQ contra estadisticas de activacion de 416 peticiones reales (1.594 preguntas, 329.059 tokens), sin redondeo directo de pesos. La model card no desglosa la composicion del dataset de entrenamiento original ni detalla el uso de RLHF o DPO.

## Capacidades
- Clasificacion y decision tipada: preguntas `noul` (si/no), `choice` (entre 2 y 255 opciones) y `score` (entre 2 y 10 niveles).
- Evaluacion de un "estado" textual junto con una pregunta, con un limite combinado de 4.096 tokens.
- Inferencia determinista a nivel de enteros: las sumas enteras coinciden bit a bit con la simulacion en Python (156 de 156 productos en una peticion golden) en todos los backends y tarjetas probados.
- Ejecucion en CPU y en GPU mediante backends SYCL, HIP, CUDA y Vulkan.
- No es un modelo generativo: no produccion texto libre, no admite tool calling, no ofrece modo thinking, ni vision, ni audio; las imagenes no se sirven.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso
- Enrutado de peticiones en un servidor de decision: el modelo responde `choice` entre hasta 255 opciones, por lo que encaja en un router de clasificacion de intenciones por debajo del limite de 4.096 tokens combinados.
- Filtrado binario de contenido o de politicas: las preguntas `noul` (si/no) permiten implementar guards con umbrales ajustados lejos de 0,5 para reducir el impacto de las decisiones modificadas por la cuantizacion.
- Puntuacion de calidad o de riesgo: las preguntas `score` en 2 a 10 niveles encajan en colas de priorizacion o scoring ligero, con desviacion media medida de 0,004 a 0,005 frente al modelo en float32.
- Decisiones en entornos sin GPU: el backend de CPU procesa 199 peticiones en 1.252,9 s (176 tokens/s, mediana de 3.644 ms en peticiones de menos de 1.500 tokens), adecuado para procesos batch o de baja frecuencia.
- Atencion en tiempo real con hardware de gama profesional: con CUDA sobre RTX 4090 los 199 requests tardan 11,7 s (18.789 tokens/s, mediana de 40 ms), util para un decisor sincronico dentro de un pipeline mayor.
- Despliegue sobre hardware Intel o AMD sin CUDA: los backends SYCL (Arc Pro B70, 18,5 s) y HIP (Radeon AI PRO R9700, 16,8 s) ofrecen 11.892 y 13.076 tokens/s respectivamente sobre el mismo conjunto de prueba.

## Benchmarks y rendimiento
No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card solo publica fidelidad frente al modelo original en float32 sobre 199 peticiones reales reservadas (699 respuestas: 567 `noul`, 132 `choice`; 219.907 tokens):

| Run | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|
| CPU | 0,0050 | 0,020 | 0,032 | 4 (0,6 %) |
| SYCL (Arc Pro B70) | 0,0049 | 0,023 | 0,033 | 5 (0,7 %) |
| HIP (Radeon AI PRO R9700) | 0,0048 | 0,021 | 0,033 | 3 (0,4 %) |
| CUDA (RTX 4090) | 0,0050 | 0,022 | 0,027 | 5 (0,7 %) |
| Vulkan (B70) | 0,0048 | 0,022 | 0,032 | 3 (0,4 %) |
| Vulkan (R9700) | 0,0048 | 0,021 | 0,032 | 6 (0,9 %) |
| Vulkan (RTX 4090) | 0,0051 | 0,021 | 0,035 | 9 (1,3 %) |

Rendimiento medido (peticiones una a una, con otras cargas en cada tarjeta, R9700 limitada a 210 W y RTX 4090 a 150 W, CPU con 20 hilos en un host ocupado):

| Run | 199 peticiones secuenciales | Tokens/s | Mediana (<1.500 tokens) | Peticion mas larga (2.322 tokens) |
|---|---|---|---|---|
| CPU | 1.252,9 s | 176 | 3.644 ms | 11.628 ms |
| SYCL (Arc Pro B70) | 18,5 s | 11.892 | 49 ms | 175 ms |
| HIP (Radeon AI PRO R9700) | 16,8 s | 13.076 | 55 ms | 175 ms |
| CUDA (RTX 4090) | 11,7 s | 18.789 | 40 ms | 128 ms |
| Vulkan (B70) | 37,2 s | 5.917 | 118 ms | 388 ms |
| Vulkan (R9700) | 41,8 s | 5.267 | 132 ms | 433 ms |
| Vulkan (RTX 4090) | 33,7 s | 6.534 | 108 ms | 340 ms |

## Requisitos de hardware
- VRAM: el fichero w8a8 ocupa 2,4 GB; no se publica el consumo maximo medido, pero el conjunto de pesos mas buffers de inferencia encaja en GPU consumer de forma holgada.
- GPU recomendadas: los backends probados son Arc Pro B70 (SYCL y Vulkan), Radeon AI PRO R9700 (HIP y Vulkan) y RTX 4090 (CUDA y Vulkan). No se han publicado pruebas en A100, H100 ni otras tarjetas.
- GPU consumer: si cabe, dado que el peso es de 2,4 GB y se ha ejecutado sobre una RTX 4090 en CUDA y Vulkan. No hay datos de tarjetas con menos memoria.
- Despliegue: exclusivamente en Glint Decision Server (`gds`), compilado con `cargo build --release` y `make -C kernels/cpu`; los backends `sycl`, `hip`, `cuda` y `vulkan` se compilan desde `kernels/<name>/`. No funciona en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 40 ms en CUDA (RTX 4090) para peticiones de menos de 1.500 tokens, 18.789 tokens/s; 176 tokens/s y mediana de 3.644 ms en CPU; mediana de 132 ms con Vulkan en R9700 (5.267 tokens/s).

## Comparativa con modelos similares
No disponible: no se proporcionan resultados de modelos comparables de la misma categoria (decisores con preguntas tipadas). Como referencia estructural, el modelo base `Qwen/Qwen3.5-2B-Base` es un modelo generativo de ~2B con contexto mayor que el limite practico de 4.096 tokens que impone este servidor, pero la informacion disponible no permite comparar metricas de rendimiento entre ambos.

## Limitaciones y advertencias
- Solo funciona en Glint Decision Server (`gds`): no es compatible con servidores de inferencia estandar ni con herramientas basadas en safetensors o GGUF convencionales.
- No es generativo y no admite imagenes; el trafico servido se reduce a las preguntas `noul`, `choice` y `score`.
- Limite estricto de 4.096 tokens para estado y pregunta combinados; las peticiones mas largas se rechazan con HTTP 400. Las pruebas realizadas no cubren estados cerca de ese limite (la peticion real mas larga medida tuvo 2.457 tokens).
- Hasta un 1,3 % de decisiones cambian frente al float32 y el conjunto de decisiones afectadas varia entre backends; la model card recomienda usar umbrales alejados de 0,5 cuando la decision es costosa. En CPU, las 4 decisiones cambiadas estaban entre las 81 respuestas donde las dos mejores opciones en float32 distaban menos de 0,1.
- Las preguntas de tipo `score` no existen en el trafico real del autor: solo se evaluaron sobre 40 peticiones inventadas (120 respuestas), con diferencia media de 0,004 a 0,005 y cambio maximo de un nivel.
- No se ha medido la evaluacion publicada del modelo original, ni peticiones fuera del trafico propio del autor.
- El repo no incluye los vectores golden ni las peticiones de calibracion y evaluacion (son privadas); `calib/strands/` permite reconstruir el proceso con peticiones propias.
- No existe build de 4 bits, mixta ni de ecualizacion.
- Se ha validado con `gds check` en todos los backends, pero no se ha servido por HTTP desde tarjeta ni empleado en produccion.
- Licencia Apache-2.0, heredada del original; se mantienen `LICENSE.md` del autor original (con sus notas sobre datos de entrenamiento) y `licenses/Qwen-LICENSE` (Alibaba Cloud, Apache-2.0). Conviene revisar las condiciones de los datos de entrenamiento citadas en el `LICENSE.md` original antes de un uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/strands-decider-2B-hobson-v21-Glint-d1q
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-hobson-v21
- Base original de Qwen: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
