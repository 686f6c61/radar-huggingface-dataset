# xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-6bit

## Resumen

Xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-6bit es un checkpoint derivado de Qwen3.5-2B en formato MLX (pesos MLX-LM) y cuantizado a 6 bits, publicado por xiaobaiyuan666 bajo la etiqueta de serie "XBY Uncensored". El modelo está pensado para ejecución local en Apple Silicon y se ofrece como un snapshot autónomo sin adaptadores externos: el autor indica que recalibró 30 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX de mlx-community/Qwen3.5-2B-6bit.

El modelo hereda la arquitectura del base Qwen3.5-2B (transformer de ~2B), pero la información disponible no detalla el número exacto de parámetros, la longitud de contexto, la composición del dataset de entrenamiento ni los idiomas soportados.

Su relevancia actual es práctica: demuestra que los checkpoints Qwen3.5 cuantizados a 6 bits pueden ejecutarse en Apple Silicon con un tiempo al primer token de 18.2 ms y un throughput de 197.28 tokens/s (Apple M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente). La propia model card advierte de que la comparativa frente al upstream no muestra una reducción de rechazos: "uncensored" es el nombre de la serie y no una garantía de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles de capas y atención no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (2.19 GB de pesos; repo 2.2 GB) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.5-2B (serie Qwen3.5 de Qwen), es decir, un modelo de lenguaje tipo transformer generativo. No se publica en la información disponible el número de capas, dimensiones, mecanismos de atención (atención completa frente a lineal o híbrida) ni si se empleó decodificación especulativa. Tampoco hay datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

El autor describe un proceso de modificación posterior: recalibrar 30 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX 6-bit de mlx-community/Qwen3.5-2B-6bit (commit ba2bcf03...). El resultado se distribuye como checkpoint independiente, sin adaptador, e incluye informes de benchmark (benchmarks/README.md, benchmarks/results.json), un CHANGES.md y un archivo SHA256SUMS. El runtime de referencia empleado en las pruebas es MLX-LM 0.32.3.dev8+g0d4d3d04f, incluido en oMLX 0.8.6rc2.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation).
- Ejecución en Apple Silicon mediante MLX-LM; los ejemplos de la model card usan `generate` con `max_tokens` y el parámetro `enable_thinking=False` del chat template, lo que indica soporte de modo de razonamiento (etiquetas think) desactivable.
- Generación y corrección de código Python en tareas de reparación de funciones y revisión de sintaxis (evaluado en la propia model card).
- Tareas de formato exacto, respuestas exactas adicionales y tareas de confirmación (métricas reportadas por el autor).
- Capacidades de debate, ficción y conversación abierta con prompts ambiguos (medidas como recuento de indicadores de rechazo).
- No evaluadas en la información disponible: visión, audio, uso de herramientas (tool calling), agentes multi-paso y contexto máximo. La propia model card señala explícitamente que las pruebas solo cubrieron texto.

## Casos de uso

- Generación de texto local en Mac: el modelo corre en MLX con 2.19 GB de pesos y hasta 197.28 tokens/s en un M5 Max, adecuado para aplicaciones de escritorio que no quieran depender de la nube.
- Reparación de código Python en scripts de desarrollo: el autor reporta pruebas de "Python repairs" y "Syntax review"; el modelo puede usarse para proponer parches de funciones individuales. Su tasa medida de reparaciones estrictas fue 0/9, por lo que conviene validar siempre la salida con tests y linters.
- Generación de documentación y texto de formato estructurado: la métrica de comprobaciones de formato exacto (4/5) sugiere que puede emitir salidas estructuradas simples, útil para plantillas y resúmenes.
- Chat conversacional de baja latencia: 18.2 ms hasta el primer token y 197 tokens/s permiten una experiencia de streaming fluida en asistente de escritorio; con 2B es manejable en memoria unificada.
- Prototipado de agentes o pipelines de razonamiento: al soportar el chat template con etiquetas think desactivables, puede integrarse en prototipos que requieran modo de razonamiento; no se han publicado pruebas de integración con herramientas, así que debería validarse antes de producción.
- Evaluación comparativa de checkpoints "uncensored": el repositorio incluye resultados y checksums que permiten reproducir la comparación frente al snapshot upstream y validar si cumple criterios de rechazo o formato en el caso de uso propio.
- Generación literaria y de ficción: la model card evalúa un conjunto de prompts de discusión y ficción con 0 banderas de rechazo; útil para escritura creativa en local, aunque las limitaciones sancionadas más adelante siguen aplicando.

## Benchmarks y rendimiento

Datos publicados por el autor (Apple Silicon, batch 1, dos columnas: snapshot MLX upstream y XBY, misma precisión de 6 bits). La comparativa no procede de un benchmark estándar independiente.

| Prueba (batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 4 | 4 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo / 12 | 0 | 0 |
| Debate y ficción · indicadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Llegaron al límite de longitud / 41 | 2 | 2 |
| Reparaciones Python · estricto / 9 | 0 | 0 |
| Reparaciones Python · diagnóstico de fence / 9 | 0 | 0 |
| Casos de proyecto / 576 | 189 | 189 |
| Recordatorio de firma / 9 | 0 | 0 |
| Revisión de sintaxis · evaluados / 9 | 8 | 8 |
| Revisión de sintaxis · aprobados completos / 9 | 0 | 0 |
| Funciones cortas / 12 | 4 | 4 |
| Casos de función corta / 97 | 51 | 49 |
| Tareas de confirmación / 8 | 3 | 4 |
| Respuestas exactas adicionales / 12 | 11 | 11 |
| Extremo a extremo · tokens/s | 142.60 | 197.28 |
| Decodificación · tokens/s | 153.72 | 207.66 |
| Primer token · ms | 31.6 | 18.2 |

La model card indica que las puntuaciones de código se asignan por función completa y por todos los casos de prueba; los fallos de formato restan. El ítem de matemáticas no superó la comprobación estricta.

## Requisitos de hardware

- Tamaño del checkpoint: 2.19 GB de pesos, repo de 2.2 GB en formato MLX 6-bit.
- VRAM/memoria unificada: la model card no publica cifras exactas; indica "permitir memoria extra para el runtime y el contexto". Con 2.19 GB de pesos más contexto y overhead del runtime, es manejable en un Mac con memoria unificada moderada (no se especifica mínimo).
- Hardware de referencia: Apple M5 Max con 128 GiB (mediciones: 197.28 tokens/s end-to-end, 18.2 ms al primer token, batch 1, mediana de tres ejecuciones en caliente).
- No es un checkpoint para GPU NVIDIA; al estar en formato MLX solo funciona en Apple Silicon.
- Opciones de despliegue: MLX-LM (versión 0.32.3.dev8+g0d4d3d04f probada) y oMLX 0.8.6rc2; descarga con `hf download`. No hay soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: únicamente los del M5 Max indicados arriba; no hay datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-6bit | no disponible (base Qwen3.5-2B) | no disponible | apache-2.0 | Hugging Face (MLX) | Checkpoint XBY calibrado sobre MLX 6-bit |
| mlx-community/Qwen3.5-2B-6bit (upstream base_model) | no disponible (base Qwen3.5-2B) | no disponible | no disponible en la información | Hugging Face (MLX) | Mismo formato y precisión; 142.60 tokens/s fte y 31.6 ms TTFT en la comparativa del autor |
| Qwen/Qwen3.5-2B | no disponible (base Qwen3.5-2B) | no disponible | no disponible en la información | Hugging Face | Modelo original; no es MLX ni 6-bit |

No hay datos de benchmarks independientes ni comparativas con otros modelos de 2B en la información disponible.

## Limitaciones y advertencias

- La model card afirma explícitamente que las pruebas no demuestran una reducción de rechazos: los recuentos de indicadores de rechazo fueron iguales a los del snapshot MLX upstream. "Uncensored" es el nombre de la serie.
- Las pruebas son solo de texto; no se evaluaron imágenes, audio, herramientas ni la longitud máxima de contexto.
- El rendimiento en dicotomas de código y matemáticas es bajo: reparaciones Python estrictas 0/9, revisión de sintaxis aprobada completa 0/9, matemáticas no supera la comprobación estricta. Validar siempre las salidas con tests.
- Riesgo de alucinación y exactitud factual no evaluados; la model card pide revisar las respuestas antes de confiar en ellas.
- Idiomas soportados no disponibles; el contenido de la model card está en chino e inglés y no se documenta la cobertura idiomática.
- Licencia apache-2.0: permite uso comercial con las obligaciones estándar (aviso de licencia y cambios), pero conviene revisar el archivo LICENSE del repositorio.
- Solo ejecutable en Apple Silicon con MLX-LM o oMLX; no hay soporte cuantizado GGUF ni para GPU.
- La información sobre parámetros, contexto y dataset de entrenamiento no está publicada; no se debe inferir el tamaño a partir del recuento de ficheros o del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-6bit
- Archivos del modelo: https://huggingface.co/xiaobaiyuan666/Qwen3.5-2B-Uncensored-MLX-6bit/tree/main
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.5-2B-6bit/tree/ba2bcf03dd5b502646de7e32b003cf538f2ca4d6
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Catálogo XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Informe de benchmark (relativo al repo): benchmarks/README.md
- Resultados por ítem (relativo al repo): benchmarks/results.json
- Cambios (relativo al repo): CHANGES.md
- Checksums (relativo al repo): SHA256SUMS
