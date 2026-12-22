# pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16 es una conversión a formato MLX en precisión BF16 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un fine-tune del modelo base Meta Muse-Glimmer-1.5-30B en el que se modificaron 104 tensores del modelo de lenguaje para reducir los rechazos. Esta conversión, publicada por el usuario pastashrimps, mantiene los 29.776.626.688 parámetros en BF16 sin cuantización, incluyendo el codificador visual y las capas de proyección de imagen, y está orientada a ejecución en Apple Silicon mediante el runtime oMLX.

El modelo es multimodal de tipo image-text-to-text, con soporte declarado de tool calling y una ventana de contexto configurada de 1.048.576 tokens. Su relevancia radica en que permite ejecutar localmente en Mac un modelo de 30B con visión y contexto muy largo sin pérdida de precisión respecto al checkpoint fuente, además de ofrecer un mecanismo de recuperación byte a byte de los pesos originales mediante archivos de verificación incluidos en el repositorio.

La ficha se basa únicamente en la información disponible en la model card y los metadatos del Hub; no se han publicado resultados de benchmarks ni mediciones de rendimiento más allá de comprobaciones funcionales breves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text con codificador visual y capas de proyección de imagen; arquitectura interna del LM no detallada) |
| Parametros totales | 29.776.626.688 (29,78B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens configurados (ventana completa no probada) |
| Tipos de cuantizacion | BF16 sin cuantización (1.436 tensores BF16); no se ofrecen variantes cuantizadas en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional, uso previsto para adultos) |
| Formato de pesos | Safetensors en formato MLX (shards MLX; 59,6 GB de repo, 55,46 GiB de pesos) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo de lenguaje (tipo de transformer, número de capas, dimensiones, mecanismo de atención). Lo que sí se indica es que se trata de un modelo multimodal image-text-to-text que integra un modelo de lenguaje, un codificador visual y capas de proyección de imagen, todos ellos mantenidos en BF16 en esta conversión.

El modelo base fue publicado por Meta como Muse-Glimmer-1.5-30B. Sobre ese checkpoint, OpenUncensored realizó un fine-tune en el que modificó 104 tensores del modelo de lenguaje para reducir los rechazos (refusals). Esta conversión a MLX no añade entrenamiento ni cuantización: solo cambia nombres de tensores, metadatos de Safetensors y el índice de pesos, conservando forma, dtype y bytes exactos de cada tensor. El tokenizer, la plantilla de chat, el procesador y los ajustes de generación son los del checkpoint fuente. La conversión incluye un archivo `verification/conversion.json` con los digests de origen y un archivo `verification/original-headers.zip` de 25 KB que permite reconstruir los 12 archivos de pesos originales y verificar sus SHA-256.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes fijas (image-text-to-text), incluyendo múltiples imágenes en un mismo mensaje y capacidad de distinguir el orden de las imágenes.
- Tool calling / function calling: la model card reporta una prueba en la que el modelo solicita la función esperada con el argumento correcto.
- Streaming de respuestas, verificado con una respuesta simulada de herramienta.
- Contexto largo configurado de 1.048.576 tokens (aunque solo se han probado prompts cortos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no se menciona en la información disponible.
- Entrada de vídeo: los ajustes de vídeo del modelo fuente se conservan, pero oMLX 0.8.7 no habilita la entrada nativa de vídeo para Muse.

## Casos de uso

- Asistente local en Mac con visión: el modelo puede clasificar y describir imágenes (la model card reporta aciertos clasificando una flor y un edificio en fotos separadas) y responder preguntas sobre el orden de varias imágenes en un mismo mensaje, lo que lo hace adecuado para flujos de revisión de documentos escaneados o capturas en escritorio.
- Automatización de agentes con tool calling: al solicitar funciones con argumentos estructurados y manejar respuestas de herramientas en streaming, puede integrarse en agentes locales que consulten APIs o ejecuten acciones controladas, siempre con revisión humana previa a la ejecución.
- Procesamiento de documentos largos: la ventana configurada de 1.048.576 tokens permite, en principio, analizar contratos, informes o bases de código extensas en una sola pasada, aunque el rendimiento en contexto completo no está medido y la memoria unificada del Mac será el factor limitante.
- Análisis de imágenes en flujos de investigación: para tareas de etiquetado, descripción o comparación de imágenes en local sin enviar datos a servicios externos, aprovechando que el codificador visual se mantiene en BF16 sin pérdida de precisión.
- Prototipado de aplicaciones multimodales en Apple Silicon: sirve como referencia de comportamiento del checkpoint OpenUncensored para desarrolladores que quieran validar prompts, plantillas de chat y tool calling antes de desplegar en otros runtimes.
- Evaluación de modelos sin censura en entornos controlados: al reducir los rechazos respecto al base, es útil para estudiar el comportamiento del modelo en dominios sensibles bajo supervisión, teniendo en cuenta que puede producir contenido inseguro o inexacto.
- Verificación y auditoría de pesos: el repositorio permite reconstruir byte a byte los 12 archivos de pesos originales, lo que facilita auditorías de procedencia en entornos de investigación que requieran trazabilidad del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones funcionales breves en oMLX 0.8.7: respuesta de texto correcta (`42`), clasificación de una flor y un edificio en fotos separadas, identificación de la segunda foto como la de la flor, solicitud de la función esperada con `Paris` como ciudad y respuesta correcta a una respuesta simulada de herramienta. El propio autor indica que no ha medido paridad de respuestas, throughput ni rendimiento en contexto completo.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 55,46 GiB en BF16 (1.436 tensores); la descarga completa es de 59,58 GB (55,49 GiB) incluyendo tokenizer y archivos de recuperación. Hay que dejar memoria adicional para macOS, el motor de inferencia, el procesamiento de imágenes y la caché de atención.
- GPU recomendadas: hardware Apple Silicon; el runtime probado es oMLX 0.8.7. No se indican modelos concretos de chip (M1/M2/M3/M4) ni cantidades de memoria validadas.
- Cabe en GPU de consumo: no aplica a GPU NVIDIA/AMD; para Apple Silicon se requiere un equipo con memoria unificada suficiente para alojar más de 55 GiB de pesos, lo que en la práctica excluye configuraciones de 64 GB o menos si se necesita contexto amplio y margen para el sistema.
- Opciones de despliegue: MLX mediante oMLX 0.8.7 (runtime probado); no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles; el autor indica que no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16 (este) | 29,78B | 1.048.576 configurados | MLX Safetensors BF16 | Apache 2.0 + Usage Policy | Conversión sin cuantización para Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,78B (mismo checkpoint) | No disponible en la informacion | Safetensors (formato fuente) | Apache 2.0 | Checkpoint fuente con 104 tensores modificados |
| Meta Muse-Glimmer-1.5-30B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo base sin las modificaciones de OpenUncensored |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La reducción de rechazos puede aumentar la probabilidad de salidas inseguras o inexactas; se recomienda revisar las acciones generadas antes de ejecutarlas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; el propio autor señala que distintos motores de inferencia pueden producir respuestas diferentes.
- La ventana de 1.048.576 tokens está configurada pero no probada; solo se han verificado prompts cortos.
- El redimensionado de imágenes, el tratamiento de transparencia y la aritmética de atención pueden variar entre runtimes.
- La entrada de vídeo no está habilitada en oMLX 0.8.7 pese a conservarse los ajustes de vídeo del modelo fuente.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 acompañada de la Muse Glimmer Usage Policy, que especifica que el modelo está destinado a adultos; conviene revisar ambas antes de uso comercial o público.
- La memoria unificada necesaria (más de 55 GiB solo en pesos) limita su despliegue a equipos Apple Silicon de gama alta.
- No se han medido throughput, latencia ni paridad de respuestas frente al checkpoint fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Revisión concreta del checkpoint fuente: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/c3dfca9ffb812d77a89ea5976565de8da79242dc
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Registro de conversión: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/verification/conversion.json
- Instrucciones de verificación y restauración: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/verification/README.md
- Licencia: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/LICENSE
- Política de uso: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/USAGE_POLICY.md
