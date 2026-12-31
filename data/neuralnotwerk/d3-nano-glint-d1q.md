# NeuralNotwerk/d3-nano-Glint-d1q

## Resumen

d3-nano-Glint-d1q es una conversión cuantizada del modelo base vllm-sr/d3-nano realizada por NeuralNotwerk para su uso exclusivo en Glint Decision Server (`gds`), un servidor ligero que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo no es un LLM generativo de propósito general: es un modelo de decisión/clasificación que devuelve respuestas estructuradas y solo se ejecuta dentro del ecosistema Glint.

El repositorio ofrece múltiples formatos numéricos derivados del original mediante GPTQ con calibración sobre estadísticas de activaciones reales: matrices del modelo de lenguaje re-codificadas en enteros de 8 y 4 bits o floats de precisión reducida, mientras que el tower de visión y su projector se copian sin cuantizar. El artefacto principal `d3-nano-w8a8.d1q.safetensors` ocupa 3,42 GB y es el único formato que el autor marca como dentro de sus límites de fidelidad (3 de 180 respuestas cambiadas en el peor caso, 1,7 %).

Es relevante ahora porque demuestra un enfoque de despliegue en hardware de matrices enteras (Intel, AMD, NVIDIA y CPU, además de NPU Rockchip RK3588) con calibración por matriz y métricas de fidelidad explícitas frente al modelo float32, algo poco habitual en cuantizaciones publicadas. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión/clasificación derivado de vllm-sr/d3-nano; incluye tower de visión con projector y capas con módulos gdn_in/gdn_out, feed-forward y atención) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int4 x int8 (w4a8), int4 x int4 con secciones críticas int8, int4 x int4 completo (int4-all), FP8 E4M3, MXFP8 (E4M3 con escala de potencia de dos cada 32); visión sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con extensión `.d1q` (formatos propios de Glint Decision Server); incluye directorio `release/` con los ficheros del original que lee `gds` |

Tamaños de los ficheros publicados:

| Fichero | Formato | Tamano |
|---|---|---|
| d3-nano-w8a8.d1q.safetensors | 8 bits pesos x 8 bits activaciones | 3,42 GB |
| d3-nano-w4a8.d1q.safetensors | 4 bits pesos x 8 bits activaciones | 2,73 GB |
| d3-nano-int4.d1q.safetensors | 4x4 bits con secciones críticas en 8x8 | 3,35 GB |
| d3-nano-int4-all.d1q.safetensors | 4x4 bits en todas las matrices | 2,73 GB |
| d3-nano-fp8.d1q.safetensors | FP8 E4M3 | 3,42 GB |
| d3-nano-mxfp8.d1q.safetensors | MXFP8 | 3,46 GB |
| d3-nano.vision.safetensors | visión y projector, sin cuantizar | no disponible |

El tamaño total del repositorio es de 32,2 GB.

## Arquitectura y entrenamiento

No se dispone de detalles de entrenamiento del modelo base vllm-sr/d3-nano en la información proporcionada (datos, número de tokens, composición del dataset, RLHF/DPO). La información describe el proceso de conversión: de las 150 matrices del modelo de lenguaje, almacenadas como 156 lineales enteras, se re-codificaron en códigos de 8 y 4 bits, enteros o float. La cuantización emplea GPTQ, que resuelve cada código de peso frente a estadísticas de activación de peticiones reales, y las escalas de peso se obtienen mediante una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea directamente.

En los ficheros enteros, los pasos de entrada usan un factor de paso calibrado por matriz. En los ficheros float, el paso de cada fila se toma de su valor máximo en tiempo de ejecución y los pesos se resuelven contabilizando el ruido que esto introduce. En el formato `int4`, el 9 % del trabajo de multiplicación y el 2 % del fichero se ejecutan en int4 x int4 (salida feed-forward L19-L22, entrada feed-forward L20-L22), mientras que el 91 % restante y el 37 % del fichero permanecen en int8 x int8 (incluyendo los módulos gdn_in y gdn_out, la entrada y salida feed-forward restantes y la entrada y salida de atención). El tower de visión se copia tal cual del original, sin cuantizar.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` y `score`, según la definición de Glint Decision Server.
- Clasificación de texto (pipeline `text-classification` en Hugging Face).
- Procesamiento de imágenes y vídeo mediante el tower de visión y su projector, requeridos solo para entradas visuales.
- Ejecución en hardware de matrices enteras de Intel (SYCL), AMD (HIP), NVIDIA (CUDA, hasta Ada; Blackwell solo para formatos nativos como NVFP4, nunca probado por el autor), CPU, Vulkan (Intel, AMD, NVIDIA), Metal en Apple y NPU Rockchip RK3588.
- No se documentan tool calling, agentes, razonamiento multi-paso, modo thinking ni capacidades multilingües.

## Casos de uso

- Servidor de decisión integrado en pipelines propios: el modelo se usa dentro de Glint Decision Server para responder preguntas tipadas (`choice`, `score`, `noul`) sobre el estado de una aplicación, con formatos optimizados para el hardware disponible.
- Clasificación de texto en producción con presupuesto de memoria ajustado: con `d3-nano-w8a8.d1q` (3,42 GB) o `d3-nano-int4.d1q` (3,35 GB) y fidelidad de 3 respuestas cambiadas de 180, se puede desplegar clasificación de baja latencia en tarjetas de gama media.
- Inferencia acelerada en GPU de consumo o servidor NVIDIA: el formato w8a8 reporta 18.774 tokens/s en CUDA hasta Ada y 12.410 tokens/s en HIP (AMD), lo que permite atender volúmenes altos de peticiones por segundo.
- Despliegue en CPU sin GPU: aunque el autor indica "runs, not judged", el formato w8a8 está soportado en CPU, útil para entornos sin acelerador dedicado (siempre que se acepte la fidelidad no evaluada).
- Servicio de decisión multimodal: con `d3-nano.vision.safetensors` se pueden alimentar imágenes o vídeo, y el modelo responde preguntas de decisión o puntuación sobre el contenido visual.
- Análisis en dispositivo embebido: la FP32/FP16 y los formatos int4 están contemplados para Vulkan y NPU Rockchip RK3588; el w8a8 tiene soporte nativo declarado en RK3588 (sin probar), lo que abre escenarios de inferencia local en borde.
- Evaluación de cuantizaciones para investigación: el repositorio publica métricas de deriva frente al modelo float32 (media, percentil 99 y máximo de respuestas cambiadas sobre 180 ejecuciones), lo que sirve para estudiar el compromiso entre tamaño y fidelidad de cuantización por matriz.

## Benchmarks y rendimiento

No se publican benchmarks clásicos (MMLU, HumanEval, GSM8K). Se publican métricas de fidelidad y throughput frente al modelo float32 en el peor caso de 180 ejecuciones:

| Fichero | Deriva media / P99 / max (respuestas cambiadas de 180) | Estado del autor | Throughput declarado |
|---|---|---|---|
| d3-nano-w8a8.d1q | 0,0083 / 0,082 / 0,083 (3; 1,7 %) | Dentro de límites | SYCL 194 tokens/s; HIP 11.561; CUDA 12.410; CUDA Ada 18.774; Vulkan Intel 5.780; Vulkan AMD 5.267; Vulkan NVIDIA 6.423 |
| d3-nano-w4a8.d1q | 0,0332 / 0,194 / 0,210 (12; 6,7 %) | Fuera de límites | SYCL 12 respuestas cambiadas; resto sin probar |
| d3-nano-int4.d1q | 0,0083 / 0,058 / 0,061 (3; 1,7 %) | Dentro de límites | SYCL 3 respuestas cambiadas; resto sin probar |
| d3-nano-int4-all.d1q | 0,0835 / 0,570 / 0,576 (21; 11,7 %) | Fuera de límites, no recomendado | SYCL 21 respuestas cambiadas; resto sin probar |
| d3-nano-fp8.d1q | 0,0154 / 0,101 / 0,169 (4; 2,2 %) | Fuera de límites | SYCL 4 respuestas cambiadas; resto sin probar |
| d3-nano-mxfp8.d1q | 0,0173 / 0,118 / 0,120 (4; 2,2 %) | Fuera de límites | SYCL 4 respuestas cambiadas; resto sin probar |

## Requisitos de hardware

- VRAM estimada: al menos 2,73 GB para los ficheros int4 y 3,42 GB para w8a8, fp8 y mxfp8, más el tower de visión sin cuantizar (tamaño no disponible) si se procesan imágenes o vídeo.
- GPU recomendadas: NVIDIA desde Ada por soporte nativo de int8 (el autor indica CUDA hasta Ada; Blackwell solo para formatos nativos como NVFP4, quien avisa de que nunca lo ha ejecutado allí); AMD con HIP; Intel con SYCL; Vulkan en Intel, AMD y NVIDIA; Metal en Apple desde macOS 27 para FP8 y MX.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 3,5-4 GB libres para ejecutar los formatos int8 y float8 con el tower de visión, siempre que el backend soporte el formato (CUDA de Ada en adelante es el camino nativo más seguro).
- Opciones de despliegue: únicamente Glint Decision Server (`gds`); no hay soporte de llama.cpp, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput: no se publican latencias; en throughput el w8a8 alcanza 18.774 tokens/s en CUDA Ada, 12.410 en HIP, 11.561 en SYCL/CUDA y descarga a 194 tokens/s en SYCL; en Vulkan entre 5.267 y 6.423 tokens/s. El resto de formatos no tiene cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría. La comparativa interna entre los formatos del propio repositorio se resume en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo solo se ejecuta en Glint Decision Server; los pesos `.d1q` no son compatibles con otros runtimes.
- El formato `int4-all` está explícitamente no recomendado por el autor: 21 de 180 respuestas cambiadas (11,7 %).
- Los formatos `w4a8`, `fp8` y `mxfp8` quedan fuera de los límites de fidelidad del autor (4 o 12 respuestas cambiadas de 180), aunque se publican para quien acepte esa deriva.
- La mayoría de combinaciones hardware/formato están sin probar ("untested"); el autor solo ha medido de forma real CUDA hasta Ada, HIP, SYCL y Vulkan, y avisa de que NVFP4 (nativo en Blackwell) nunca se ha ejecutado en esa GPU.
- En CPU el formato w8a8 aparece como "runs, not judged": funciona pero no se ha evaluado la fidelidad.
- No se documentan idiomas soportados, datos de entrenamiento, contexto máximo ni sesgos conocidos del modelo base; no hay evidencia disponible sobre riesgo de alucinación en este formato de decisión.
- Licencia apache-2.0, sin restricciones comerciales indicadas, pero dependiente de la licencia y condiciones de Glint Decision Server y del modelo base vllm-sr/d3-nano.
- El repositorio es de diciembre de 2026 y tiene 0 descargas; no hay señales de comunidad ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/d3-nano-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de construcción: `RECIPE.md` dentro del repositorio del modelo (https://huggingface.co/NeuralNotwerk/d3-nano-Glint-d1q/blob/main/RECIPE.md)
