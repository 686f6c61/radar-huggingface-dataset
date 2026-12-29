# NeuralNotwerk/d1-2B-Glint-d1q

## Resumen

d1-2B-Glint-d1q es una conversión cuantizada del modelo base LiquidAI/d1-2B al formato propietario `d1q` del servidor Glint Decision Server (gds), desarrollado por NeuralNotwerk. El modelo no es un generador de texto conversacional, sino un *decision model* de "sistema 1": responde preguntas tipadas (`noul`, `choice`, `score` y cajas sobre imágenes) acerca de un estado que puede incluir texto, imágenes y vídeo. Está pensado para ejecutarse en el hardware matricial de tarjetas Intel, AMD, NVIDIA o directamente en CPU.

El repositorio no contiene un único modelo, sino un conjunto de builds calibrados del mismo modelo base de 2 mil millones de parámetros, con diferentes combinaciones de precisión: int8×int8 (w8a8), int4×int4 con secciones críticas a 8 bits, FP8, MXFP8, NVFP4, MXFP4 y variantes mixtas. Los pesos se han cuantizado mediante GPTQ con estadísticas de activación de peticiones reales, buscando los factores de escala mediante búsqueda sobre esas mismas estadísticas. La torre de visión se distribuye aparte, sin cuantizar, en bfloat16.

La relevancia del proyecto reside en su enfoque de despliegue: un servidor especializado y pequeño que ejecuta un único tipo de tarea (clasificación y puntuación con salidas tipadas) de forma nativa en las unidades matriciales de todo tipo de aceleradores, incluidas NPUs (RK3588) y GPU integradas. El modelo base es LiquidAI/d1-2B y la licencia declarada es LFM 1.0 (lfm1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base LiquidAI/d1-2B; los ficheros mencionan matrices de atención, feed-forward y convolución, lo que apunta a una arquitectura híbrida con capas convolucionales) |
| Parametros totales | 2B (según el nombre del modelo y el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8×int8, int4×int4 (parcial y total), int4×int8, FP8, MXFP8, NVFP4, MXFP4, y variantes mixtas por secciones (críticas a 8 bits, resto a 4 bits) |
| Idiomas soportados | No disponibles |
| Licencia | other / lfm1.0 |
| Formato de pesos | safetensors con extensión `.d1q.safetensors` (formato propietario de Glint); torre de visión en `.safetensors` bfloat16 |

Tabla de ficheros del repositorio:

| Fichero | Contenido | Tamano |
|---|---|---|
| `d1-2b-w8a8.d1q.safetensors` | int8 pesos × int8 activaciones, todas las matrices (recomendado por el autor) | 1,99 GB |
| `d1-2b-int4.d1q.safetensors` | int4×int4 en el 61% del trabajo (FFN L8-L23, conv pares), atención y capas 0-7 a 8 bits | 1,5 GB |
| `d1-2b-int4-late.d1q.safetensors` | 32 de 142 matrices a int4×int4 (FFN y conv de capas 16-23), resto a 8 bits (30% del trabajo a 4 bits) | 1,8 GB |
| `d1-2b-int4-all.d1q.safetensors` | todas las matrices int4×int4 | 1,3 GB |
| `d1-2b-w4a8.d1q.safetensors` | pesos int4 × activaciones int8, todas las matrices | 1,3 GB |
| `d1-2b-fp8.d1q.safetensors` | FP8 pesos y activaciones, todas las matrices | 2,0 GB |
| `d1-2b-mxfp8.d1q.safetensors` | MXFP8 (escala por 32 pesos), activaciones FP8 | 2,0 GB |
| `d1-2b-nvfp4.d1q.safetensors` | NVFP4 en el 23% del trabajo, FP8 en el resto | 1,8 GB |
| `d1-2b-nvfp4-ffn.d1q.safetensors` | NVFP4 en todas las matrices feed-forward (77% del trabajo), FP8 en el resto | 1,5 GB |
| `d1-2b-mxfp4.d1q.safetensors` | MXFP4 en el 39% del trabajo, FP8 en el resto | 1,7 GB |
| `d1-2b-mxfp4-ffn.d1q.safetensors` | MXFP4 en todas las matrices feed-forward (77% del trabajo), FP8 en el resto | 1,5 GB |
| `d1-2b.vision.safetensors` | torre de visión y proyector, 138 tensores, bfloat16 original | 379 MB |
| `release/` | tokenizer, config, tokenizer config, calibración y processor config | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre el entrenamiento del modelo base LiquidAI/d1-2B en los datos proporcionados; esta ficha solo puede describir el proceso de cuantización realizado por NeuralNotwerk. La cuantización se aplicó mediante GPTQ: cada código de peso se resolvió frente a estadísticas de activación recogidas de peticiones reales, y los factores de escala se obtuvieron por búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondeó de forma directa. En los ficheros enteros, las activaciones usan un factor de paso calibrado por matriz; en los ficheros de punto flotante, el paso de cada fila se deriva en tiempo de ejecución de su valor máximo, y los pesos se resolvieron teniendo en cuenta el ruido que introduce ese paso dinámico.

La distribución por capas es relevante: los ficheros con nombre a secas 4 bits (`int4`, `mxfp4`, `nvfp4`) mantienen la atención y otras secciones críticas a 8 bits, mientras que el sufijo `-all` aplica 4 bits a todas las matrices. El fichero int4 concentra el 61% del trabajo de multiplicación en int4×int4 (feed-forward de L8-L23 y convoluciones pares), y `int4-late` solo baja 32 de las 142 matrices a 4 bits. Los formatos NVFP4 solo son nativos en NVIDIA Blackwell, y el autor advierte explícitamente de que no los ha probado en esa plataforma; tampoco existe un "NVFP8" en la definición de NVIDIA, por lo que las secciones críticas de los ficheros NVFP4 usan FP8.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul` (sí/no/no se sabe), `choice` (elección entre opciones), `score` (puntuación) y detección de cajas sobre imágenes.
- Procesamiento de estados multimodales formados por texto, imágenes y vídeo (requiere cargar la torre de visión con `--vision`).
- Clasificación y puntuación como tarea principal del "sistema 1" del servidor Glint Decision Server.
- No es un generador de texto conversacional ni un asistente de chat: no se documentan capacidades de generación libre, razonamiento multi-paso ni tool calling.
- No se documentan capacidades de function calling, agentes ni modo think.
- Capacidades multilingües: no disponibles (no se indican idiomas soportados).
- Ejecución nativa en CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada), CUDA Blackwell (no probado), Vulkan (Intel, AMD, NVIDIA), Metal (Apple) y NPU Rockchip RK3588.

## Casos de uso

- Moderación de contenido en una plataforma de imágenes y vídeo: el modelo responde preguntas tipadas (`noul`, `score`) sobre fotogramas y texto asociado, y la torre de visión permite analizar imágenes y vídeo. Al no necesitar generación de texto, la latencia es baja y el coste por petición pequeño.
- Clasificación de tickets de soporte por categoría y prioridad: con la pregunta de tipo `choice`, el modelo asigna cada petición a una cola predefinida; la variante w8a8 mantiene las respuestas prácticamente idénticas al modelo float32 (solo 17 respuestas de 3.333 cambiadas, 0,5%).
- Enrutamiento de peticiones en un sistema multiagente: usar el tipo `choice` para dirigir cada consulta al agente especializado adecuado, aprovechando la ejecución nativa en SYCL, HIP o CUDA según la GPU disponible en el clúster.
- Evaluación automática de calidad de imágenes generadas: la pregunta de tipo `score` y las cajas delimitadoras permiten puntuar y localizar defectos sin un LLM generativo, con una latencia de 8 ms a 419 ms en CUDA y de 10 ms a 330 ms en HIP (medidos sobre ejecuciones de 109 a 9.288 tokens).
- Control de estado en robótica o dispositivos embebidos: la variante int4 (1,3-1,5 GB) o la ejecución en NPU Rockchip RK3588 (214 tokens/s vía HTTP en la build w8a8) permiten desplegar el modelo en hardware de bajo consumo para clasificar estados sensoriales.
- Verificación duplicada en pipelines de datos: usar el modelo en CPU (ejecución lenta pero funcional, 253 tokens/s en la build w8a8) como segunda opinión sobre decisiones tomadas por un modelo mayor, comparando las respuestas tipadas.
- Filtrado de vídeo en ingesta: la torre de visión compartida entre todos los ficheros permite usar el mismo pipeline para fotogramas de vídeo con distintas builds según el hardware disponible, desde GPU integrada Intel vía Vulkan hasta GPU NVIDIA vía CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Como métrica propia del autor, se reportan tasas de divergencia de respuestas frente al modelo float32 sobre 3.333 ejecuciones:

| Fichero | Media de divergencia | Percentil 99 | Máximo | Respuestas cambiadas |
|---|---|---|---|---|
| `d1-2b-w8a8` | 0,0050 | 0,029 | 0,092 | 17 (0,5%) |
| `d1-2b-w4a8` | 0,0239 | 0,138 | 0,364 | 101 (3,0%) |

Con rendimiento por plataforma (build w8a8, ejecuciones de 109 / 2.346 / 9.288 tokens):

| Plataforma | Latencia |
|---|---|
| SYCL Intel B50 | 33 / 266 / 1.800 ms |
| SYCL Intel B70 | 18 / 124 / 1.100 ms |
| HIP AMD | 10 / 75 / 330 ms |
| CUDA NVIDIA (hasta Ada) | 8 / 80 / 419 ms |
| Vulkan Intel | 33 / 432 / 2.400 ms |
| Vulkan AMD | 16 / 158 / 818 ms |
| Vulkan NVIDIA | 29 / 210 / 1.286 ms |
| CPU | ejecución lenta, 253 tokens/s |
| NPU Rockchip RK3588 | 214 tokens/s (134 tokens, vía HTTP) |

## Requisitos de hardware

- VRAM estimada para inferencia según el fichero elegido: entre 1,3 GB (int4-all y w4a8) y 2,0 GB (w8a8, fp8, mxfp8), más 379 MB si se carga la torre de visión.
- Cabe holgadamente en GPU de consumo: las builds de 1,3-2,0 GB pueden ejecutarse en cualquier GPU con 4 GB o más de VRAM, además de en CPU y en GPU integradas.
- GPU recomendadas: NVIDIA hasta Ada con CUDA (8-80-419 ms en w8a8), AMD con HIP (10-75-330 ms), Intel Arc con SYCL (B70: 18-124-1.100 ms) o Vulkan. NVIDIA Blackwell solo con CUDA nativo, pero el autor indica que NVFP4 no se ha probado en esa plataforma.
- NPU: Rockchip RK3588 ejecuta la build w8a8 a 214 tokens/s (134 tokens, vía HTTP).
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), disponible en https://github.com/NeuralNotwerk/Glint-Decision-Server. Los ficheros `.d1q.safetensors` solo corren en Glint; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. La API es HTTP y la torre de visión se activa con `--vision`.
- Latencia y throughput: ver tabla de benchmarks; el fichero int4 con el 61% del trabajo a 4 bits y `int4-late` con el 30% no tienen mediciones de latencia publicadas en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base LiquidAI/d1-2B ni de modelos comparables en la información proporcionada, por lo que la comparativa de calidad no está disponible. A nivel de artefacto, la comparación natural es entre las propias builds del repositorio:

| Build | Trabajo a 4 bits | Tamano | Divergencia frente a float32 | Estado según el autor |
|---|---|---|---|---|
| w8a8 | 0% | 1,99 GB | 0,0050 / 0,029 / 0,092 | Recomendada |
| int4 | 61% | 1,5 GB | no disponible | no disponible |
| int4-late | 30% | 1,8 GB | no disponible | no disponible |
| int4-all | 100% | 1,3 GB | no disponible | no disponible |
| w4a8 | 100% pesos | 1,26 GB | 0,0239 / 0,138 / 0,364 | Fuera de los límites aceptados por el autor |
| fp8 / mxfp8 | 0% (float) | 2,0 GB | no disponible | no disponible |
| nvfp4 / nvfp4-ffn | 23% / 77% | 1,8 / 1,5 GB | no disponible | No probado en Blackwell |

## Limitaciones y advertencias

- La build `w4a8` se declara explícitamente "fuera de los límites" de calidad aceptados por el autor: 101 de 3.333 respuestas cambiadas (3,0%) y divergencia máxima de 0,364. Solo debe usarse si se acepta esa pérdida.
- Las builds NVFP4 no se han ejecutado en NVIDIA Blackwell, la única plataforma donde el formato es nativo; en el resto de plataformas se ensanchan a FP8 o int8.
- Los pesos en formato `.d1q.safetensors` solo funcionan en Glint Decision Server; no son cargables en frameworks estándar (transformers, llama.cpp, vLLM) sin conversión adicional.
- La torre de visión no está cuantizada y es un fichero separado de 379 MB; sin ella el modelo no procesa imágenes ni vídeo.
- El modelo está diseñado para responder preguntas tipadas, no para generar texto libre; usarlo fuera de ese paradigma no está soportado ni documentado.
- No se indican idiomas soportados, longitud de contexto ni datos de sesgos; no se han publicado benchmarks estándar de calidad.
- La licencia lfm1.0 (LFM Open License) impone condiciones de uso comercial que deben revisarse antes de desplegar en producción; el autor la etiqueta como `other`.
- El fichero `d1-2b-int4` y otras variantes mixtas no tienen métricas de divergencia publicadas, por lo que su impacto en calidad es desconocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 26 de diciembre de 2026; el ecosistema de herramientas alrededor de Glint es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/d1-2B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Glint Decision Server (repositorio): https://github.com/NeuralNotwerk/Glint-Decision-Server
- Licencia en el repositorio: fichero `LICENSE` del propio repositorio de Hugging Face (licencia lfm1.0)
