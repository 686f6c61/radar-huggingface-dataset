# Retrieve0/Qwen3-ForcedAligner-0.6B-EXL3-Decoder

## Resumen

Qwen3-ForcedAligner-0.6B-EXL3-Decoder es una cuantización en formato EXL3 (ExLlamaV3) a 4 bits por peso del decodificador de texto del modelo Qwen3-ForcedAligner-0.6B, publicado por el usuario Retrieve0. No se trata de un modelo nuevo, sino de una conversión optimizada para inferencia de un modelo de alineación forzada (forced alignment) de audio y transcripción, es decir, la tarea de asignar marcas temporales precisas a cada palabra de una transcripción dada sobre una señal de audio. El modelo base lo desarrolla el equipo Qwen de Alibaba.

La relevancia de esta ficha está en que el autor documenta una comparativa de latencia muy concreta sobre el conjunto LibriSpeech test-clean (2.620 enunciados, 52.576 elementos alineados), midiendo el pipeline completo con un encoder TensorRT en BF16 y este decodificador EXL3 4 bpw. El resultado reportado es una latencia mediana de 39,52 ms frente a 93,13 ms del backend oficial de Transformers en BF16 y 139,55 ms del backend GGUF INT4 + Q4_K.

El repositorio ocupa 0,9 GB y los pesos safetensors suman 422.223.872 parámetros reales. La licencia es Apache-2.0, heredada del modelo base. Es un artefacto de despliegue para pipelines de ASR con marcas temporales, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), decodificador de texto del alineador forzado; se usa con encoder TensorRT independiente |
| Parametros totales | 422.223.872 (pesos safetensors reales); el modelo base se denomina 0.6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4 bits por peso (4 bpw); LM head mantenido a 16 bits |
| Idiomas soportados | no disponible en la model card; el ejemplo de uso emplea `--language English` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo es un decodificador Transformer de la familia Qwen3, derivado del alineador forzado Qwen3-ForcedAligner-0.6B. La innovación de esta conversión concreta es el tratamiento del cabezal de clasificación del alineador: según la model card, el cabezal tiene 5.000 filas reales, y el exportador rellena el LM head con ceros hasta 152.064 filas manteniéndolo en 16 bits, de modo que la cuantización a 4 bpw no degrada las filas de clasificación. El runtime ejecuta una única pasada forward sobre el prompt completo (sin caché KV) y toma el argmax en cada posición de etiqueta timestamp.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO; esos datos pertenecen al modelo base y no se detallan en la información proporcionada. El autor indica que los pesos se basan en Qwen/Qwen3-ForcedAligner-0.6B y que debe conservarse la atribución y la licencia upstream.

## Capacidades

- Alineación forzada de transcripciones sobre audio: asigna marcas temporales a nivel de palabra o elemento a partir de un texto de transcripción y una señal de audio.
- Generación de subtítulos en formatos de salida como SRT, según el ejemplo de uso de la model card.
- Procesamiento de prompt completo en una sola pasada forward, sin necesidad de caché KV, lo que simplifica el despliegue.
- Integración con encoder TensorRT (Qwen3-ForcedAligner-0.6B-TensorRT-Encoder) dentro del repositorio Qwen3-ASR-TensorRT.
- Soporte de selección de idioma mediante parámetro (`--language`), con ejemplo documentado en inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio directo más allá de la tarea de alineación.

## Casos de uso

- Generación de subtítulos SRT para vídeo o audio: el pipeline documentado produce directamente un fichero `.srt` a partir de un WAV y un fichero de transcripción, con marcas temporales por palabra.
- Sincronización de transcripciones en herramientas de edición: permite alinear un texto ya revisado por un humano con el audio original para obtener tiempos exactos sin re-transcribir.
- Pipelines de ASR en producción con latencia ajustada: la latencia mediana de 39,52 ms sobre LibriSpeech test-clean lo hace adecuado para etapas de post-proceso en tiempo casi real.
- Indexación y búsqueda de audio: las marcas temporales por palabra permiten construir índices que enlazan fragmentos de audio con posiciones exactas del texto.
- Evaluación de sistemas ASR: sirve para comparar la salida de distintos motores de transcripción contra una referencia temporal común.
- Despliegue en entornos con recursos limitados: al ocupar 0,9 GB en el repositorio y usar cuantización 4 bpw, encaja en pipelines donde el presupuesto de memoria es reducido.
- Investigación en fonética y análisis del habla: la alineación a nivel de elemento facilita estudios de duración y segmentación.

## Benchmarks y rendimiento

Datos reportados por el autor sobre los 2.620 enunciados de LibriSpeech `test-clean` y 52.576 elementos alineados, con encoder TensorRT BF16:

| Backend | Latencia mediana (ms) | P90 (ms) | Coincidencia exacta de límites | Diferencia absoluta media (ms) |
|---|---|---|---|---|
| TensorRT BF16 encoder + EXL3 4 bpw decoder | 39,52 | 63,87 | 98,0 % | 4,71 |
| TensorRT BF16 encoder + TensorRT BF16 decoder | 25,06 | 42,02 | 99,2 % | 1,50 |
| Transformers BF16 (oficial) | 93,13 | 114,06 | referencia | referencia |
| GGUF INT4 + Q4_K | 139,55 | 182,02 | 96,2 % | 8,73 |

La secuencia de tokens coincidió en todos los enunciados según el autor. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 422 millones de parámetros en 4 bpw y un LM head de 152.064 filas a 16 bits, el peso del decodificador es reducido, pero el consumo real depende del encoder TensorRT y del runtime.
- GPU recomendadas: el pipeline documentado usa TensorRT, por lo que se beneficia de GPUs NVIDIA; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño debería caber en GPUs de consumo modernas, pero no hay datos verificados.
- Opciones de despliegue: exllamav3 (formato nativo EXL3), TensorRT para el encoder, y el repositorio Qwen3-ASR-TensorRT con el backend `tensorrt-exllama`.
- Latencia y throughput: mediana de 39,52 ms y P90 de 63,87 ms por elemento alineado en la configuración medida; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Latencia medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-EXL3-Decoder (este) | 422 M reales | no disponible | 39,52 ms mediana | Apache-2.0 | Hugging Face (exllamav3) |
| Qwen3-ForcedAligner-0.6B (oficial, Transformers BF16) | 0,6 B | no disponible | 93,13 ms mediana | Apache-2.0 | Hugging Face |
| Qwen3-ForcedAligner-0.6B GGUF INT4 + Q4_K | 0,6 B | no disponible | 139,55 ms mediana | Apache-2.0 | Hugging Face (formato GGUF) |

No se dispone de comparación con alineadores forzados de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización: la calidad depende del modelo base y de la precisión del cabezal de clasificación, que el autor mantiene en 16 bits precisamente para evitar degradación.
- El 2,0 % de los límites no coincide exactamente con la salida oficial y la diferencia absoluta media es de 4,71 ms, lo que puede ser relevante en aplicaciones que exijan precisión de milisegundos.
- Requiere un encoder TensorRT separado y el repositorio Qwen3-ASR-TensorRT; no es un modelo autónomo.
- No se documentan idiomas soportados más allá del ejemplo en inglés; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un alineador, el riesgo principal es de desalineación temporal, no de generación libre.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución y el aviso de licencia del modelo base.
- El repositorio tiene 152 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- No se especifican requisitos mínimos de VRAM ni GPUs validadas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-EXL3-Decoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Encoder TensorRT: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Encoder
- Repositorio Qwen3-ASR-TensorRT: https://github.com/lost0427/Qwen3-ASR-TensorRT
- Imagen comparativa: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-EXL3-Decoder/resolve/main/qwen3-aligner-comparison.png
- Imagen de latencia por etapa: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-EXL3-Decoder/resolve/main/qwen3-aligner-stage-latency.png
