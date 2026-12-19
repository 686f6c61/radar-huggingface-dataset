# subtitleking/ivrit-whisper-large-v3-onnx

## Resumen

`subtitleking/ivrit-whisper-large-v3-onnx` es una conversión a ONNX del checkpoint `ivrit-ai/whisper-large-v3` de ivrit.ai, un ajuste fino de Whisper large-v3 especializado en reconocimiento automático de voz (ASR) en hebreo. El modelo original parte de la arquitectura encoder-decoder transformer de Whisper large-v3 (OpenAI), con aproximadamente 1.550 millones de parámetros, y ha sido reentrenado por ivrit.ai sobre datos en hebreo para mejorar la transcripción en ese idioma. Esta versión concreta no modifica los pesos: solo cambia el formato para permitir inferencia en navegador mediante Transformers.js y WebGPU.

El repositorio publica un encoder en fp16 (`onnx/encoder_model_fp16.onnx`) y un decoder fusionado cuantizado a 4 bits con past key values (`onnx/decoder_model_merged_q4.onnx`), generados con la exportación ONNX de Optimum. El resultado ocupa 2,1 GB en el repositorio y está pensado para ejecutarse íntegramente en el cliente, sin enviar audio a servidores. Es relevante porque demuestra un caso de uso práctico de ASR de alta calidad en hebreo con privacidad por diseño, integrado en la aplicación Wolfcaps de generación de subtítulos en el navegador.

La licencia es Apache 2.0, heredada del checkpoint base, y el modelo está etiquetado únicamente para hebreo (`he`). El pipeline declarado es `automatic-speech-recognition` y la librería de destino es Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (encoder-decoder transformer con atención encoder-decoder), exportado a ONNX |
| Parametros totales | Aproximadamente 1.550 millones (heredados de Whisper large-v3; no se indica el recuento exacto en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estándar de Whisper); no disponible un valor alternativo en la model card |
| Tipos de cuantizacion | Encoder en fp16 con E/S fp32; decoder fusionado con past key values en 4 bits (MatMul, bloque 32, simétrico) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `decoder_model_merged_q4.onnx`), más tokenizer y configs del modelo fuente |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3: un encoder que procesa espectrogramas log-Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos. El checkpoint original fue entrenado por OpenAI sobre datos multilingües y posteriormente ajustado por ivrit.ai sobre corpus en hebreo para especializarlo en ese idioma. La model card de este repositorio no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al trabajo de ivrit.ai y no se reproducen aquí.

La innovación técnica de esta ficha es la conversión de formato, no el entrenamiento. Se usó la exportación ONNX de Optimum con la tarea `automatic-speech-recognition-with-past`, manteniendo el encoder en fp16 con entradas y salidas fp32 y comprimiendo el decoder a 4 bits mediante MatMul cuantizado en bloques de 32 con cuantización simétrica. El decoder fusionado conserva los past key values, lo que permite reutilizar la caché de atención entre pasos de decodificación y reduce el coste de generación en el navegador. El proceso es reproducible con el directorio `tools/convert-whisper/` del repositorio SubtitleKing.

## Capacidades

- Reconocimiento automático de voz en hebreo con calidad cercana al checkpoint large-v3 completo, según la descripción del autor ("Best quality").
- Transcripción de audio de hasta 30 segundos por segmento, con encadenamiento de segmentos para grabaciones más largas.
- Ejecución en navegador mediante Transformers.js con backend WebGPU, sin envío de datos a servidores.
- Generación de subtítulos a partir de audio o vídeo, integrada en la aplicación Wolfcaps.
- Soporte de cuantización 4-bit en el decoder para reducir el tamaño de descarga y el uso de memoria en cliente.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe, modo de razonamiento ni traducción a otros idiomas en la información disponible.

## Casos de uso

- Subtitulado de vídeo en el navegador: el modelo transcribe audio en hebreo íntegramente en el cliente con WebGPU, de modo que el vídeo nunca sale del dispositivo; encaja en herramientas como Wolfcaps para generar subtítulos sin subida a servidores.
- Transcripción privada de reuniones y entrevistas: al ejecutarse localmente, permite procesar grabaciones con contenido sensible en hebreo sin exponer el audio a servicios externos.
- Accesibilidad en sitios web: integrado vía Transformers.js, puede generar subtítulos en directo o diferidos para contenido en hebreo sin infraestructura de servidor de ASR.
- Aplicaciones de escritorio o extensiones de navegador: el formato ONNX con decoder 4-bit reduce el peso de descarga y permite empaquetar el modelo en clientes con recursos limitados.
- Archivado y búsqueda de audio en hebreo: transcripción por lotes en local para indexar grabaciones y habilitar búsqueda textual sobre ellas.
- Prototipado de ASR en hebreo sin GPU en servidor: útil para desarrolladores que quieren evaluar la calidad del checkpoint de ivrit.ai en su propio hardware antes de desplegar una solución mayor.
- Educación y aprendizaje de hebreo: generación de transcripciones de material audiovisual para estudio, con la ventaja de que el procesamiento ocurre en el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, MMLU ni comparativas numéricas con otros modelos; solo indica que se trata de la variante de "mejor calidad" del checkpoint de ivrit.ai.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 2,1 GB y el decoder está cuantizado a 4 bits, por lo que el uso de memoria es inferior al del checkpoint fp16 completo (que rondaría los 3 GB de pesos).
- GPU recomendadas: no se especifican en la model card; el destino declarado es WebGPU en navegador, lo que implica GPUs de consumo compatibles con WebGPU (por ejemplo, integradas modernas o dedicadas de gama media y alta).
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con WebGPU y al menos 4 GB de memoria disponibles, aunque el autor no publica requisitos mínimos verificados.
- Opciones de despliegue: Transformers.js con WebGPU (destino principal); los archivos ONNX también pueden ejecutarse con ONNX Runtime en otros entornos, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| subtitleking/ivrit-whisper-large-v3-onnx | ~1.550 M (Whisper large-v3) | 30 s por segmento | Hebreo | Apache 2.0 | ONNX (encoder fp16, decoder 4-bit) | Conversión para navegador con Transformers.js/WebGPU |
| ivrit-ai/whisper-large-v3 | ~1.550 M | 30 s por segmento | Hebreo | Apache 2.0 | Safetensors (checkpoint original) | Modelo fuente; requiere PyTorch/Transformers en servidor o local |
| openai/whisper-large-v3 | ~1.550 M | 30 s por segmento | Multilingüe (incluye hebreo) | Apache 2.0 (según el repositorio de OpenAI) | Safetensors | Modelo generalista; el ajuste de ivrit.ai está especializado en hebreo |

No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada, por lo que la comparativa se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está etiquetado solo para hebreo (`he`); no se garantiza un rendimiento correcto en otros idiomas aunque Whisper large-v3 sea multilingüe de origen.
- La ventana de audio es de 30 segundos por segmento, con las limitaciones habituales de Whisper en grabaciones largas (posibles errores en los cortes y en la coherencia entre segmentos).
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios prolongados o habla no hebrea.
- La cuantización 4-bit del decoder puede introducir una degradación de calidad frente al checkpoint original en fp16; el autor no publica métricas que cuantifiquen esa pérdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene citar el trabajo de ivrit.ai según solicita el autor.
- El destino principal es WebGPU en navegador; el rendimiento y la compatibilidad dependen del navegador y de la GPU del cliente, y no se documentan requisitos mínimos verificados.
- No se documentan sesgos específicos del ajuste en hebreo ni evaluación sobre variedades dialectales o acentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/subtitleking/ivrit-whisper-large-v3-onnx
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3
- ivrit.ai: https://www.ivrit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicación Wolfcaps: https://wolfcaps.com
- Transcripción y subtítulos en hebreo en Wolfcaps: https://wolfcaps.com/hebrew-transcription
