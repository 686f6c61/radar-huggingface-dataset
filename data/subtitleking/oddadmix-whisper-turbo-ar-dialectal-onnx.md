# subtitleking/oddadmix-whisper-turbo-ar-dialectal-onnx

## Resumen

`subtitleking/oddadmix-whisper-turbo-ar-dialectal-onnx` es una exportación a ONNX del checkpoint `oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2`, un modelo Whisper large-v3-turbo ajustado por oddadmix para reconocimiento automático del habla (ASR) en árabe con cobertura de dialectos. El ajuste se realizó sobre el corpus lahgtna, de aproximadamente 255 horas de audio en distintos dialectos árabes. La conversión la firma el usuario subtitleking y está pensada para inferencia en navegador mediante Transformers.js sobre WebGPU.

La relevancia de esta ficha radica en su formato: el encoder se distribuye en fp16 y el decoder fusionado en cuantización 4-bit (MatMul, bloque 32, simétrica), lo que reduce el peso del repositorio a 1,6 GB y permite ejecutar ASR en el cliente sin enviar audio a servidores. Es el modelo que alimenta Wolfcaps, un generador de subtítulos gratuito que procesa el vídeo localmente en el dispositivo.

Al tratarse de una conversión de formato y no de un modelo nuevo, todo el mérito del entrenamiento y del ajuste dialectal corresponde a oddadmix; este repositorio solo modifica el formato de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer con atención, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Encoder fp16 con I/O fp32; decoder fusionado 4-bit MatMul (bloque 32, simétrica) |
| Idiomas soportados | Árabe (`ar`), con cobertura de dialectos árabes |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo, una arquitectura encoder-decoder de tipo transformer orientada a reconocimiento automático del habla. El checkpoint original fue ajustado por oddadmix sobre el corpus lahgtna, con unas 255 horas de audio repartidas entre dialectos árabes, lo que desplaza el comportamiento del modelo hacia variantes dialectales del árabe frente al árabe estándar moderno. No se dispone de datos sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a ONNX se realizó con la exportación de Optimum para `automatic-speech-recognition-with-past`, manteniendo el encoder en fp16 con entradas y salidas en fp32 y cuantizando el decoder fusionado a 4-bit con MatMul de bloque 32 y cuantización simétrica. El decoder conserva el mecanismo de past key values, necesario para la decodificación autorregresiva incremental. El proceso es reproducible mediante el directorio `tools/convert-whisper/` del repositorio SubtitleKing.

## Capacidades

- Reconocimiento automático del habla en árabe, con especial atención a variantes dialectales.
- Transcripción de audio en fragmentos de hasta 30 segundos, ventana estándar de Whisper.
- Inferencia en navegador mediante Transformers.js sobre WebGPU, sin salida de datos del dispositivo.
- Ejecución con decoder cuantizado a 4-bit para reducir huella de memoria en el cliente.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Generación de subtítulos en el navegador: el modelo se integra en Wolfcaps para transcribir vídeo en árabe dialectal sin subir el archivo a un servidor, lo que resulta adecuado para contenido sensible o para usuarios con conectividad limitada.
- Subtitulado de contenido audiovisual árabe en plataformas de vídeo: la ventana de 30 segundos de Whisper y el decoder 4-bit permiten procesar clips largos por segmentos con un consumo de memoria contenido en GPU de consumo.
- Aplicaciones web de accesibilidad: transcripción en tiempo real o diferida de grabaciones de voz en árabe dentro de una PWA, aprovechando WebGPU para evitar costes de backend.
- Herramientas de periodismo y archivo: transcripción de entrevistas o declaraciones en dialectos árabes (magrebí, levantino, egipcio, etc.) en equipos locales, sin depender de servicios en la nube.
- Educación y aprendizaje de idiomas: generación de transcripciones de material en árabe dialectal para ejercicios de comprensión auditiva, con la ventaja de que el audio no abandona el dispositivo del estudiante.
- Investigación en dialectología: obtención rápida de transcripciones preliminares de corpus orales dialectales para anotación posterior, reduciendo el trabajo manual inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,6 GB en disco; el encoder fp16 y el decoder 4-bit permiten inferencia en el rango de 1,5-2,5 GB de memoria, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, GPUs integradas recientes, Apple Silicon o GPUs discretas de gama media); para servidor, GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4 GB o más de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (vía principal documentada); al ser ONNX, también es desplegable con ONNX Runtime en otros entornos, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| subtitleking/oddadmix-whisper-turbo-ar-dialectal-onnx | no disponible (base Whisper large-v3-turbo) | ventana de audio de 30 s | árabe (dialectal) | Apache-2.0 | ONNX (fp16 + 4-bit) |
| oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2 | no disponible | ventana de audio de 30 s | árabe (dialectal) | Apache-2.0 | safetensors (checkpoint original) |
| openai/whisper-large-v3-turbo | no disponible | ventana de audio de 30 s | multilingüe | MIT (según el modelo original de OpenAI) | safetensors / ONNX |

La diferencia principal frente al checkpoint de oddadmix es el formato: esta versión está cuantizada y lista para navegador. Frente a Whisper large-v3-turbo de OpenAI, el ajuste dialectal de oddadmix debería mejorar la precisión en árabe dialectal, pero no hay benchmarks publicados que lo cuantifiquen.

## Limitaciones y advertencias

- No hay métricas publicadas de WER u otras que permitan evaluar la calidad real del ajuste dialectal.
- La cuantización 4-bit del decoder puede introducir degradación adicional respecto al checkpoint fp16 original; no se documenta su impacto.
- El modelo está orientado exclusivamente al árabe; no se garantiza un rendimiento correcto en otros idiomas.
- Ventana de audio limitada a 30 segundos por fragmento, propia de Whisper; los audios largos requieren segmentación externa.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio de baja calidad.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene citar el trabajo de oddadmix según indica la model card.
- El repositorio solo cambia el formato; cualquier problema de calidad del modelo subyacente debe reportarse al autor original.

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/oddadmix-whisper-turbo-ar-dialectal-onnx
- Checkpoint original: https://huggingface.co/oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2
- Autor original: https://huggingface.co/oddadmix
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicación Wolfcaps: https://wolfcaps.com
- Demo de ASR en árabe: https://wolfcaps.com/arabic-speech-to-text
