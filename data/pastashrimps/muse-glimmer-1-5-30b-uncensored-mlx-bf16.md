# pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16 es una conversión a formato MLX en precisión BF16 del checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un fine-tune sin censura del modelo base Muse-Glimmer-1.5-30B de Meta. El modelo combina un modelo de lenguaje de 29.776 millones de parámetros con un codificador de visión y capas de proyección de imagen, lo que permite entrada multimodal de texto e imágenes (incluyendo varias imágenes en un mismo mensaje) con salida de texto.

La conversión la publica el usuario pastashrimps y está orientada específicamente a Apple Silicon mediante la librería MLX y el runtime oMLX. Mantiene todos los pesos en BF16 sin cuantización, conserva la precisión original del modelo de lenguaje, del codificador visual y de las capas de proyección, e incorpora ya las modificaciones de OpenUncensored (104 tensores del modelo de lenguaje alterados para reducir rechazos), por lo que no requiere adaptadores ni descargas adicionales de visión.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B parámetros en memoria unificada de Mac con contexto configurado de hasta 1.048.576 tokens, algo poco habitual en este rango de tamaño, y en que la conversión es verificable byte a byte frente al checkpoint fuente. No obstante, la model card indica explícitamente que no se han ejecutado benchmarks ni pruebas de la ventana de contexto completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de visión + capas de proyección de imagen); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (29,78 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens configurados (no se ha probado la ventana completa) |
| Tipos de cuantizacion | BF16 sin cuantización (1.436 tensores BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | MLX safetensors (shards), BF16 |

## Arquitectura y entrenamiento

El checkpoint es una conversión de formato, no un entrenamiento nuevo. El modelo base Muse-Glimmer-1.5-30B fue publicado por Meta y posteriormente modificado por OpenUncensored, que según la model card alteró 104 tensores del modelo de lenguaje para reducir la tasa de rechazos. La conversión a MLX realizada por pastashrimps no añade entrenamiento ni cuantización: solo cambia nombres de tensores, metadatos de Safetensors y el índice de pesos, manteniendo forma, dtype y bytes exactos de cada tensor. El tokenizador, la plantilla de chat, el procesador y los ajustes de generación son los del checkpoint fuente.

La arquitectura es multimodal: un modelo de lenguaje de 29,78 B parámetros acoplado a un codificador de visión y capas de proyección de imagen, todos en BF16. El pipeline declarado es image-text-to-text, con soporte de texto e imágenes fijas, incluidas múltiples imágenes en un mismo mensaje. La model card menciona que se conservan los ajustes de vídeo del modelo fuente, pero que oMLX 0.8.7 no habilita entrada de vídeo nativa para Muse. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes fijas (image-text-to-text), incluyendo varias imágenes en un mismo mensaje y razonamiento sobre el orden de las mismas.
- Tool calling / function calling: la model card reporta una prueba en la que el modelo solicitó la función esperada con el argumento correcto.
- Streaming con respuestas de herramienta simuladas.
- Contexto configurado de 1.048.576 tokens, aunque solo se han probado prompts cortos.
- Modelo "uncensored": según la model card, puede responder a peticiones que el modelo base rechazaría.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local en Apple Silicon: el modelo acepta texto e imágenes en el mismo mensaje, por lo que puede responder preguntas sobre capturas, documentos escaneados o fotografías sin enviar datos a la nube, aprovechando la memoria unificada del Mac.
- Análisis de documentación técnica con imágenes: al soportar múltiples imágenes por mensaje, permite comparar diagramas, esquemas o capturas de error dentro de una misma conversación y extraer conclusiones conjuntas.
- Automatización con tool calling: la capacidad verificada de solicitar funciones con argumentos correctos permite integrarlo en flujos donde el modelo decide qué herramienta invocar (por ejemplo, consultas a APIs internas o búsquedas estructuradas).
- Procesamiento de conversaciones largas: con 1.048.576 tokens configurados, es adecuado para resumir o consultar hilos extensos, aunque la model card advierte de que la ventana completa no se ha probado y conviene empezar con contextos cortos e ir aumentando según la memoria disponible.
- Prototipado de agentes multi-paso: la combinación de tool calling, streaming y contexto amplio permite construir bucles de razonamiento con herramientas en entornos de desarrollo sobre macOS.
- Investigación sobre modelos sin censura: al estar basado en un fine-tune que modifica 104 tensores para reducir rechazos, sirve para estudiar el efecto de esas ediciones en el comportamiento del modelo, siempre dentro de la Usage Policy que restringe el uso a adultos.
- Evaluación de conversiones MLX: la conversión es verificable byte a byte mediante el archivo de cabeceras originales, lo que la hace útil como referencia para validar pipelines de conversión de pesos a MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta comprobaciones funcionales en oMLX 0.8.7:

| Comprobación | Resultado en oMLX 0.8.7 |
|---|---|
| Texto | Devolvió `42` para el prompt de prueba |
| Visión | Clasificó correctamente una flor y un edificio en fotos separadas |
| Orden de imágenes | Eligió la segunda foto al preguntar cuál mostraba la flor |
| Tool calling | Solicitó la función esperada con `Paris` como ciudad |
| Streaming | Devolvió el valor esperado a partir de una respuesta de herramienta simulada |

La model card indica explícitamente que estas pruebas cortas ejercitan el runtime, que el modelo no llamó a ningún servicio externo y que no se ha benchmarkeado la conversión ni probado la ventana de contexto completa.

## Requisitos de hardware

- Descarga: 59,58 GB (55,49 GiB) incluyendo tokenizador y archivos de recuperación.
- Pesos: 55,46 GiB en 1.436 tensores BF16, sin cuantización.
- Memoria: requiere memoria unificada de Apple Silicon; hay que dejar memoria adicional para macOS, el motor de inferencia, el procesamiento de imágenes y la caché de atención.
- GPU recomendadas: Apple Silicon (el runtime probado es oMLX 0.8.7); no se indican modelos concretos de chip ni cantidad mínima de memoria.
- Cabe en GPU consumer: no aplica en el sentido habitual; está pensado para Mac con memoria unificada, no para GPUs NVIDIA. No hay datos sobre su ejecución en CUDA.
- Opciones de despliegue: MLX y oMLX 0.8.7 (runtime probado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card no ha benchmarkeado la conversión ni ha probado la ventana de contexto completa de 1.048.576 tokens; solo se han ejecutado prompts cortos.
- El modelo es "uncensored": según la model card, puede responder a peticiones que el modelo base rechazaría, lo que implica riesgos de contenido inapropiado o dañino en producción.
- La Muse Glimmer Usage Policy especifica que el modelo está destinado a adultos; es necesario revisarla antes de cualquier despliegue.
- Aunque la licencia es Apache 2.0, la Usage Policy añadida impone restricciones adicionales que deben cumplirse.
- La entrada de vídeo no está habilitada en oMLX 0.8.7 pese a conservarse los ajustes de vídeo del modelo fuente.
- Diferentes motores de inferencia pueden producir respuestas distintas, según advierte la model card.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de lo habitual en modelos de este tipo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La conversión está orientada a Apple Silicon con MLX; no se ofrece soporte para otros formatos o backends.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Revisión concreta del checkpoint fuente: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/c3dfca9ffb812d77a89ea5976565de8da79242dc
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- Registro de conversión: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/verification/conversion.json
- Instrucciones de verificación y restauración: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/verification/README.md
- Licencia Apache 2.0: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/LICENSE
- Muse Glimmer Usage Policy: https://huggingface.co/pastashrimps/Muse-Glimmer-1.5-30B-Uncensored-MLX-BF16/blob/main/USAGE_POLICY.md
