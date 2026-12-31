# yyd7/VideoChat-Live-4B

## Resumen

VideoChat-Live-4B es un modelo de video-lenguaje para interacción proactiva en streaming, desarrollado por el grupo MCG-NJU (Universidad de Nankín) y publicado en el Hub bajo el usuario yyd7. A diferencia de los modelos vídeo-lenguaje convencionales, que responden únicamente a consultas sobre un vídeo ya cargado, está diseñado para procesar flujos de vídeo continuos y decidir por sí mismo cuándo intervenir, además de responder preguntas sobre lo que ocurre en pantalla.

El modelo es un fine-tuning de Qwen/Qwen3.5-4B con aproximadamente 4.539 millones de parámetros y licencia Apache 2.0, orientado a tareas de video-text-to-text y visual question answering. Su relevancia actual radica en que combina streaming de vídeo a baja frecuencia de muestreo (el ejemplo oficial usa 4 fps), memoria visual histórica configurable e interacción proactiva, capacidades poco habituales en modelos de su tamaño.

El repositorio incluye pesos en safetensors (9,1 GB) y se distribuye junto con un runtime de inferencia propio con adaptador opcional para vLLM. Existe una variante mayor, VideoChat-Live-Pro (35B-A3B, MoE), de la misma familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (fine-tune) |
| Parámetros totales | 4.539.265.536 (≈4,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la base Qwen/Qwen3.5-4B y se presenta como un modelo full-duplex de streaming vídeo-lenguaje. La arquitectura exacta de los adaptadores visuales, el mecanismo de memoria visual histórica (el runtime ofrece varios «visual-history profiles») y el presupuesto de contexto no se detallan en la información disponible.

El entrenamiento se ha orientado a dos objetivos declarados en las etiquetas del modelo: interacción proactiva y visual question answering sobre vídeo en streaming. El modelo card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el informe técnico está marcado como «coming soon». El runtime de inferencia admite perfiles de inferencia («inference-profile high» en el ejemplo) y una frecuencia de muestreo configurable (4 fps en el ejemplo oficial), lo que sugiere que la gestión de memoria visual se delega parcialmente al runtime y no solo al modelo.

## Capacidades

- Generación de texto condicionada por flujo de vídeo continuo (video-text-to-text).
- Respuesta a preguntas visuales sobre eventos en vídeo (visual question answering).
- Interacción proactiva: el modelo puede tomar la iniciativa para intervenir cuando detecta un evento relevante, sin esperar una pregunta explícita.
- Procesamiento full-duplex de streaming de vídeo, con perfiles de memoria visual histórica configurables.
- Comprensión de vídeo muestreado a baja frecuencia (4 fps en el ejemplo de la documentación).
- Capacidades multilingües limitadas a inglés y chino.
- No consta soporte explícito de tool calling, function calling ni de razonamiento multi-paso con etiquetas think en la información disponible.

## Casos de uso

- Videovigilancia y monitorización industrial: el modelo puede analizar un flujo de cámara a 4 fps y emitir alertas proactivas cuando detecta eventos definidos (por ejemplo, una persona recogiendo un objeto), evitando la necesidad de una consulta por fotograma.
- Asistentes en directo para retransmisiones: durante un evento en vivo, el modelo puede responder preguntas del espectador sobre lo ocurrido segundos atrás gracias a los perfiles de memoria visual histórica del runtime.
- Revisión asistida de grabaciones: integrado en un pipeline que extrae fotogramas y trazas JSONL (como el ejemplo de trace.jsonl), permite buscar eventos concretos en vídeos largos y generar resúmenes con marcas temporales.
- Automatización de accesibilidad: descripción proactiva de escenas para personas con discapacidad visual, aprovechando que el modelo decide cuándo una escena cambia lo suficiente como para merecer una descripción.
- Robots y agentes embebidos con cámara: al ser un modelo de 4,5B con licencia Apache 2.0, puede desplegarse en equipos con una GPU de gama media para percepción visual continua con interacción puntual.
- Análisis de reuniones y videollamadas: detección de momentos clave (levantar la mano, mostrar un objeto, cambio de presentación) con intervenciones proactivas en inglés o chino.
- Evaluación de calidad en líneas de producción: comparación de fotogramas consecutivos para detectar defectos y reportar solo los segmentos anómalos, reduciendo el coste de inferencia frente a un modelo por imagen.

## Benchmarks y rendimiento

El modelo card solo publica una vista de rankings cruzados entre benchmarks; los resultados numéricos completos están en la página del proyecto, no en la información disponible.

| Modelo | Tamaño | Rango medio proactivo | Rango medio percepción y memoria |
|---|---:|---:|---:|
| VideoChat-Live-Pro | 35B-A3B | 1,2 / 6 | 1,0 / 4 |
| VideoChat-Live-4B | 4B | 2,3 / 6 | 2,0 / 4 |
| GPT-Live-1.2 | no disponible | 2,8 / 6 | no disponible |
| OneStreamer | 4B | 7,8 / 6 | 3,3 / 4 |

Los rangos son posiciones medias (menor es mejor). No se han publicado resultados numéricos de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 9-10 GB solo para pesos (4,54B × 2 bytes), más los buffers de visión y la memoria visual histórica del runtime.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, en torno a 3 GB, sin contar la memoria de vídeo y las cachés. No se confirma en la documentación qué formatos cuantizados están soportados.
- GPU recomendadas: A100 40/80 GB o H100 para el perfil «high» con historial visual extenso; L40S o RTX 6000 Ada para despliegues de producción con vLLM.
- En GPU de consumo: debería caber en una RTX 4090 (24 GB) en bf16 con margen holgado; en una RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB (RTX 4070 Ti, 4080) probablemente requiera cuantización.
- Opciones de despliegue: el repositorio oficial proporciona un CLI (`python -m Inference.videochat_live.cli`) con parámetros `--model-path`, `--video`, `--question`, `--output`, `--fps` e `--inference-profile`. Existe un adaptador opcional para vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Solo se indica que el ejemplo usa 4 fps, lo que sugiere un objetivo de procesamiento en tiempo real a esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (rango medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoChat-Live-4B | 4,5B | No disponible | 2,3/6 proactivo; 2,0/4 percepción | Apache 2.0 | Hugging Face (yyd7) y GitHub MCG-NJU |
| VideoChat-Live-Pro | 35B-A3B (MoE) | No disponible | 1,2/6 proactivo; 1,0/4 percepción | No disponible | Hugging Face (yyd7) |
| OneStreamer | 4B | No disponible | 7,8/6 proactivo; 3,3/4 percepción | No disponible | No disponible |
| GPT-Live-1.2 | No disponible | No disponible | 2,8/6 proactivo | Propietaria | No disponible |

La comparativa se limita a los datos publicados en el model card. No hay datos para modelos vídeo-lenguaje de propósito general (por ejemplo, familias Qwen-VL o InternVL) que permitan una comparación directa en tareas proactivas.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 «likes» en el momento de la consulta; el modelo se ha publicado el 30 de diciembre de 2026, por lo que no existe validación independiente de la comunidad.
- El informe técnico no está publicado («coming soon»), lo que impide verificar detalles de entrenamiento, datos y metodología de evaluación.
- No se han publicado benchmarks numéricos absolutos; los rankings publicados son relativos a una muestra pequeña (4-6 modelos) y provienen del propio autor.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y es probable que no esté soportado.
- Riesgo de alucinación inherente a los modelos de 4-5B en tareas de percepción visual fina; no hay evaluación reportada de tasas de error.
- Al ser un fine-tune de Qwen/Qwen3.5-4B, hereda las limitaciones y sesgos del modelo base, que no se detallan aquí.
- La licencia Apache 2.0 permite uso comercial y modificación sin restricciones de atribución de «research only», pero conviene revisar las licencias de las dependencias del runtime (torch, torchvision, vLLM) antes de desplegar.
- El despliegue en producción depende de un runtime propio del repositorio de GitHub (MCG-NJU/VideoChat-Live) que no está cubierto por la licencia de los pesos; conviene auditar su licencia y mantenimiento.
- La gestión de memoria visual histórica se delega al runtime mediante perfiles; variaciones en estos perfiles pueden producir resultados inconsistentes entre entornos.

## Enlaces

- Hugging Face: https://huggingface.co/yyd7/VideoChat-Live-4B
- Página del proyecto: https://mcg-nju.github.io/VideoChat-Live/
- Repositorio de código e inferencia: https://github.com/MCG-NJU/VideoChat-Live
- Rama de la página del proyecto: https://github.com/MCG-NJU/VideoChat-Live/tree/homepage
- README de inferencia: https://github.com/MCG-NJU/VideoChat-Live/tree/main/Inference/README.md
- Variante Pro: https://huggingface.co/yyd7/VideoChat-Live-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
