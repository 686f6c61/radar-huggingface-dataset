# syp115/EgoConseq-Bench-SFT

## Resumen

EgoConseq-Bench-SFT es un adaptador LoRA publicado por el usuario syp115 sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, orientado a tareas de IA encarnada (embodied AI), navegación y razonamiento conversacional con entrada de imagen y texto. El modelo se distribuye en formato safetensors bajo la librería transformers, con pipeline image-text-to-text y compatibilidad declarada con endpoints.

El repositorio ocupa 9,0 GB y está sujeto a acceso restringido (gated), por lo que su descarga exige aceptar las condiciones en Hugging Face. La licencia declarada es research-only, lo que limita su uso a fines de investigación y excluye aplicaciones comerciales sin autorización expresa. El modelo se creó y actualizó el 15 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia radica en que aplica ajuste fino supervisado (SFT) mediante LoRA sobre un modelo vision-language compacto de 4B parámetros, una combinación que permite experimentar con agentes encarnados y navegación multimodal en hardware de consumo, siempre que se respete la restricción de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3-VL-4B-Instruct (transformer vision-language) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Research-only (etiqueta "other" en Hugging Face) |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 9,0 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de la familia Qwen3-VL con capacidad de procesar imagen y texto y generar texto. Al tratarse de un adaptador, la arquitectura subyacente corresponde al transformer multimodal del modelo base; el adaptador añade matrices de bajo rango en capas seleccionadas para especializar el comportamiento en tareas de embodied AI, navegación y diálogo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del adaptador. El nombre del repositorio sugiere una relación con un benchmark denominado EgoConseq-Bench, pero no se proporcionan detalles del conjunto de datos ni de la metodología de evaluación. Tampoco se especifica la configuración del LoRA (rango, alpha, capas objetivo) ni la precisión de entrenamiento.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) heredada del modelo base Qwen3-VL-4B-Instruct.
- Razonamiento multimodal orientado a tareas de IA encarnada y navegación, según la especialización declarada en las etiquetas del repositorio.
- Diálogo conversacional multi-turno (etiqueta "conversational").
- Comprensión de escenas visuales y egocéntricas, coherente con el enfoque "Ego" del nombre del modelo.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Investigación en navegación encarnada: el adaptador puede emplearse para evaluar políticas de navegación basadas en observaciones visuales egocéntricas, aprovechando la especialización SFT sobre un modelo vision-language de 4B parámetros que cabe en GPUs de consumo.
- Experimentación académica con benchmarks de consecuencias egocéntricas: dado el nombre EgoConseq-Bench, el modelo es adecuado para reproducir o ampliar experimentos sobre razonamiento de consecuencias en entornos egocéntricos, siempre en el marco de uso research-only.
- Prototipado de asistentes visuales conversacionales: el pipeline image-text-to-text permite construir diálogos multi-turno donde el usuario aporta imágenes y el modelo responde con texto, útil para validar ideas antes de pasar a modelos mayores.
- Evaluación de técnicas LoRA en modelos multimodales: el repositorio sirve como caso de estudio de ajuste fino eficiente sobre Qwen3-VL-4B-Instruct, comparando el adaptador con el modelo base en tareas de navegación.
- Docencia y formación: al ser un adaptador pequeño sobre un modelo de 4B, puede desplegarse en laboratorios con GPUs modestas para enseñar conceptos de SFT, LoRA y evaluación multimodal.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta endpoints_compatible facilita su exposición como servicio para pruebas internas de investigación, sin uso comercial.
- Análisis de trayectorias y decisiones en entornos simulados: el modelo puede generar descripciones o justificaciones de acciones a partir de capturas egocéntricas, apoyando el análisis cualitativo de políticas de navegación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen3-VL-4B-Instruct (4B parámetros), por lo que cabe orientativamente en GPUs de 16-24 GB en precisión bf16/fp16, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar compatibilidad con RTX 4090, A100 y H100, pero no se confirma en la ficha del repositorio.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo base (4B), pero no verificada.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 9,0 GB, lo que incluye los pesos del adaptador y posiblemente artefactos asociados; el desglose no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoConseq-Bench-SFT | No disponible (adaptador LoRA sobre base de 4B) | No disponible | No disponible | Research-only | Gated en Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4B (según nombre del modelo) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Público en Hugging Face |
| Otros adaptadores LoRA de embodied AI | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está restringido; cualquier despliegue en producción requiere autorización expresa del autor.
- Acceso gated: la descarga exige aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad.
- Sin datos de benchmarks: no hay evidencia publicada del rendimiento del adaptador frente al modelo base ni frente a alternativas.
- Idiomas no declarados: se desconoce el soporte multilingüe real del adaptador.
- Contexto no especificado: no se conoce la longitud máxima de contexto efectiva tras el ajuste LoRA.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no se han documentado mitigaciones específicas.
- Sesgos conocidos: no disponible.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Al ser un adaptador, su comportamiento depende críticamente de la versión exacta del modelo base Qwen/Qwen3-VL-4B-Instruct utilizada en la carga.
- Sin información sobre la configuración del LoRA (rango, capas objetivo), lo que dificulta reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/syp115/EgoConseq-Bench-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
