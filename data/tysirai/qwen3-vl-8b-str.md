# tysirai/Qwen3-VL-8B-STR

## Resumen
Qwen3-VL-8B-STR es un modelo de visión-lenguaje (VLM) especializado en reconocimiento de texto en escena (Scene Text Recognition, STR), publicado en Hugging Face por el usuario tysirai. Parte de la familia Qwen3-VL de 8.000 millones de parámetros y se presenta como un modelo de tipo "hosted" orientado a la tarea image-to-text, es decir, leer texto presente en imágenes reales.

Su relevancia radica en que el reconocimiento de texto en escena es una tarea crítica para digitalización de documentos, lectura de matrículas, cartelería y accesibilidad, y este modelo reporta métricas de precisión por palabra y por distancia de edición normalizada (1 - NED) sobre un conjunto amplio de benchmarks estándar del área (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y varios subconjuntos de Union14M-L).

La model card no detalla arquitectura interna, datos de entrenamiento ni longitud de contexto, por lo que esos extremos se marcan como no disponibles. El tamaño del repositorio figura como 0,0 GB, lo que sugiere que los pesos podrían no estar alojados directamente en el repositorio o gestionarse mediante el runtime `tysirai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen3-VL; arquitectura interna no detallada en la model card) |
| Parametros totales | 8B (según el nombre del modelo; no se desglosa en la ficha) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código, pesos y datos de entrenamiento declarados como Apache-2.0, aunque los datos figuran como "undisclosed") |
| Formato de pesos | safetensors (según los tags del repositorio) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo pertenece a la familia Qwen3-VL y que se ha especializado para la tarea de reconocimiento de texto en escena (`str/recognition`), dentro del pipeline `image-to-text`. La model card declara la versión `v2`, el tipo `hosted` y la librería `tysirai`, pero no detalla la arquitectura interna (si es un transformer con encoder visual, un modelo híbrido o un VLM estándar), ni el número de tokens de entrenamiento, ni la composición del dataset.

Tampoco se documenta si hubo ajuste fino con RLHF, DPO u otras técnicas de preferencia, ni innovaciones específicas como decodificación especulativa o atención lineal. La card menciona un paper asociado (arXiv:2511.21631) en los tags, pero no se ha incluido su contenido en la información proporcionada, por lo que no se puede confirmar detalles técnicos adicionales.

## Capacidades
- Reconocimiento de texto en escena (STR) en imágenes naturales: lectura de palabras y frases en fotografías, carteles, documentos y escenas reales.
- Pipeline de image-to-text: genera transcripciones textuales a partir de imágenes.
- Evaluación sobre benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y subconjuntos de Union14M-L).
- Capacidad de manejar texto en condiciones variadas: orientaciones múltiples, texto artístico y texto curvo (según los subconjuntos de Union14M-L reportados).
- Integración con el ecosistema `tysirai` (librería y runtime propietario del autor) y, por procedencia Qwen3-VL, potencialmente con el resto de capacidades del modelo base, aunque estas no se detallan en la ficha.
- No se reportan capacidades multilingües, tool calling, agentes ni modos de razonamiento explícitos en la información disponible.

## Casos de uso
- Digitalización de documentos y recibos: el modelo puede transcribir texto en imágenes de documentos, facturas o tickets, aprovechando sus métricas de precisión por palabra en benchmarks como IIIT5K y SVT.
- Lectura de cartelería y señalización: aplicación en entornos urbanos o industriales para extraer nombres de calles, marcas o avisos a partir de fotografías, usando su robustez en texto multi-orientado (benchmark multi-oriented de Union14M-L con 84,44 % de precisión por palabra).
- Reconocimiento de matrículas y etiquetas: lectura de texto en imágenes de vehículos o productos en cadenas de logística, con la cautela de que el rendimiento en SVHN es bajo (34,75 %) y podría requerir ajuste específico.
- Accesibilidad: transcripción de texto presente en imágenes para usuarios con discapacidad visual, integrando el modelo en aplicaciones móviles o asistentes de lectura.
- Análisis de imágenes de redes sociales y prensa: extracción de texto sobreimpreso en memes, capturas y fotografías, usando la capacidad de manejar texto artístico (78,33 % en el subconjunto artistic de Union14M-L).
- Automatización de procesos de archivo: clasificación y extracción de texto de escaneos y fotografías de archivo histórico, con la ventaja de su licencia Apache-2.0 para uso comercial.
- Investigación en STR: uso como baseline o componente de comparación en estudios sobre reconocimiento de texto en escena, dado que publica resultados en un leaderboard propio (`TysirAI str board 2026.6`).

## Benchmarks y rendimiento
Los resultados siguientes son los declarados por el autor en la model card (no verificados de forma independiente). Las métricas son precisión por palabra (word accuracy) y 1 - NED (distancia de edición normalizada).

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 94,27 | 96,37 |
| SVT | test | 94,13 | 97,40 |
| IC03 | test | 92,16 | 93,48 |
| IC13 | test | 90,78 | 93,60 |
| IC15 | test | 83,58 | 92,63 |
| SVTP | test | 90,23 | 95,09 |
| CUTE80 | test | 92,01 | 93,70 |
| SVHN | test | 34,75 | 36,91 |
| COCO-Text-V2 | valid | 66,20 | 78,68 |
| TextZoom | test | 86,02 | 89,91 |
| Union14M-L (curve) | benchmark_curve | 89,49 | 97,02 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 84,44 | 93,35 |
| Union14M-L (artistic) | benchmark_artistic | 78,33 | 92,70 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha; los datos anteriores son únicamente los declarados por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 8B en precisión BF16, se requerirían aproximadamente 16-20 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por el tamaño de 8B, cabría esperar compatibilidad con GPU de gama alta consumer (RTX 4090, 24 GB) en cuantizaciones de 8 bits o inferiores, pero no hay confirmación en la ficha.
- Cabe en GPU consumer: no confirmado. El repositorio figura con 0,0 GB, por lo que no se puede verificar el formato y tamaño real de los pesos.
- Opciones de despliegue: el modelo se declara como `hosted` con librería `tysirai`, lo que sugiere un runtime propio del autor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, la familia Qwen3-VL incluye variantes de 8B que podrían servir de base, pero no se han incluido sus métricas en esta ficha. Se indica "no disponible" para la comparativa formal.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en la model card).
- Rendimiento bajo en SVHN (34,75 % de word accuracy y 36,91 % de 1 - NED), lo que sugiere dificultades con dígitos en escenas naturales; no es adecuado para tareas de lectura de números sin ajuste previo.
- Rendimiento moderado en COCO-Text-V2 (66,20 %) y en texto artístico (78,33 %), lo que indica limitaciones en escenas complejas y tipografías decorativas.
- Datos de entrenamiento no divulgados ("undisclosed"), lo que impide evaluar sesgos, cobertura lingüística y riesgos de contaminación de benchmarks.
- Idiomas soportados no disponibles; se desconoce si el modelo maneja texto no latino.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como "hosted" con librería propietaria `tysirai`, por lo que la disponibilidad real de los pesos y las condiciones de uso del runtime deben verificarse antes de producción.
- El tamaño del repositorio es 0,0 GB, lo que puede indicar que los pesos no están incluidos en el repositorio y dependen de un servicio externo.
- No se documentan mecanismos de mitigación de alucinaciones ni de robustez frente a imágenes adversarias.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-STR
- Paper asociado (tag arXiv): https://arxiv.org/abs/2511.21631
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluación referenciados: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR, tysirai/Union14M-L-STR (todos bajo https://huggingface.co/datasets/tysirai/)
