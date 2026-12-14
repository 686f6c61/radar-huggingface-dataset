# yancl/VISA-7B

## Resumen

VISA-7B es un modelo multimodal de segmentación de objetos en vídeo guiada por lenguaje (referring video object segmentation, ReVOS), desarrollado por Cilin Yan y colaboradores en el marco del paper "VISA: Reasoning Video Object Segmentation via Large Language Model", presentado en ECCV 2024. A diferencia de los enfoques clásicos de segmentación guiada por texto, VISA incorpora razonamiento lingüístico explícito para resolver expresiones complejas que requieren inferencia semántica, temporal o de sentido común sobre el contenido del vídeo.

El modelo combina un backbone de lenguaje de gran escala (7B parámetros) con un módulo de segmentación de vídeo, de modo que el LLM interpreta la instrucción del usuario, razona sobre la escena y genera las representaciones necesarias para producir máscaras de objeto a lo largo del tiempo. Está entrenado sobre el dataset ReVOS, publicado por los mismos autores para la tarea de reasoning video object segmentation.

La relevancia del modelo radica en su enfoque de "razonamiento antes de segmentar": permite resolver consultas que no se pueden abordar con similitud texto-imagen directa, como referencias a eventos, intenciones o relaciones entre objetos. Los pesos publicados corresponden a la versión `VISA-7B-240804`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: LLM de 7B parámetros combinado con módulo de segmentación de vídeo (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 7B (según nomenclatura del modelo) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos preentrenados `VISA-7B-240804` descargables vía `huggingface-cli`/`snapshot_download`) |

## Arquitectura y entrenamiento

La información disponible indica que VISA es un modelo multimodal que emplea un LLM como núcleo de razonamiento para la tarea de segmentación de objetos en vídeo guiada por lenguaje, con un módulo de segmentación que traduce la comprensión lingüística en máscaras espacio-temporales. El paper asociado (arXiv:2407.11325) describe el enfoque "Reasoning Video Object Segmentation", pero los detalles concretos de la arquitectura interna (tipo de vision encoder, mecanismo de fusión, diseño del decodificador de máscaras) no se especifican en la información proporcionada.

El entrenamiento se realizó sobre el dataset ReVos (`yancl/revos_eccv_dataset`), publicado por los autores para esta tarea. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propio paradigma de razonamiento para segmentación.

## Capacidades

- Segmentación de objetos en vídeo guiada por lenguaje natural (referring video object segmentation).
- Razonamiento video object segmentation: resolución de expresiones que requieren inferencia semántica, temporal o de sentido común.
- Procesamiento multimodal de vídeo y texto.
- Generación de máscaras de objeto a lo largo de secuencias de vídeo (según la tarea definida en el paper).
- Capacidades de razonamiento lingüístico heredadas del LLM base de 7B parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Edición y postproducción de vídeo: el modelo puede aislar objetos referenciados por descripciones complejas ("la persona que recoge el paraguas antes de salir") para tareas de rotoscopia o composición, gracias a su capacidad de razonamiento sobre eventos temporales.
- Anotación automática de datasets de vídeo: generación de máscaras de segmentación para acelerar el etiquetado en pipelines de visión por computador, usando el dataset ReVos como referencia de formato.
- Vigilancia y análisis de escenas: seguimiento de entidades descritas por atributos o acciones ("el vehículo que se detiene junto al semáforo") en secuencias de cámara.
- Robótica y percepción asistida: segmentación de objetos referenciados por instrucciones en lenguaje natural para tareas de manipulación o navegación.
- Análisis deportivo: aislamiento de jugadores o elementos del juego descritos por contexto ("el jugador que marca el gol") en retransmisiones.
- Investigación en multimodalidad: banco de pruebas para estudiar la integración de razonamiento lingüístico con segmentación espacio-temporal, comparando con enfoques clásicos de ReVOS.
- Accesibilidad y descripción de vídeo: localización de objetos mencionados en descripciones generadas para personas con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 7B parámetros en precisión de 16 bits requiere del orden de 14 GB solo para los pesos, más el coste del módulo de segmentación de vídeo y del procesamiento de frames.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar viabilidad en GPUs de 24 GB o superiores (RTX 4090, A100, H100), pero no se confirma en la documentación.
- ¿Cabe en consumer GPU?: no confirmado; probablemente en GPUs de gama alta con 24 GB o más, sujeto a verificación.
- Opciones de despliegue: no disponible en la información proporcionada; el repositorio de código (github.com/cilinyan/VISA) es la referencia para el pipeline de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISA-7B | 7B | no disponible | Reasoning video object segmentation | no disponible | Pesos en Hugging Face |
| Alternativas de ReVOS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas de la misma categoría (parámetros, contexto, rendimiento y licencia de modelos comparables).

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; es imprescindible verificarla en el repositorio antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto.
- No se publican resultados de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no está cuantificado.
- Al ser un modelo de investigación (ECCV 2024), su robustez en producción no está validada y puede requerir ajustes específicos del dominio.
- Riesgo de alucinación en el razonamiento lingüístico previo a la segmentación, que podría traducirse en máscaras incorrectas en escenas ambiguas.
- Limitaciones de contexto temporal y de resolución de vídeo no documentadas en la información disponible.
- El pipeline de Hugging Face no está definido, lo que complica la integración directa con herramientas estándar (`transformers`); se recomienda usar el código oficial del repositorio.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/yancl/VISA-7B
- Paper (arXiv): https://huggingface.co/papers/2407.11325 — https://arxiv.org/abs/2407.11325
- Código: https://github.com/cilinyan/VISA
- Dataset: https://huggingface.co/datasets/yancl/revos_eccv_dataset
