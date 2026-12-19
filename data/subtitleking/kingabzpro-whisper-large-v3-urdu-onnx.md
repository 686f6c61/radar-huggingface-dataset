# subtitleking/kingabzpro-whisper-large-v3-urdu-onnx

## Resumen

`kingabzpro-whisper-large-v3-urdu-onnx` es una conversión a ONNX del checkpoint fine-tuneado `kingabzpro/whisper-large-v3-urdu`, un modelo de reconocimiento automático del habla (ASR) basado en Whisper large-v3 y especializado en urdu. El fine-tuning original lo realizó Abid Ali Awan (kingabzpro) sobre el corpus Common Voice 17.0; esta variante, publicada por el usuario `subtitleking`, solo cambia el formato de pesos para permitir inferencia en navegador con Transformers.js y WebGPU.

La relevancia de esta ficha radica en su despliegue cliente: el modelo se usa en Wolfcaps, un generador de subtítulos gratuito que procesa el vídeo localmente en el dispositivo sin enviar datos a servidores. El repositorio ocupa 2,1 GB e incluye un encoder en fp16 y un decoder fusionado cuantizado a 4 bits, lo que reduce los requisitos de memoria frente al checkpoint original en PyTorch.

Al tratarse de una conversión de formato y no de un entrenamiento nuevo, las capacidades, sesgos y rendimiento del modelo son los del checkpoint base `kingabzpro/whisper-large-v3-urdu`; el autor de este repositorio no aporta métricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) |
| Parametros totales | no disponible (Whisper large-v3 tiene aproximadamente 1550 M en el checkpoint original; el repo ONNX cuantizado ocupa 2,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | Encoder en fp16 con I/O fp32; decoder fusionado con past key values en MatMul 4-bit (bloque 32, simetrico) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/encoder_model_fp16.onnx`, `onnx/decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper large-v3: un encoder transformer que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de transcripción. El checkpoint base fue fine-tuneado por Abid Ali Awan sobre Common Voice 17.0 para la tarea de ASR en urdu; no se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación de este repositorio es exclusivamente de despliegue: exportación con Optimum ONNX en modo `automatic-speech-recognition-with-past`, encoder en fp16 con entradas y salidas fp32, y decoder fusionado cuantizado a 4 bits mediante MatMul con bloques de 32 y cuantización simétrica. El proceso es reproducible con el directorio `tools/convert-whisper/` del repositorio SubtitleKing. No se introduce decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla en urdu, orientado a transcripción y generación de subtítulos.
- Decodificación con past key values en el decoder fusionado, lo que acelera la generación autorregresiva en inferencia.
- Ejecución en navegador mediante Transformers.js con backend WebGPU, sin necesidad de servidor.
- Procesamiento local del vídeo en Wolfcaps: el contenido no sale del dispositivo del usuario.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al urdu según la etiqueta de idioma del repositorio.

## Casos de uso

- Generación de subtítulos en urdu en el navegador: integración directa con Transformers.js y WebGPU para transcribir vídeo localmente en Wolfcaps, con la ventaja de que el vídeo no se sube a ningún servidor.
- Aplicaciones web de accesibilidad: transcripción de contenido audiovisual en urdu para personas con discapacidad auditiva, ejecutándose en el cliente sin coste de infraestructura backend.
- Edición de vídeo en el navegador: generación de pistas SRT o VTT en herramientas web de edición que necesitan transcripción sin salir del entorno del usuario.
- Procesamiento de contenido sensible: transcripción de grabaciones con datos personales o confidenciales en urdu donde no se permite enviar audio a la nube.
- Prototipado rápido de ASR en urdu: uso en demos y pruebas de concepto con WebGPU sin montar un servidor de inferencia.
- Transcripción offline en dispositivos: aplicaciones de escritorio o PWA que cachean los modelos ONNX y transcriben sin conexión.
- Análisis de audio en entornos con privacidad regulada: cumplimiento de requisitos de residencia de datos al mantener el audio en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, MMLU ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,1 GB; con encoder fp16 y decoder 4-bit, la huella en memoria debería situarse por debajo de los 2 GB en inferencia, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible en la información proporcionada; el despliegue objetivo es WebGPU en navegador, por lo que se requiere un navegador con soporte WebGPU (Chrome, Edge, etc.) y una GPU compatible.
- GPU de consumo: al estar cuantizado a 4 bits en el decoder, es plausible su ejecución en GPUs de consumo con WebGPU, pero no hay datos oficiales de compatibilidad ni de rendimiento por modelo.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web y WebGPU; también puede ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kingabzpro-whisper-large-v3-urdu-onnx | no disponible (repo 2,1 GB) | no disponible (ventanas de 30 s) | urdu | Apache-2.0 | ONNX (fp16 + q4) |
| kingabzpro/whisper-large-v3-urdu | no disponible (Whisper large-v3 ~1550 M) | no disponible (ventanas de 30 s) | urdu | Apache-2.0 | PyTorch / safetensors |
| openai/whisper-large-v3 | ~1550 M | no disponible (ventanas de 30 s) | multilingue | Apache-2.0 | PyTorch / safetensors |

La ventaja diferencial de esta variante frente al checkpoint original y frente a Whisper large-v3 es el formato ONNX cuantizado, orientado a inferencia en navegador con WebGPU. No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Es una conversión de formato: no se ha reentrenado ni evaluado el modelo en este repositorio, por lo que hereda los sesgos y errores del checkpoint `kingabzpro/whisper-large-v3-urdu`.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio de baja calidad; no se documenta mitigación específica.
- Soporte limitado al urdu; no se garantiza un comportamiento correcto en otros idiomas.
- La cuantización 4-bit del decoder puede introducir una degradación de precisión frente al checkpoint original; no se publican métricas de WER comparativas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe citar el trabajo original de Abid Ali Awan (kingabzpro) según indica la model card.
- Dependencia de WebGPU en navegador: la inferencia en cliente requiere un navegador y una GPU compatibles; no hay fallback documentado a CPU.
- No se documentan requisitos mínimos de memoria ni latencias, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subtitleking/kingabzpro-whisper-large-v3-urdu-onnx
- Checkpoint base: https://huggingface.co/kingabzpro/whisper-large-v3-urdu
- Perfil del autor original: https://huggingface.co/kingabzpro
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicación Wolfcaps: https://wolfcaps.com
- Generador de subtítulos en urdu: https://wolfcaps.com/urdu-subtitle-generator
