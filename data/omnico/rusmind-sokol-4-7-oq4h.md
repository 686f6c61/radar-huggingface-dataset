# Omnico/RusMind-Sokol-4.7-oQ4h

## Resumen

RusMind-Sokol-4.7-oQ4h es una cuantización mixta del modelo RusMind-Sokol-4.7, publicada por el usuario Omnico en Hugging Face. El checkpoint contiene 3.094.524.416 parámetros lógicos y se distribuye en formato MLX (safetensors), pensado para inferencia en hardware Apple Silicon. La cuantización se ha realizado con la herramienta oQ de oMLX v0.8.5, que aplica precisión mixta por tensor en lugar de una cuantización uniforme.

El modelo base pertenece a la familia Qwen3.5 (según la etiqueta `qwen3_5` del repositorio), de la que no se proporcionan detalles adicionales en la información disponible. El nombre "RusMind-Sokol-4.7" sugiere un ajuste orientado al ruso, aunque la model card no confirma idiomas ni datos de entrenamiento. La relevancia de esta ficha radica en documentar una cuantización MLX de precisión mixta con un promedio efectivo declarado de 14,009 bits por peso, un dato poco habitual que conviene interpretar con cautela.

El checkpoint ocupa 5,419 GB (5,047 GiB) y no registra descargas ni interacciones en el momento de la consulta. La información pública es muy limitada: no hay licencia, idiomas, pipeline ni resultados de evaluación declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiqueta `qwen3_5`); detalles no disponibles |
| Parametros totales | 3.094.524.416 (3,095B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ (oMLX v0.8.5): affine 4-bit grupo 64, affine 6-bit grupo 64, BF16 y U32; promedio efectivo 14,009 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de la etiqueta `qwen3_5`, que apunta a un transformer de la familia Qwen3.5. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Todo ello debe considerarse no disponible.

La innovación documentada es exclusivamente la cuantización. El checkpoint distribuye los pesos en cuatro formatos de almacenamiento: 1,017B parámetros en affine 4-bit con grupo 64 (0,533 GiB, 4,50 bits/peso efectivos), 1,017B en affine 6-bit con grupo 64 (0,770 GiB, 6,50 bits/peso), 0,110B en BF16 (0,206 GiB, 16 bits/peso) y 0,950B en U32 (3,538 GiB, 32 bits/peso). El promedio declarado de 14,009 bits/peso está dominado por el bloque U32, que concentra el 70% del almacenamiento pese a representar solo el 30,7% de los pesos lógicos. Esta distribución sugiere que una parte sustancial del checkpoint no está cuantizada, lo que conviene verificar antes de asumir el ahorro de memoria típico de un 4-bit. El autor indica que el modelo se re-cuantizó el 2026-12-05 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base, aunque no documentada en la model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el nombre sugiere orientación al ruso, sin confirmación.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX permite cargar el checkpoint con la librería `mlx` en equipos con memoria unificada, aprovechando la cuantización mixta para reducir el espacio en disco frente a un BF16 equivalente.
- Prototipado de pipelines en portátiles Apple: al ocupar 5,4 GB, el modelo puede ejecutarse en máquinas con 16 GB de memoria unificada, lo que facilita pruebas de generación de texto sin GPU dedicada.
- Evaluación de técnicas de cuantización: el reparto por bloques (4-bit, 6-bit, BF16, U32) lo convierte en un caso de estudio para medir el impacto de la precisión mixta en calidad frente a cuantizaciones uniformes.
- Experimentación con la familia Qwen3.5: sirve para explorar el comportamiento del modelo base en tareas de texto cuando no se dispone de los pesos originales en un entorno MLX.
- Docencia y demostraciones: el tamaño reducido y el formato MLX simplifican su uso en talleres sobre cuantización y despliegue local.
- Bases para ajuste fino ligero en MLX: siempre que la licencia del modelo base lo permita (no disponible), el checkpoint podría servir como punto de partida para LoRA en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 5,419 GB en disco; en inferencia se necesita espacio adicional para caché KV y activaciones, por lo que conviene reservar al menos 8-10 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores) por el formato MLX. No es compatible de forma nativa con CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada. En GPUs NVIDIA consumer requeriría conversión a otro formato (por ejemplo GGUF o safetensors estándar), no documentada.
- Opciones de despliegue: librería `mlx` y `mlx-lm` en macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind-Sokol-4.7-oQ4h | 3,095B | no disponible | MLX safetensors (cuantización mixta) | no disponible | Hugging Face (0 descargas) |
| Modelo base RusMind-Sokol-4.7 | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de ~3B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base antes de cualquier despliegue en producción.
- No se documentan idiomas soportados; el nombre sugiere ruso, pero no hay confirmación.
- No hay información sobre sesgos, alineamiento ni riesgo de alucinación del modelo base.
- El promedio de 14,009 bits/peso está inflado por un bloque U32 que ocupa el 70% del almacenamiento; no debe interpretarse como una cuantización 4-bit efectiva. El ahorro de memoria frente a BF16 es menor de lo que sugiere el nombre del repositorio.
- El checkpoint se publicó el 2026-12-05 y se actualizó minutos después; el autor advierte de que las copias anteriores deben descargarse de nuevo.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- El formato MLX limita el despliegue a hardware Apple; no hay conversiones documentadas a GGUF, vLLM ni otros runners.
- No se han publicado evaluaciones de calidad tras la cuantización, por lo que se desconoce la degradación respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Omnico/RusMind-Sokol-4.7-oQ4h
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
