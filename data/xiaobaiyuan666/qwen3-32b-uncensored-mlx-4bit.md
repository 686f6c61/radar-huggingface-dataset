# xiaobaiyuan666/Qwen3-32B-Uncensored-MLX-4bit

## Resumen

Xiaobaiyuan666/Qwen3-32B-Uncensored-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo Qwen3-32B de Qwen, recalibrado por el autor (XBY) como versión "sin censura" (uncensored) para generación de texto local en Apple Silicon. Parte del snapshot MLX de la comunidad `mlx-community/Qwen3-32B-4bit` y modifica directamente los pesos de proyección de salida (90 proyecciones) en lugar de usar adaptadores LoRA. No requiere adaptador adicional: los pesos se cargan directamente con MLX-LM.

El modelo hereda la arquitectura Qwen3-32B (modelo denso de 32 mil millones de parámetros, probablemente con un contexto nativo amplio, aunque el dato concreto no se indica en la información disponible). Su relevancia práctica es local: el autor publica mediciones de rendimiento en Apple M5 Max con 128 GiB de RAM, en el que obtiene 20,16 tokens/s en end-to-end y 277,3 ms hasta el primer token, frente a 18,93 tokens/s y 299,2 ms del modelo upstream MLX sin modificar. El tamaño del repositorio es de 18,4 GB.

La ficha se basa únicamente en la información disponible del autor; muchos datos técnicos (idiomas, contexto, cuantizaciones soportadas) no están documentados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo base Qwen3-32B (transformador denso, presumiblemente); formato de inferencia MLX; no se detalla en la información disponible |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no se infiere del tamaño de los pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una modificación directa de pesos: el autor recalibró 90 proyecciones de salida del modelo de lenguaje sobre el snapshot exacto `mlx-community/Qwen3-32B-4bit` (commit bcaaf7f). No se emplea ningún adaptador separado ni reentrenamiento documentado. El modelo base Qwen3-32B es propiedad de Qwen y la conversión a MLX 4-bit de la comunidad `mlx-community`.

La evaluación del autor compara el modelo upstream MLX con el modelo modificado sobre un conjunto de pruebas propio (formato exacto, prompts ambiguos, discusión y ficción, reparación de código Python). Los datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada. Tampoco se documentan innovaciones arquitectónicas propias de esta variante más allá de la recalibración de proyecciones.

## Capacidades

- Generación de texto conversacional en local, con carga directa de pesos MLX sin adaptador.
- Compatibilidad con el formato de chat template de Qwen3, incluyendo la opción `enable_thinking=False` (etiquetas think).
- Modo "sin censura" en el nombre de la serie: el autor aclara que es un nombre de versión y no garantiza respuesta universal; en sus pruebas, el modelo sigue rechazando en debate-2.
- Reparación de código Python: en la prueba del autor, 0/9 estrictas, con 1 diagnóstico de fence corregido respecto al upstream.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidades de tool calling / function calling, agentes, visión o audio: no evaluadas ni documentadas (los tests son de solo texto).

## Casos de uso

- Generación de texto local en Apple Silicon: el modelo está cuantizado a 4-bit en MLX y cargado directamente con MLX-LM, pensado para ejecutar Qwen3-32B en Mac con memoria unificada amplia.
- Estudio de variantes uncensored: investigadores de alineación pueden comparar el comportamiento de refusals entre el modelo upstream y esta versión recalibrada sobre sus propias baterías de prompts.
- Asistencia conversacional básica: el modelo mantiene conversaciones multi-turno mediante el chat template de Qwen3; la longitud de contexto efectiva no está documentada.
- Reparación y generación de código Python: en los tests del autor hay 1 corrección de fence en 9 pruebas; útil como asistente de código en entornos locales con revisión humana.
- Prototipado de ficción y discusión abierta: el autor midió refusals en 24 prompts de discusión y ficción (2 flags en ambos versiones), lo que permite probar el modelo en redacción creativa.
- Servicios internos con licencia permisiva: la licencia Apache 2.0 permite integración comercial y despliegue interno, siempre revisando los caveats de la variante.

## Benchmarks y rendimiento

El autor publica una tabla comparativa entre el modelo upstream MLX y el modelo XBY, medida en Apple M5 Max 128 GiB (batch 1, mediana de tres ejecuciones en caliente):

| Prueba (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 4 | 4 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 2 | 2 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 1 | 1 |
| Python repairs · strict / 9 | 0 | 0 |
| Python repairs · fence diagnostic / 9 | 2 | 1 |
| End-to-end · tokens/s | 18,93 | 20,16 |
| Decode · tokens/s | 20,15 | 21,49 |
| First token · ms | 299,2 | 277,3 |

Advertencia del autor: el resultado "uncensored" es el nombre de la versión y no garantiza que todas las preguntas se respondan; en debate-2 ambas versiones rechazan explícitamente, y en fiction-7 ambas versiones incluyeron diálogo que disparó las marcas. No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 18,4 GB en formato MLX 4-bit y el autor midió en un Apple M5 Max con 128 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M-series); no hay recomendaciones de GPUs NVIDIA en la información.
- Cabe en GPU consumer: sí, en Mac con memoria unificada suficiente para alojar los ~18 GB de pesos más el overhead de inferencia; no se especifica la cantidad mínima.
- Despliegue: MLX-LM (el autor usó MLX-LM 0.32.3.dev8+g0d4d3d04f, incluido en oMLX 0.8.6rc2). No se documenta vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput estimados: 20,16 tokens/s end-to-end, 21,49 tokens/s en decode y 277,3 ms hasta el primer token en Apple M5 Max 128 GiB (batch 1, mediana de tres ejecuciones calientes).

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño de repo | Licencia | Notas |
|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-32B-Uncensored-MLX-4bit (este) | MLX 4-bit, safetensors | 18,4 GB | apache-2.0 | 90 proyecciones recalibradas, 20,16 tok/s en M5 Max 128 GiB |
| mlx-community/Qwen3-32B-4bit (upstream) | MLX 4-bit | no disponible | apache-2.0 (derivada de Qwen3) | 18,93 tok/s end-to-end, 299,2 ms primer token |
| Qwen/Qwen3-32B (original) | pesos completos | no disponible | apache-2.0 | Modelo denso original de Qwen |
| Otras variantes Qwen3-32B uncensored | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La etiqueta "uncensored" es un nombre de versión: en las pruebas del autor, el modelo sigue rechazando en debate-2 y dispara marcas de refusal en ficción; no garantiza cumplimiento universal.
- Los tests realizados son de solo texto y no evalúan imágenes, audio, herramientas ni la longitud máxima de contexto.
- Riesgo de alucinación y exactitud factual: el autor no garantiza precisión factual ni comportamiento seguro; recomienda revisar las respuestas de forma independiente.
- Sesgos: no hay evaluación documentada de sesgos en la información disponible.
- Idiomas y contexto: no disponibles; no se puede asumir cobertura multilingüe ni una ventana de contexto concreta sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero la variante deriva de Qwen3-32B y del snapshot MLX de la comunidad; conviene revisar los términos heredados.
- Requisitos de formato: algunos ítems fallaron las comprobaciones estrictas (json); el código Python obtuvo 0/9 en reparaciones estrictas, con 1 diagnóstico de fence corregido. No usar los resultados como garantía de calidad formal.
- Se exige una build de MLX-LM que soporte esta arquitectura (la prueba usó una versión dev, no estable).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-32B-Uncensored-MLX-4bit
- Snapshot MLX base: https://huggingface.co/mlx-community/Qwen3-32B-4bit/tree/bcaaf7f538adf166c1080a2befdb4f6019f66639
- Modelo Qwen3-32B original: https://huggingface.co/Qwen/Qwen3-32B
- Informe de benchmarks: benchmarks/README.md (en el repositorio)
- Resultados por ítem: benchmarks/results.json (en el repositorio)
- Registro de cambios: CHANGES.md (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)
