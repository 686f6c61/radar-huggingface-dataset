# richardyoung/Qwen3.5-4B-ARA-heretic

## Resumen

Qwen3.5-4B-ARA-heretic es una variante "abliterated" (también etiquetada como heretic, uncensored o decensored) del modelo Qwen/Qwen3.5-4B, publicada por el usuario richardyoung en Hugging Face. Se trata de un fine-tune que elimina o atenúa los mecanismos de rechazo y alineación de seguridad del modelo base mediante técnicas de abliteration, un procedimiento que identifica y suprime direcciones de activación asociadas a comportamientos de negativa. El resultado es un modelo multimodal de tipo image-text-to-text con aproximadamente 4.539 millones de parámetros, orientado a generación de texto y conversación sin las restricciones típicas del modelo original.

La relevancia de esta ficha radica en dos factores. Por un lado, se apoya en la familia Qwen3.5, una arquitectura reciente de Alibaba con capacidades multimodales y conversacionales. Por otro, el proceso de abliteration introduce riesgos específicos de seguridad y calidad que conviene documentar con rigor antes de considerar su uso en producción. El repositorio está restringido (gated), requiere aceptar condiciones en Hugging Face y su licencia declarada es Apache 2.0, aunque el modelo base puede tener condiciones adicionales.

El modelo está pensado para investigadores que estudian el comportamiento de modelos sin alineación, para experimentos de red-teaming y para escenarios donde se necesita un modelo conversacional multimodal sin filtros de rechazo. No obstante, la información pública disponible es escasa: no hay model card detallada, no se especifican idiomas ni datos de entrenamiento, y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar al derivar de Qwen3.5-4B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (declarada); acceso gated con condiciones en Hugging Face |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,1 GB |
| Fecha de creacion | 2026-11-05 |
| Ultima actualizacion | 2026-11-25 |
| Descargas | 86 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 de Alibaba, con capacidad de procesar entradas de imagen y texto y generar texto. El repositorio declara el tag `qwen3_5` y el pipeline `image-text-to-text`, lo que confirma que hereda el codificador visual y el mecanismo de proyección multimodal del modelo base. Los detalles concretos de la arquitectura (número de capas, dimensión oculta, número de cabezas de atención, tipo de atención) no se especifican en la información disponible.

El entrenamiento específico de esta variante consiste en un proceso de abliteration sobre el modelo base, tal como indican los tags `heretic`, `uncensored`, `decensored` y `abliterated`. La abliteration es una técnica de edición de pesos que localiza la dirección de activación responsable de las respuestas de rechazo y la proyecta fuera de los pesos, reduciendo la probabilidad de negativas sin reentrenar desde cero. El tag `reproducible` sugiere que el autor documenta o automatiza el procedimiento. No se dispone de información sobre el número de tokens utilizados, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá de la edición de pesos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entradas multimodales image-text-to-text: el modelo acepta imágenes junto con texto y genera respuestas textuales.
- Comportamiento sin filtros de rechazo: la abliteration reduce las negativas ante peticiones que el modelo base rechazaría.
- Razonamiento y generación de código: capacidades presumibles por herencia del modelo base, aunque no verificadas en esta variante.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base Qwen3.5 suele ser multilingüe, pero esta variante no lo declara.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la distribución de respuestas y a la tasa de rechazos, comparándolo con el modelo base en experimentos controlados.
- Red-teaming y evaluación de robustez: útil para generar ataques y respuestas adversarias que pongan a prueba clasificadores de seguridad y filtros de contenido en pipelines propios.
- Experimentos académicos de edición de pesos: sirve como caso de estudio reproducible (tag `reproducible`) para validar metodologías de abliteration sobre arquitecturas multimodales recientes.
- Generación de contenido creativo sin restricciones: para proyectos donde se necesita explorar narrativa o diálogo sin las negativas del modelo alineado, asumiendo revisión humana posterior.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede describir o interpretar imágenes en flujos de anotación o prototipado, siempre con supervisión.
- Pruebas de comparación de calidad: evaluar la degradación o preservación de capacidades (razonamiento, código, multimodalidad) respecto al Qwen3.5-4B original en tareas estandarizadas.
- Prototipado de asistentes conversacionales internos: en entornos controlados donde el filtrado se gestiona en capas externas (guardrails propios) y no se depende de la alineación del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 5-6 GB de pesos; cuantización a 4 bits: alrededor de 3 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de producción o contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización 4/8 bits, siempre que la longitud de contexto sea moderada.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp/Ollama si se generan GGUF (no publicados en el repo); endpoints compatibles según el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-ARA-heretic | ~4,54 B | no disponible | Si (image-text-to-text) | Apache 2.0 (declarada) | Gated | Variante abliterated, sin benchmarks publicados |
| Qwen/Qwen3.5-4B | ~4,54 B | no disponible | Si | Apache 2.0 (segun modelo base) | Abierto | Modelo base alineado, con filtros de rechazo |
| Otras variantes abliterated de la familia Qwen | variable | no disponible | variable | variable | variable | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar la degradación de capacidades tras la abliteration; el rendimiento en razonamiento, código o multimodalidad es incierto.
- Riesgo elevado de contenido dañino: al eliminar los mecanismos de rechazo, el modelo puede generar contenido violento, ilegal, sesgado o sexualmente explícito; no es apto para aplicaciones de cara al público sin guardrails externos.
- Sesgos del modelo base: hereda los sesgos de Qwen3.5-4B, y la abliteration puede amplificar respuestas estereotipadas al eliminar las negativas.
- Alucinación: sin datos de evaluación, se desconoce si la edición de pesos incrementa la tasa de alucinaciones; se recomienda validación humana en cualquier uso factual.
- Idiomas no declarados: no se especifican los idiomas soportados; el comportamiento multilingüe no está garantizado.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de despliegues con documentos largos.
- Licencia y acceso: aunque se declara Apache 2.0, el repositorio es gated y el modelo base puede imponer condiciones adicionales; conviene revisar los términos del modelo base antes de uso comercial.
- Reproducibilidad limitada: el tag `reproducible` sugiere metodología documentada, pero no se aporta la model card detallada ni los scripts en la información disponible.
- Escasa adopción: 86 descargas y 0 likes indican poca validación comunitaria; no hay evidencia de terceros sobre su comportamiento.
- Uso responsable: adecuado solo para investigación, red-teaming y entornos controlados con supervisión humana y filtros propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-ARA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia arXiv citada en los tags: arxiv:2611.17846 (paper asociado a la metodología, según los tags del repositorio)
