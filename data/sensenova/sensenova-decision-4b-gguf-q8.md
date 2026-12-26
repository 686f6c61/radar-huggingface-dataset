# sensenova/SenseNova-Decision-4B-GGUF-Q8

## Resumen

SenseNova-Decision-4B es un modelo multimodal ligero de 4.213.637.124 parámetros (4,2 B) desarrollado por SenseNova, la organización de IA abierta vinculada a SenseTime. No es un modelo generativo de texto libre: es un **modelo de decisión** que unifica predicción estructurada, grounding espacial y grounding temporal sobre entradas de texto, imagen y vídeo, y devuelve siempre salidas tipadas en JSON (distribuciones de probabilidad sobre opciones, probabilidad de verdad, puntuación esperada, cajas delimitadoras normalizadas o intervalos temporales de eventos).

La relevancia inmediata de esta ficha concreta es que se trata de la variante **GGUF Q8_0** (identificador `sensenova/SenseNova-Decision-4B-GGUF-Q8`), publicada el 24 de diciembre de 2026 y pensada para inferencia local cuantizada con un CLI de dos ficheros: el GGUF principal (`SenseNova-Decision-4B-Q8_0.gguf`) y un proyector de visión compartido en F16 (`mmproj-SenseNova-Decision-4B-F16.gguf`), con un total de 5,174 GB. El modelo base emplea una arquitectura de la familia Qwen3.5 (según las etiquetas del repositorio) con una ventana de contexto de hasta 256K tokens y licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Su interés práctico reside en sustituir pipelines de clasificación, enrutado y verificación por un único modelo pequeño que expone probabilidades calibradas en lugar de texto libre, algo útil cuando se necesita integrar decisiones en sistemas deterministas con umbrales configurables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal de la familia Qwen3.5 (texto, imagen y vídeo) con cabezas de decisión tipadas; detalles internos no disponibles |
| Parametros totales | 4.213.637.124 (4,2 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; cabezas de decisión a su precisión original; proyector de visión F16 compartido con la variante Q4 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo + mmproj); también existe versión Safetensors y GGUF original |
| Tamano del repositorio | 5,2 GB (Q8_0: 4,502 GB + proyector F16: 0,672 GB; total 5,174 GB) |
| Modalidades de entrada | Texto, imagen y un vídeo por petición |
| Formato de salida | JSON con resultados indexados por ID de pregunta bajo la clave `answers` |
| Pipeline declarado | text-classification |

## Arquitectura y entrenamiento

El modelo es un multimodal de 4,2 B parámetros construido sobre la familia Qwen3.5, según las etiquetas del repositorio en Hugging Face, que acepta contexto, preguntas y respuestas candidatas, opcionalmente acompañados de imágenes o de un vídeo. A diferencia de un LLM convencional, incorpora **cabezas de decisión** especializadas que producen salidas estructuradas en lugar de tokens de texto libre: distribución sobre opciones (`choice`), probabilidad de que un enunciado sea verdadero en `[0,1]` (`noul`), probabilidades sobre 1–10 niveles ordinales más puntuación esperada (`score`), cajas delimitadoras normalizadas `x1, y1, x2, y2` (`bbox`) y tiempos de inicio y fin de evento (`temporal`).

En esta variante Q8 se separaron los pesos de visión del GGUF original y se cuantizó a Q8_0 el modelo de lenguaje en BF16, manteniendo las cabezas de decisión en su precisión original. El proyector multimodal se distribuye aparte en F16 y es compartido entre las variantes Q8 y Q4. El autor indica que esta variante superó los 16 ejemplos (inglés y chino) que cubren texto, imagen y vídeo sobre una NVIDIA H100. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación de intención y enrutado de peticiones a herramientas mediante elección múltiple sobre 1–255 candidatos con distribución de probabilidades.
- Verificación de contenido: probabilidad de que un enunciado sea verdadero (`noul`), útil para filtrado de hechos y selección de evidencia.
- Puntuación ordinal en escalas de 1 a 10 con puntuación esperada calculada, adecuada para ranking y evaluación subjetiva cuantificada.
- Grounding espacial: localización de objetos y devolución de coordenadas de caja normalizadas `x1, y1, x2, y2`.
- Grounding temporal en vídeo: detección de eventos con marcas de inicio y fin de intervalo temporal.
- Comprensión de vídeo y respuesta a preguntas sobre vídeo, con soporte para un vídeo por petición.
- Procesamiento conjunto de texto, imagen y vídeo en una misma petición.
- Salidas tipadas en JSON, integrables en sistemas deterministas con umbrales de probabilidad.
- Multilingüe en chino e inglés.
- **No** realiza generación de texto libre ni diálogo abierto: la interfaz devuelve únicamente predicciones estructuradas.

## Casos de uso

- **Enrutado de peticiones a herramientas en asistentes**: el modelo recibe la consulta del usuario como contexto y una lista de herramientas candidatas como opciones (`choice`, hasta 255), y devuelve la distribución de probabilidad sobre cada herramienta. Permite fijar un umbral de confianza y escalar a revisión humana cuando la probabilidad no supere un valor dado.
- **Moderación y verificación de afirmaciones**: con el modo `noul`, se evalúa la probabilidad de verdad de cada enunciado generado por otro sistema, lo que permite construir un filtro secundario de alucinaciones en pipelines de atención al cliente o generación aumentada por recuperación.
- **Inspección visual en líneas de producción**: usando `bbox` sobre imágenes, se localizan objetos concretos con coordenadas normalizadas, integrables en sistemas de control de calidad que necesitan la posición además de la clase detectada.
- **Análisis de vídeo con búsqueda temporal**: con `temporal`, se localizan intervalos de inicio y fin de eventos (por ejemplo, una acción concreta en una grabación), lo que permite indexar vídeos largos y saltar directamente al fragmento relevante sin transcripción previa.
- **Evaluación automatizada de calidad percibida**: con `score`, se puntúan candidatos en escalas ordinales de 1 a 10 y se obtiene la puntuación esperada, útil para ranking de respuestas, anuncios o descripciones generadas.
- **Selección de evidencia en sistemas de recuperación**: se presentan varios fragmentos recuperados como opciones de tipo `choice` y el modelo devuelve la distribución sobre ellos, sirviendo de re-ranker multimodal cuando la evidencia incluye imágenes o fotogramas de vídeo.
- **Despliegue local sin GPU de gama alta**: al estar en GGUF Q8_0 con CLI propio de dos ficheros y un total de 5,174 GB de pesos, puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de clasificación y grounding por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación aportado por el autor es que la variante Q8_0 superó los 16 ejemplos de inglés y chino (texto, imagen y vídeo) del proyecto sobre una NVIDIA H100, sin métricas numéricas publicadas.

## Requisitos de hardware

- **VRAM estimada**: los pesos suman 5,174 GB (Q8_0 de 4,502 GB más proyector F16 de 0,672 GB). Con caché KV y overhead de inferencia, el requisito práctico se sitúa por encima de los 6 GB de VRAM; el valor exacto no está publicado.
- **GPU recomendadas**: el autor ha validado con NVIDIA H100. Para uso con CUDA se requiere instalar CUDA Toolkit, Ninja y CMake y compilar con `-DCMAKE_CUDA_ARCHITECTURES` acorde a la capacidad de cómputo de la GPU.
- **GPU de consumo**: por tamaño de pesos (5,2 GB) el modelo es compatible con GPU de consumo con 8 GB o más de VRAM, como modelos de la clase RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070; no hay cifras de rendimiento publicadas para estas tarjetas.
- **Opciones de despliegue**: CLI de dos ficheros incluido en el repositorio `OpenSenseNova/SenseNova-Decision` (rama revisada `6320962c`), que admite entrada por `stdin` en JSON; el GGUF original ofrece `run.sh` y `run.cmd` y despliegue HTTP; la versión Safetensors está pensada para carga en PyTorch. Los lanzadores `run.sh` y HTTP de esa revisión esperan un único fichero de modelo, por lo que **no son válidos para estos pesos divididos**; debe usarse el CLI `sensenova-decision-infer` con las dos rutas.
- **Dependencias del ejemplo de vídeo**: requiere `ffmpeg` y `ffprobe`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Salida | Licencia |
|---|---|---|---|---|---|
| SenseNova-Decision-4B (Q8_0, este repo) | 4,2 B | 256K | Texto, imagen, vídeo | JSON con decisiones tipadas | Apache-2.0 |
| SenseNova-Decision-4B (Safetensors / GGUF original) | 4,2 B | 256K | Texto, imagen, vídeo | Igual, en formato no cuantizado o GGUF completo | Apache-2.0 |
| SenseNova-Decision-4B-GGUF-Q4 | 4,2 B | 256K | Texto, imagen, vídeo | Igual, cuantizado a Q4 | Apache-2.0 |

No se dispone en la información proporcionada de modelos comparables de otros desarrolladores con el mismo enfoque de decisión tipada y grounding conjunto; por ello la comparativa se limita a las variantes del propio proyecto. Para alternativas externas, este apartado queda como **no disponible**.

## Limitaciones y advertencias

- El modelo **no genera texto libre**: cualquier caso de uso que requiera respuestas discursivas debe combinarse con otro modelo.
- Idiomas soportados únicamente chino e inglés; el comportamiento en castellano u otras lenguas no está documentado ni validado.
- La validación publicada se limita a 16 ejemplos; no hay benchmarks ni métricas de calibración de las probabilidades, lo que obliga a validar umbrales en el dominio propio antes de llevarlo a producción.
- Cuantización Q8_0: aunque el autor mantiene las cabezas de decisión en precisión original, no se publica la degradación frente a la versión Safetensors.
- Los lanzadores `run.sh` y HTTP de la revisión indicada esperan un único fichero; usar los pesos divididos con ellos provoca fallo. Hay que emplear el CLI `sensenova-decision-infer` con las dos rutas.
- El proyector F16 (0,672 GB) se descarga aparte y es obligatorio incluso para ejemplos de solo texto, según el propio CLI.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en la misma medida que a un generador, pero la fiabilidad de las probabilidades de verdad (`noul`) y de las cajas delimitadoras depende del dominio y debe calibrarse.
- Soporte de un único vídeo por petición y límites de tamaño de entrada no documentados.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con las obligaciones estándar (incluir aviso de licencia y cambios). No se han indicado restricciones adicionales.

## Enlaces

- Repositorio Hugging Face (esta variante Q8): https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Fichero de pesos: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/resolve/main/SenseNova-Decision-4B-Q8_0.gguf
- Proyector de visión F16: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/resolve/main/mmproj-SenseNova-Decision-4B-F16.gguf
- Variante Q4: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- GGUF original: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- Modelo base en Safetensors: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Guía de compilación: https://github.com/OpenSenseNova/SenseNova-Decision/blob/6320962c3725325120cf174a84d2b77f2eb7ddbe/docs/en/build.md
- Model card en chino: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/blob/main/README_CN.md
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/blob/main/LICENSE
- Organización en Hugging Face: https://huggingface.co/sensenova
- Plataforma SenseNova: https://www.sensenova.ai/
- Plataforma SenseNova (zh): https://www.sensenova.cn/
- SenseNova-U1 (familia multimodal): https://github.com/OpenSenseNova/SenseNova-U1
- SenseNova-Realita: https://www.sensenova.cn/realita
