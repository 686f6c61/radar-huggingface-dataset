# yeshh008/yulabs-telugu-stt-v7

## Resumen
YuLabs Telugu STT v7 es un checkpoint intermedio de un ajuste fino (fine-tuning) de `openai/whisper-large-v3-turbo` orientado al reconocimiento automático del habla (ASR) en telugu (`te`). Lo publica el usuario de Hugging Face `yeshh008` bajo el paraguas del proyecto YuLabs, con licencia MIT, y su pipeline declarado es `automatic-speech-recognition`.

El modelo parte de la arquitectura Whisper large-v3-turbo de OpenAI (transformer encoder-decoder con ~809 millones de parámetros según los metadatos del Hub) y se ha reentrenado específicamente para transcripción en telugu. El autor indica que este checkpoint proviene de un proceso de entrenamiento con "soup" (fusión de pesos), "+ RESPIN" y "Numo", y remite a la versión principal `yeshh008/yulabs-telugu-stt` como el modelo recomendado para uso real (FLEURS WER 21,62; IndicVoices WER 27,91).

Su relevancia radica en que el telugu es un idioma con relativamente pocos modelos ASR abiertos de calidad, y este checkpoint ofrece una alternativa afinada sobre Whisper large-v3-turbo con métricas WER publicadas sobre FLEURS e IndicVoices, aunque debe considerarse un artefacto de entrenamiento más que una versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para transcripción multilingüe y traducción de voz. La variante "turbo" reduce el número de capas del decoder respecto a large-v3, lo que disminuye el coste de inferencia a cambio de algo de capacidad.

El ajuste fino se ha realizado sobre datos en telugu, pero la model card no detalla el número de tokens, horas de audio, composición del dataset ni si hubo etapas de RLHF o DPO; esa información se remite a la model card del modelo principal. El autor menciona que este checkpoint proviene de una fusión de pesos ("soup") combinada con etapas denominadas "+ RESPIN" y "Numo", sin más detalle técnico. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Transcripción de voz a texto en telugu (`te`) a partir de audio de hasta 30 segundos por segmento (ventana nativa de Whisper).
- Salida con marcas de tiempo y segmentación si se usa el pipeline estándar de Whisper.
- Reconocimiento de habla en dominio general, con métricas publicadas sobre FLEURS e IndicVoices.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR, no un LLM conversacional).
- No se documentan capacidades multilingües más allá del telugu, ni visión, audio generativo o modo de razonamiento.

## Casos de uso
- Transcripción de reuniones y llamadas en telugu: el modelo convierte audio en texto con marcas de tiempo, adecuado para actas automáticas o subtitulado interno.
- Subtitulado de vídeo en telugu: generación de subtítulos SRT a partir de audio de plataformas o contenido propio, aprovechando la salida segmentada de Whisper.
- Atención al cliente en telugu: transcripción de grabaciones de call center para análisis de calidad, búsqueda de palabras clave o cumplimiento normativo.
- Accesibilidad: conversión de audio en telugu a texto para personas con discapacidad auditiva o para indexación de contenido hablado.
- Investigación lingüística y ASR: evaluación comparativa de modelos ASR en telugu usando FLEURS e IndicVoices como referencia, dado que el autor publica WER en ambos conjuntos.
- Pipeline de datos para entrenamiento: generación de transcripciones pseudoetiquetadas en telugu para alimentar modelos posteriores o sistemas de búsqueda sobre audio.
- Integración en aplicaciones móviles o web de transcripción en telugu mediante el pipeline `automatic-speech-recognition` de Hugging Face Transformers.

## Benchmarks y rendimiento

| Test set | WER % (v7) | WER % (modelo principal) |
|---|---|---|
| FLEURS te test (471 clips) | 22,57 | 21,62 |
| IndicVoices te valid (500 clips) | 28,99 | 27,91 |

Los datos provienen de la model card del propio autor. El modelo principal `yeshh008/yulabs-telugu-stt` obtiene mejores resultados que este checkpoint v7 en ambos conjuntos, por lo que el autor recomienda usar aquel para producción.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos (~809 M parámetros) más overhead de activaciones y audio, en torno a 2-3 GB en total.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para uso puntual.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) y en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: Hugging Face Transformers (`pipeline("automatic-speech-recognition")`), vLLM (soporte ASR limitado), llama.cpp no aplica (no es un modelo GGUF de texto), TGI con soporte Whisper, Faster-Whisper si se convierte a su formato, y servidores propios con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-v7 | ~809 M | 30 s/segmento | telugu | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt (principal) | ~809 M | 30 s/segmento | telugu | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s/segmento | multilingüe | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s/segmento | multilingüe | MIT | Hugging Face |

El modelo principal de YuLabs es la alternativa más directa y con mejores métricas publicadas. Whisper large-v3-turbo es el modelo base sin ajuste específico en telugu; Whisper large-v3 es más grande y multilingüe, pero con mayor coste de inferencia.

## Limitaciones y advertencias
- Es un checkpoint intermedio de entrenamiento, no la versión final; el autor recomienda explícitamente usar `yeshh008/yulabs-telugu-stt` para producción.
- Solo cubre telugu (`te`); no está pensado para otros idiomas y su rendimiento fuera de telugu no está documentado.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio musical; conviene aplicar detección de voz (VAD) antes de transcribir.
- La ventana de audio nativa es de 30 segundos por segmento; audios más largos requieren segmentación previa.
- No se documentan sesgos específicos del dataset de entrenamiento ni composición del mismo.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base (Whisper large-v3-turbo, MIT) y de los datasets empleados en el ajuste, no detallados aquí.
- No hay información sobre cuantizaciones oficiales ni sobre latencia medida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v7
- Modelo principal recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
