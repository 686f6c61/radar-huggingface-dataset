# NeuralNotwerk/decider-2b-Glint-d1q

## Resumen

`NeuralNotwerk/decider-2b-Glint-d1q` es una compilación cuantizada a 8 bits enteros del modelo base `Mapika/decider-2b`, publicada por NeuralNotwerk para su uso exclusivo en Glint Decision Server (`gds`), un servidor ligero especializado en responder preguntas tipadas sobre un estado. El modelo no genera texto libre: resuelve consultas de tipo `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación), lo que lo convierte en un clasificador de decisión en lugar de un modelo conversacional genérico.

La conversión afecta a 150 matrices del tronco, almacenadas como 156 lineales enteras en formato `d1q`, con pesos y activaciones de 8 bits. Se ha eliminado la torre de visión del modelo original: esta versión es solo texto. Cada código ha sido resuelto mediante GPTQ contra estadísticas de activación obtenidas de 248 peticiones reales (711 preguntas, 321.350 tokens), sin redondeo de pesos.

Su relevancia radica en la eficiencia y la portabilidad: el repositorio ocupa 2,4 GB, funciona en CPU y en aceleradores Intel, AMD y NVIDIA mediante distintos backends (SYCL, HIP, CUDA, Vulkan) y mantiene una desviación media frente al modelo original en float32 de aproximadamente 0,006 en las respuestas, con entre el 0 % y el 1,6 % de decisiones modificadas según el backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con gated-delta-net y atención (24 capas), según la model card del original |
| Parametros totales | 2B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Probado hasta 9.802 tokens; máximo no disponible |
| Tipos de cuantizacion | 8-bit pesos x 8-bit activaciones (formato `d1q`), cuantización GPTQ; se mantienen en flotante embeddings, normas, convolución y recurrencia de la gated-delta-net, gates y productos de atención |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `decider-2b-w8a8.d1q.safetensors` (2,4 GB), más `release/tokenizer.json`, `config.json` y `decider_config.json` |

## Arquitectura y entrenamiento

El modelo base `Mapika/decider-2b` (revisión `7614a6c7ea5a047aa7d7bcfb1a0015469381c3e3`) combina bloques de gated-delta-net con bloques de atención en 24 capas. En esta conversión, las proyecciones de la gated-delta-net y de la atención, junto con las matrices feed-forward de las 24 capas, se re-codifican como enteros de 8 bits. Permanecen en flotante la matriz de embedding (que actúa también como matriz de salida), las normas, la convolución, los gates, la recurrencia, la norma de salida y los productos de atención.

No se ha realizado redondeo de pesos: cada código se ha obtenido resolviendo un problema GPTQ frente a estadísticas de activación extraídas de 248 peticiones reales de decisión (711 preguntas y 321.350 tokens). La versión excluye explícitamente la torre de visión del modelo original y está pensada para ejecutarse únicamente en Glint Decision Server, sobre hardware de matrices enteras de Intel, AMD y NVIDIA o en CPU.

## Capacidades

- Clasificación de decisión en tres tipos de pregunta: `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación por niveles).
- Evaluación de estado: responde preguntas tipadas sobre un estado dado, no sobre texto libre.
- Ejecución en CPU y en aceleradores de Intel (SYCL), AMD (HIP), NVIDIA (CUDA) y Vulkan.
- Inferencia en enteros de 8 bits con sumas bit a bit idénticas a la simulación Python de referencia (156 de 156 productos de una petición dorada en todos los backends).
- Procesamiento de contextos largos: probado hasta 9.802 tokens.
- Solo texto: la torre de visión del modelo original no está incluida.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; su API se limita a las preguntas tipadas de Glint.

## Casos de uso

- Moderación y enrutamiento de contenido: el modelo responde preguntas sí/no sobre un estado (por ejemplo, si un mensaje cumple una política), con una ventana de hasta 9.802 tokens que permite evaluar hilos completos en una sola petición.
- Selección de acción en pipelines automatizados: mediante preguntas `choice`, se elige entre varias alternativas (etiquetas, rutas, prioridades) con una latencia mediana de 35 ms en una RTX 4090 y 46 ms en una Arc Pro B70 para peticiones de menos de 1.500 tokens.
- Puntuación de riesgo o prioridad: el tipo `score` devuelve un nivel numérico utilizable para ordenar tickets, alertas o candidatos; la model card reporta una desviación media de 0,005–0,006 frente al modelo float32 en 120 respuestas `score` de prueba.
- Despliegue en entornos sin GPU: en CPU con 20 hilos, el modelo procesa 82 peticiones en 960,2 s (229 tokens/s) con una mediana de 2.095 ms, suficiente para tareas de clasificación por lotes.
- Sistemas de decisión con determinismo entre backends: la igualdad bit a bit de las sumas enteras con la simulación Python permite auditar resultados y reproducir decisiones entre CPU, SYCL, HIP, CUDA y Vulkan.
- Sustitución de un modelo 2B en float32 en servidores de decisión existentes: el formato `d1q` reduce el peso a 2,4 GB y mantiene las decisiones con un 0 %–1,6 % de cambios respecto al original, lo que facilita migrar sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una evaluación de fidelidad frente al modelo original en float32 sobre 82 peticiones reales retenidas (251 respuestas: 197 `noul`, 54 `choice`; 219.829 tokens):

| Ejecución | Diferencia media | Percentil 99 | Máxima | Decisiones cambiadas |
|---|---|---|---|---|
| CPU, temperatura 3.185 | 0,0059 | 0,036 | 0,042 | 4 (1,6 %) |
| SYCL (Arc Pro B70), 3.185 | 0,0057 | 0,028 | 0,039 | 2 (0,8 %) |
| HIP (Radeon AI PRO R9700), 3.185 | 0,0057 | 0,031 | 0,041 | 1 (0,4 %) |
| CUDA (RTX 4090), 3.185 | 0,0060 | 0,037 | 0,061 | 1 (0,4 %) |
| Vulkan (B70), 3.185 | 0,0058 | 0,026 | 0,041 | 3 (1,2 %) |
| Vulkan (R9700), 3.185 | 0,0056 | 0,028 | 0,056 | 0 (0,0 %) |
| Vulkan (RTX 4090), 3.185 | 0,0056 | 0,027 | 0,043 | 1 (0,4 %) |
| CPU, 0,05 (configuración de fábrica) | 0,0062 | 0,121 | 0,519 | 4 (1,6 %) |
| SYCL (B70), 0,05 | 0,0082 | 0,373 | 0,767 | 2 (0,8 %) |
| HIP (R9700), 0,05 | 0,0062 | 0,278 | 0,336 | 1 (0,4 %) |
| CUDA (RTX 4090), 0,05 | 0,0062 | 0,117 | 0,645 | 1 (0,4 %) |
| Vulkan (B70), 0,05 | 0,0100 | 0,486 | 0,739 | 3 (1,2 %) |
| Vulkan (R9700), 0,05 | 0,0052 | 0,142 | 0,424 | 0 (0,0 %) |
| Vulkan (RTX 4090), 0,05 | 0,0049 | 0,112 | 0,504 | 1 (0,4 %) |

Rendimiento medido por dispositivo (82 peticiones, una a una):

| Ejecución | Tiempo total | Tokens/s | Mediana (< 1.500 tokens) | Petición más larga (9.802 tokens) |
|---|---|---|---|---|
| CPU | 960,2 s | 229 | 2.095 ms | 38.791 ms |
| SYCL (Arc Pro B70) | 19,5 s | 11.262 | 46 ms | 1.012 ms |
| HIP (Radeon AI PRO R9700) | 17,4 s | 12.663 | 49 ms | 789 ms |
| CUDA (RTX 4090) | 11,7 s | 18.827 | 35 ms | 502 ms |
| Vulkan (B70) | 39,3 s | 5.590 | 108 ms | 1.815 ms |
| Vulkan (R9700) | 42,0 s | 5.233 | 119 ms | 1.898 ms |
| Vulkan (RTX 4090) | 35,0 s | 6.275 | 96 ms | 1.635 ms |

## Requisitos de hardware

- Tamaño del archivo de pesos: 2,4 GB en formato `d1q` int8, con lo que cabe íntegramente en tarjetas de gama de consumo con 8 GB o más de VRAM.
- Tarjetas verificadas en la evaluación: NVIDIA RTX 4090, AMD Radeon AI PRO R9700, Intel Arc Pro B70 y CPU con 20 hilos.
- Backends disponibles: `cpu`, `sycl`, `hip`, `cuda` y `vulkan`; cada uno se compila desde `kernels/<nombre>/` dentro del repositorio de Glint Decision Server.
- Throughput medido: 18.827 tokens/s en RTX 4090 con CUDA (11,7 s para 82 peticiones), 12.663 tokens/s en R9700 con HIP, 11.262 tokens/s en B70 con SYCL y 229 tokens/s en CPU.
- Condiciones de la medición: cada tarjeta tenía otro servicio cargado, la R9700 estaba limitada a 210 W y la RTX 4090 a 150 W.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `d1q` solo se ejecuta en Glint Decision Server.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeuralNotwerk/decider-2b-Glint-d1q` | 2B, int8 | probado hasta 9.802 tokens | desviación media 0,0056–0,0100 frente al float32 | Apache 2.0 | Hugging Face, solo en Glint |
| `Mapika/decider-2b` (base) | 2B, float32 | no disponible | con torre de visión incluida | Apache 2.0 | Hugging Face |
| Otros clasificadores de decisión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación no cubre contextos superiores a 9.802 tokens, los benchmarks publicados por el autor del modelo original ni peticiones ajenas al tráfico propio de NeuralNotwerk.
- La temperatura de las respuestas `noul` se mantiene en 0,05 (la configuración del original), cuando la model card indica que el valor calibrado es 3,185. A 0,05 casi todas las respuestas sí/no se leen como 0 o 1 y las respuestas cercanas a un empate pueden oscilar entre 0,1 y 0,6 en ejecuciones correctas. Las decisiones son iguales a ambas temperaturas; para probabilidades utilizables hay que aplicar `retemper.py` con 3,185.
- En logits (sí menos no), las respuestas se desplazan 0,10 de media y 0,56 como máximo frente al modelo float32, cuya diferencia mediana es de 3,4.
- Dos ejecuciones correctas en backends distintos pueden diferir hasta un 2,4 % en las decisiones, con una diferencia media de 0,005–0,007.
- El modelo solo funciona en Glint Decision Server; no hay soporte en otras herramientas de inferencia.
- Es un modelo solo texto: no dispone de torre de visión y no puede procesar imágenes.
- No genera texto libre ni admite tool calling, agentes o razonamiento multi-paso.
- El modelo no tiene descargas ni likes en el momento de la consulta y su fecha de publicación es el 27 de diciembre de 2026; no hay historial de validación externo.
- Idiomas soportados no disponibles: la model card no detalla cobertura lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/decider-2b-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-2b
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revisión del modelo base: `Mapika/decider-2b@7614a6c7ea5a047aa7d7bcfb1a0015469381c3e3`
- Script de recalentado: `calib/decider/retemper.py` en el repositorio de Glint Decision Server
