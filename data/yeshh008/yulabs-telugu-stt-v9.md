# yeshh008/yulabs-telugu-stt-v9

## Resumen

YuLabs Telugu STT v9 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo Whisper large-v3-turbo de OpenAI, especializado en reconocimiento automático del habla (ASR) en telugu (código de idioma `te`). Lo publica el usuario yeshh008 bajo la marca YuLabs y se distribuye con licencia MIT en formato safetensors.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, con 808,8 millones de parámetros, y se ha entrenado sobre una mezcla de datos de habla en telugu que el autor describe como idéntica a la empleada en la versión v8. El propio autor indica que este checkpoint no es la versión final recomendada: remite a `yeshh008/yulabs-telugu-stt` como el modelo principal, que obtiene un WER de 21,62 en FLEURS y 27,91 en IndicVoices.

Su relevancia radica en que el telugu es un idioma con relativamente pocos modelos ASR ajustados y publicados abiertamente; un fine-tuning de Whisper large-v3-turbo con licencia MIT y métricas publicadas sobre FLEURS e IndicVoices resulta útil para desarrolladores que necesiten transcripción en telugu sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder de audio y un decoder de texto de tipo transformer, con 808,8 millones de parámetros (frente a los 1.550 millones de large-v3 completo, ya que la variante turbo reduce el número de capas del decoder). El pipeline declarado en el Hub es `automatic-speech-recognition` y el modelo base es `openai/whisper-large-v3-turbo`.

El entrenamiento consiste en un fine-tuning sobre datos de habla en telugu. La model card indica que v9 es un checkpoint intermedio y que emplea la misma mezcla de datos que v8. No se proporcionan en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste fino del modelo base.

## Capacidades

- Reconocimiento automático del habla en telugu a partir de audio.
- Transcripción de clips de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audio más largo mediante la lógica estándar de Whisper.
- Salida de texto en telugu, potencialmente con marcas de tiempo según la configuración de generación de Whisper.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio de entrada.
- No se documenta thinking mode ni otras capacidades especiales.
- Capacidad multilingüe: limitada al telugu según la etiqueta de idioma declarada (`te`).

## Casos de uso

- Transcripción de reuniones y llamadas en telugu: el modelo puede procesar audio dividido en segmentos de 30 segundos y concatenar las transcripciones, aprovechando el ajuste específico al idioma para reducir errores frente al Whisper base.
- Subtitulado de vídeo en telugu: generación de subtítulos automáticos para contenido audiovisual, con marcas de tiempo si se habilita la salida correspondiente de Whisper.
- Atención al cliente en telugu: transcripción de grabaciones de llamadas para análisis de calidad, búsqueda de texto o alimentación de sistemas de análisis posteriores.
- Documentación clínica o legal dictada en telugu: conversión de notas de voz a texto para revisión humana, con la advertencia de que el WER de alrededor del 23-28 % exige revisión.
- Investigación lingüística y creación de corpus: generación de transcripciones para estudios de habla telugu o para construir datasets etiquetados.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de audio en telugu para personas con discapacidad auditiva, desplegando el modelo con frameworks de inferencia de Whisper.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % |
|---|---|
| FLEURS te test (471 clips) | 22,99 |
| IndicVoices te valid (500 clips) | 28,15 |

El autor indica que el modelo principal `yeshh008/yulabs-telugu-stt` obtiene 21,62 en FLEURS y 27,91 en IndicVoices, por lo que v9 queda ligeramente por detrás en ambos conjuntos. No se han publicado en la información disponible comparativas con otros modelos ASR en telugu.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos, más memoria para activaciones y buffers de audio; en la práctica, alrededor de 2-3 GB.
- En cuantización de 8 bits o 4 bits la huella puede reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3050, RTX 3060, RTX 4060 y superiores; también A100, H100 o L4 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers de Hugging Face, faster-whisper, whisper.cpp, vLLM (con soporte de Whisper) y servidores compatibles con la API de OpenAI para Whisper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en telugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v9 | 808,8 M | 30 s por ventana | WER 22,99 (FLEURS), 28,15 (IndicVoices) | MIT | Hugging Face |
| YuLabs Telugu STT (principal) | no disponible | 30 s por ventana | WER 21,62 (FLEURS), 27,91 (IndicVoices) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M aprox. | 30 s por ventana | no disponible en la informacion | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | no disponible en la informacion | MIT | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor recomienda explícitamente usar `yeshh008/yulabs-telugu-stt` para producción.
- El WER en torno al 23-28 % implica un volumen considerable de errores; no es adecuado para transcripción sin revisión humana en contextos críticos.
- El modelo está ajustado únicamente al telugu; su rendimiento en otros idiomas no está documentado y probablemente sea degradado respecto al Whisper base.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o audio ruidoso.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del modelo base y los del dataset de ajuste, cuya composición no se detalla.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del modelo base de OpenAI.
- No se documentan requisitos de hardware ni latencias medidas, por lo que el rendimiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v9
- Modelo principal recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
