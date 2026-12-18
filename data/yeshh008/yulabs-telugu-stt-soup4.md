# yeshh008/yulabs-telugu-stt-soup4

## Resumen

YuLabs Telugu STT soup4 es un checkpoint intermedio de un ajuste fino de Whisper large-v3-turbo para reconocimiento automático del habla (ASR) en télugu. Lo publica el usuario yeshh008 dentro del proyecto YuLabs y se distribuye con licencia MIT. El modelo deriva de `openai/whisper-large-v3-turbo`, la variante destilada de Whisper large-v3 que reduce los decodificadores de 32 a 4 capas para acelerar la inferencia manteniendo una calidad cercana al modelo completo.

El checkpoint "soup4" es una media de pesos entre el modelo final y la versión v14, por lo que no es el modelo recomendado para producción: el propio autor remite a `yeshh008/yulabs-telugu-stt` como la versión final (FLEURS WER 21,62; IndicVoices WER 27,91). Aun así, resulta relevante como referencia de una línea de trabajo abierta para ASR en una lengua de bajos recursos como el télugu, con métricas publicadas sobre dos conjuntos de evaluación.

El repositorio ocupa 3,2 GB y contiene pesos en formato safetensors con 808.878.080 parámetros, coherente con la arquitectura de Whisper large-v3-turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con encoder convolucional y decodificador autorregresivo), variante large-v3-turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; la cuantizacion depende del runtime) |
| Idiomas soportados | télugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. La variante turbo reduce el número de capas del decodificador respecto a large-v3, lo que disminuye el coste de inferencia con una pérdida de calidad pequeña. El checkpoint tiene 808,9 millones de parámetros, en línea con esa configuración.

El ajuste fino se ha realizado sobre télugu y el checkpoint soup4 es una media de pesos (*weight soup*) entre el modelo final y la versión v14. La model card no detalla el número de tokens de audio, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de optimización como RLHF o DPO; remite a la model card del modelo principal para esos detalles. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino.

## Capacidades

- Transcripción de voz a texto en télugu (pipeline `automatic-speech-recognition`).
- Reconocimiento de habla sobre clips de hasta 30 segundos por ventana, con posibilidad de segmentación para audios más largos según el runtime.
- Salida de texto con marcas de tiempo si el runtime lo habilita (capacidad heredada de Whisper, no confirmada en la model card).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del télugu; el modelo está etiquetado únicamente con `te`.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en télugu: el modelo convierte grabaciones en texto para actas o búsqueda posterior, aprovechando que Whisper maneja ventanas de 30 segundos y puede encadenarse con un segmentador (por ejemplo, VAD) para audios largos.
- Subtitulado de vídeo en télugu: generación de subtítulos automáticos para contenido educativo o divulgativo, con revisión humana posterior dado el WER de alrededor del 22-28 %.
- Atención al cliente en télugu: transcripción de llamadas o mensajes de voz para clasificación y enrutado en un centro de contacto, siempre que se acepte el nivel de error del checkpoint.
- Accesibilidad: conversión de notas de voz a texto para personas con discapacidad auditiva o para indexar contenido hablado.
- Generación de corpus para entrenamiento: transcripción masiva de audio en télugu para construir datasets de texto o para alimentar pipelines de etiquetado.
- Investigación en ASR de bajos recursos: punto de partida o referencia para comparar técnicas de ajuste fino en una lengua con pocos datos, dado que el autor publica métricas en FLEURS e IndicVoices.
- Evaluación comparativa de checkpoints: al ser un checkpoint intermedio con métricas propias, sirve para estudiar el efecto de la media de pesos frente al modelo final.

## Benchmarks y rendimiento

| Conjunto de evaluacion | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 22,19 |
| IndicVoices te valid (500 clips) | 27,81 |

Como referencia, el modelo final `yeshh008/yulabs-telugu-stt` reporta FLEURS WER 21,62 e IndicVoices WER 27,91. No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB solo para pesos, más overhead de activaciones y buffers de audio; en la práctica, entre 2 y 3 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y de sobra para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con cuantización, aunque con mayor latencia.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper, WhisperX, vLLM (soporte de Whisper), llama.cpp no aplica directamente al ser un modelo de audio, y servidores compatibles con la API de Whisper.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del runtime, la GPU y la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT soup4 | 808,9 M | ventanas de 30 s | FLEURS WER 22,19; IndicVoices WER 27,81 | MIT | Hugging Face |
| YuLabs Telugu STT (final) | no disponible en la ficha | ventanas de 30 s | FLEURS WER 21,62; IndicVoices WER 27,91 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | ventanas de 30 s | no disponible en la informacion proporcionada para télugu | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M (aprox.) | ventanas de 30 s | no disponible en la informacion proporcionada para télugu | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en télugu dentro de la información proporcionada, por lo que la comparación cuantitativa se limita a los dos checkpoints de YuLabs.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor recomienda explícitamente usar `yeshh008/yulabs-telugu-stt` para el mejor rendimiento.
- El WER en torno al 22-28 % implica errores frecuentes de transcripción; no es adecuado para usos donde la exactitud literal sea crítica sin revisión humana.
- El modelo está ajustado solo para télugu; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio ruidoso; conviene aplicar detección de voz y filtros de salida.
- Sesgos: no se documentan sesgos específicos, pero el ajuste fino sobre un dataset limitado puede reflejar la distribución de ese corpus (acentos, géneros, dominios).
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución y revisar la licencia del modelo base.
- No se documentan detalles del dataset de entrenamiento en esta model card, lo que dificulta evaluar la cobertura de dominios y acentos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-soup4
- Modelo final recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
