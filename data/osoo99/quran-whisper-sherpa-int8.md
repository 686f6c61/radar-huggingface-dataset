# Osoo99/quran-whisper-sherpa-int8

## Resumen

quran-whisper-sherpa-int8 es una conversión al formato sherpa-onnx, con cuantización int8, del modelo tarteel-ai/whisper-base-ar-quran, un Whisper base ajustado por Tarteel AI para el reconocimiento de recitación coránica en árabe. El autor de la conversión es Osoo99 y el artefacto está pensado para inferencia en dispositivo (on-device), sin dependencia de frameworks de deep learning pesados más allá del runtime sherpa-onnx.

El modelo resuelve el problema del reconocimiento automático de voz (ASR) especializado en recitación del Corán, un dominio con particularidades fonéticas y de tajwid que los modelos ASR genéricos no cubren bien. Al estar cuantizado a int8 y empaquetado en dos grafos ONNX (encoder y decoder) más un fichero de tokens, puede ejecutarse en entornos con recursos limitados, incluidos dispositivos móviles y sistemas embebidos.

La relevancia actual del artefacto es práctica: permite integrar ASR coránico en aplicaciones como Tasmee (que lo usa según la model card) con un consumo de memoria reducido y sin necesidad de GPU. La ventana máxima de audio por llamada es de 30 segundos, heredada de la arquitectura Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), exportado a ONNX |
| Parametros totales | no disponible (el modelo base Whisper base tiene ~74 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por llamada de reconocimiento |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | arabe (recitacion coranica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (custom-encoder.int8.onnx, custom-decoder.int8.onnx, custom-tokens.txt) |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper base, es decir, un transformer encoder-decoder con atención completa, ajustado por Tarteel AI sobre audio de recitación coránica. La conversión realizada por Osoo99 no reentrena el modelo: exporta el encoder y el decoder a grafos ONNX independientes y aplica cuantización int8 para reducir el tamaño y acelerar la inferencia en CPU. El repositorio ocupa 2,3 GB, un tamaño que probablemente incluye los pesos en otros formatos además de los ONNX int8.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá de la cuantización y el empaquetado para sherpa-onnx. La model card indica que la transcripción de audio murattal de Minshawi (por ejemplo, Al-Fatiha) se verificó correctamente.

## Capacidades

- Reconocimiento automático de voz en árabe, especializado en recitación del Corán.
- Transcripción de audio de hasta 30 segundos por llamada (ventana de Whisper).
- Ejecución on-device mediante el runtime sherpa-onnx, sin GPU.
- Inferencia con pesos int8, orientada a dispositivos con memoria limitada.
- Integración en aplicaciones móviles (la model card menciona su uso en la app Tasmee).
- No se documentan capacidades de traducción, diarización, timestamps por palabra ni tool calling.

## Casos de uso

- Aplicaciones de recitación coránica: la app puede transcribir la recitación del usuario y compararla con el texto esperado para dar retroalimentación, usando el modelo directamente en el dispositivo.
- Verificación de memorización (hifz): el modelo transcribe fragmentos de hasta 30 segundos para comprobar si la recitación coincide con el pasaje memorizado.
- Búsqueda de versículos por audio: el usuario recita un fragmento y la transcripción se usa para localizar la aleya correspondiente en una base de datos textual.
- Aprendizaje de tajwid asistido: la transcripción permite detectar errores de pronunciación en sesiones de práctica, siempre que se combine con una capa de comparación fonética.
- Aplicaciones sin conectividad: al ejecutarse con sherpa-onnx en CPU, puede desplegarse en móviles y dispositivos embebidos donde no hay acceso a la nube.
- Transcripción de archivos de audio de recitadores: procesar grabaciones de murattal por segmentos de 30 segundos para generar texto alineado con el audio.
- Sistemas de subtitulado en directo para emisiones de recitación: con la latencia propia de un modelo base en CPU, adecuado para escenarios no críticos en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una verificación cualitativa: transcribe correctamente audio murattal de Minshawi (por ejemplo, Al-Fatiha).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU mediante sherpa-onnx.
- GPU recomendadas: no disponibles; no se documenta soporte GPU en la model card.
- Cabe en GPU de consumo: no aplica en la configuración documentada; el despliegue previsto es en CPU.
- Opciones de despliegue: sherpa-onnx (runtime nativo), con los ficheros custom-encoder.int8.onnx, custom-decoder.int8.onnx y custom-tokens.txt.
- Latencia y throughput: no disponibles. La ventana de 30 segundos por llamada condiciona el procesamiento por segmentos.
- Memoria en dispositivo: no disponible; el tamaño del repositorio (2,3 GB) no refleja necesariamente el de los pesos int8 en ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Osoo99/quran-whisper-sherpa-int8 | no disponible (base Whisper base) | 30 s de audio | Apache 2.0 | ONNX int8 | Conversión on-device para sherpa-onnx |
| tarteel-ai/whisper-base-ar-quran | no disponible (Whisper base) | 30 s de audio | no disponible en la informacion | safetensors/PyTorch (no confirmado) | Modelo original del que deriva esta conversión |
| Whisper base (OpenAI) | ~74 M | 30 s de audio | MIT (según el modelo original) | PyTorch, ONNX, GGUF | ASR multilingüe genérico, sin especialización coránica |

La comparación se limita a estos tres modelos porque la información disponible no permite contrastar con otros ASR especializados en árabe coránico. Los datos de parámetros y licencia de los modelos comparados no están confirmados en la información proporcionada.

## Limitaciones y advertencias

- Ventana máxima de 30 segundos por llamada: audios más largos deben segmentarse.
- Especialización estrecha: está entrenado para recitación coránica en árabe; su rendimiento en árabe conversacional u otros idiomas no está documentado.
- No se documentan sesgos ni evaluación de robustez ante ruido, acentos o micrófonos de baja calidad.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en pasajes con ruido o recitación atípica.
- La cuantización int8 puede degradar ligeramente la precisión respecto al modelo original en PyTorch; no se aportan métricas comparativas.
- Licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base tarteel-ai/whisper-base-ar-quran, lo que conviene verificar antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación externa.
- No hay información sobre el proceso de conversión ni sobre pruebas más allá de un ejemplo cualitativo.

## Enlaces

- [Hugging Face: Osoo99/quran-whisper-sherpa-int8](https://huggingface.co/Osoo99/quran-whisper-sherpa-int8)
- [Modelo base: tarteel-ai/whisper-base-ar-quran](https://huggingface.co/tarteel-ai/whisper-base-ar-quran)
