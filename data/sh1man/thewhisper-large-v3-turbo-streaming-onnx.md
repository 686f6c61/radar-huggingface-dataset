# Sh1man/thewhisper-large-v3-turbo-streaming-onnx

## Resumen

`Sh1man/thewhisper-large-v3-turbo-streaming-onnx` es una exportación a ONNX en fp16 del modelo de reconocimiento automático del habla `TheStageAI/thewhisper-large-v3-turbo`, que a su vez deriva de `openai/whisper-large-v3-turbo`. El repositorio lo publica el usuario Sh1man con el objetivo de ejecutar transcripción en tiempo real sin dependencias de PyTorch ni de `transformers` en tiempo de inferencia, pensado para re-decodificar un búfer corto de audio de forma continua.

La particularidad principal es que los grafos están construidos alrededor de una ventana de 10 segundos (configurable en el script de exportación a 10, 15, 20 o 30 segundos), con decodificación basada en tokens de marca temporal, detección de idioma y alineamiento de palabras mediante DTW. El paquete se compone de cuatro grafos ONNX separados (`features`, `encoder`, `decoder` y `alignment`), un `tokenizer.json` y metadatos, con un tamaño total de repositorio de 1,6 GB.

Es relevante porque demuestra un patrón de despliegue de Whisper orientado a streaming de baja latencia sobre TensorRT y ONNX Runtime, con una latencia medida de unos 27 ms por búfer en una RTX 5080, y porque separa la exportación de streaming (ventana de 10 s) de la de transcripción offline (ventana de 30 s, en otro repositorio del mismo autor), evitando la carga de un decodificador completo en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a grafos ONNX |
| Parametros totales | No disponible en la informacion proporcionada (repo de 1,6 GB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 s por defecto (exportable a 15, 20 o 30 s); 1000 marcos de 128 mel |
| Tipos de cuantizacion | fp16 (grafos); no se documentan otras precisiones en este repositorio |
| Idiomas soportados | Multilingue (evaluado en 9 idiomas en la comprobacion de precision) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (grafos separados: `features.onnx`, `encoder.onnx`, `decoder.onnx`, `alignment.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un transformer encoder-decoder con 4 capas de decodificador (los grafos exponen índices de capa `i = 0..3` para las proyecciones `cross_key`, `cross_value`, `past_key`, `past_value`, `present_key` y `present_value`). La exportación divide el modelo en cuatro grafos: `features.onnx` calcula características log-mel de 128 canales sobre 1000 marcos a partir de 160400 muestras de audio a 16 kHz; `encoder.onnx` produce las proyecciones K/V de atención cruzada para todas las capas del decodificador; `decoder.onnx` ejecuta un paso de decodificación con caché KV de auto-atención y aplica las reglas de tokens de marca temporal; `alignment.onnx` calcula el coste DTW para los tiempos de palabra a partir de la atención de las cabezas de alineamiento.

El decodificador aplica restricciones equivalentes a `WhisperTimeStampLogitsProcessor` mediante los parámetros `min_text`, `min_timestamp` y `max_timestamp`, con transiciones de estado definidas para el primer paso, tras un par de marcas temporales cerrado o la primera marca temporal, tras una marca temporal aislada y tras texto. La exportación se genera con `export_onnx.py` (ejecutable con `uv run export_onnx.py <dir> [--window-sec N]`). No se documentan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si hubo RLHF o DPO; esos datos corresponden al modelo original de OpenAI y no se reproducen aquí.

## Capacidades

- Reconocimiento automático del habla multilingüe en ventanas cortas de audio de 10 s (ampliable a 15, 20 o 30 s en la exportación).
- Detección de idioma mediante la salida `language`, calculada tras el token `startoftranscript` aislado.
- Decodificación con marcas temporales activas (sin `notimestamps`), con restricciones de rango de tokens aplicadas en cada paso.
- Alineamiento de palabras (word timings) mediante DTW sobre la atención de las cabezas de alineamiento, expuesta en la salida `alignment`.
- Ejecución por pasos con gestión explícita de caché KV (`past_*` / `present_*`), adecuada para streaming.
- Aceleración con ONNX Runtime TensorRT EP en fp16 para el encoder y CUDA EP para el resto de grafos.
- Ejecución sin PyTorch ni `transformers` en tiempo de inferencia.

## Casos de uso

- Subtitulado en directo en videoconferencias o retransmisiones: el búfer de 10 s con marcas temporales activas y alineamiento de palabras permite emitir segmentos con tiempos por palabra de forma incremental, sin esperar a la ventana offline de 30 s.
- Transcripción de llamadas o reuniones con latencia baja: la latencia medida de 27 ms por búfer en una RTX 5080 hace viable un bucle de re-decodificación en tiempo real alimentado con audio capturado por chunks.
- Detección de idioma en pipelines de atención al cliente: la salida `language` tras el token inicial permite enrutar la conversación antes de ejecutar la transcripción completa.
- Servicios de transcripción por lotes para vídeo: procesando lotes de 8 búferes con una latencia de 100 ms, se pueden transcribir colas de cortes de audio con marcas temporales y tiempos de palabra.
- Integración en aplicaciones nativas sin stack Python de ML: al ser grafos ONNX con un `tokenizer.json` independiente, se pueden cargar desde inferidores ONNX Runtime en C++, Rust o C# sin arrastrar PyTorch.
- Generación de transcripciones anotadas para análisis de conversaciones: el coste DTW permite asociar cada palabra a una posición del encoder de 20 ms, útil para alinear transcripción y audio en herramientas de auditoría.
- Reconocimiento embebido en estaciones de trabajo con GPU NVIDIA: el uso de TensorRT EP y CUDA EP permite reutilizar la caché de engine entre arranques, manteniéndola en un directorio separado por versión de `encoder.onnx`.

## Benchmarks y rendimiento

La model card reporta una comprobación de precisión sobre 540 clips del conjunto de test de FLEURS en 9 idiomas, comparando estos grafos ONNX con una implementación de referencia en PyTorch fp16 con los mismos pesos: la diferencia de WER es de +0,05 puntos porcentuales (intervalo de confianza al 95 % de −0,02 a +0,13).

| Metrica | Resultado |
|---|---|
| WER (FLEURS test, 9 idiomas, 540 clips) vs. PyTorch fp16 | +0,05 pp (IC 95 %: −0,02 a +0,13) |
| Latencia por búfer, incluyendo word timings (RTX 5080, ONNX Runtime 1.32, TensorRT 10.16) | ~27 ms |
| Latencia por búfer, lote de 8 | ~100 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card menciona un consumo que creció hasta 9 GB frente a 5 GB con la estrategia `kSameAsRequested` en lugar de la predeterminada `arena_extend_strategy`, lo que sitúa el uso esperable en torno a 5 GB con la configuración recomendada.
- GPU recomendadas: la model card documenta ejecución en una RTX 5080; al usar TensorRT EP y CUDA EP, se requiere una GPU NVIDIA compatible con TensorRT 10.16 y ONNX Runtime 1.32.
- Cabe en GPU de consumo: sí, según la medición sobre RTX 5080; no se documentan pruebas en otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime con TensorRT EP (encoder) y CUDA EP (resto de grafos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de ASR ONNX.
- Latencia y throughput: ~27 ms por búfer en RTX 5080 con una pasada completa incluyendo tiempos de palabra; ~100 ms para un lote de 8.
- Notas de runtime: mantener la estrategia `arena_extend_strategy` por defecto; conservar la caché del engine de TensorRT de ONNX Runtime en un directorio separado por cada versión de `encoder.onnx`, ya que la caché no depende de los pesos.

## Comparativa con modelos similares

| Modelo | Formato | Ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Sh1man/thewhisper-large-v3-turbo-streaming-onnx` | ONNX fp16 en 4 grafos | 10 s (configurable a 15, 20, 30 s) | CC BY 4.0 | Hugging Face |
| `Sh1man/thewhisper-large-v3-turbo-onnx` | ONNX fp16, offline | 30 s, sin marcas temporales | No disponible en la información | Hugging Face |
| `TheStageAI/thewhisper-large-v3-turbo` | Pesos del modelo base | No disponible | No disponible en la información | Hugging Face |
| `openai/whisper-large-v3-turbo` | PyTorch | 30 s | No disponible en la información | Hugging Face |

La diferencia clave frente a los otros tres reside en que este repositorio está orientado a streaming con ventana corta, marcas temporales y alineamiento de palabras, y no es intercambiable con la exportación offline del mismo autor.

## Limitaciones y advertencias

- Los archivos de este repositorio no son intercambiables con los de `Sh1man/thewhisper-large-v3-turbo-onnx` (exportación offline de 30 s sin marcas temporales).
- El repositorio no contiene los pesos originales en PyTorch; es solo una conversión a ONNX, por lo que la precisión depende íntegramente del modelo base `TheStageAI/thewhisper-large-v3-turbo`.
- La ventana de 10 s limita el contexto acústico por paso; no se documenta el comportamiento del modelo en segmentos con solapamiento en los bordes del búfer.
- La comprobación de precisión cubre 9 idiomas y 540 clips; no se reportan métricas por idioma ni en condiciones de ruido o audio de baja calidad.
- Riesgo de alucinación no evaluado en la información disponible; Whisper puede generar texto inventado en silencios o audio no vocal.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución; los pesos son de TheStageAI y derivan de OpenAI Whisper.
- Requiere stack NVIDIA (TensorRT 10.16 y ONNX Runtime 1.32) para alcanzar las latencias declaradas; no se documenta rendimiento en CPU ni en GPU de otros fabricantes.
- Las salidas `cost` de `alignment.onnx` tienen valores indefinidos fuera de las longitudes de cada elemento del lote, lo que exige enmascarado en la aplicación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- https://huggingface.co/Sh1man/thewhisper-large-v3-turbo-streaming-onnx
- https://huggingface.co/Sh1man/thewhisper-large-v3-turbo-onnx
- https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- https://huggingface.co/openai/whisper-large-v3-turbo
- https://huggingface.co/datasets/google/fleurs
