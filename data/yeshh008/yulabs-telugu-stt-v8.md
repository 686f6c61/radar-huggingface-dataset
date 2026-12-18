# yeshh008/yulabs-telugu-stt-v8

## Resumen

YuLabs Telugu STT v8 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo Whisper large-v3-turbo de OpenAI, especializado en reconocimiento automático del habla (ASR) en télugu. Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, y su propósito es transcribir audio en télugu con un modelo derivado de la arquitectura encoder-decoder transformer de Whisper, adaptada específicamente a este idioma dravídico.

El modelo cuenta con 808.878.080 parámetros y un repositorio de 3,2 GB en formato safetensors. La model card indica explícitamente que se trata de un checkpoint intermedio y recomienda usar la versión principal `yeshh008/yulabs-telugu-stt` para producción, que obtiene mejores resultados (WER 21,62 en FLEURS y 27,91 en IndicVoices). Este v8 reporta WER de 23,11 en FLEURS te y 28,59 en IndicVoices te.

Su relevancia radica en que el télugu es un idioma con recursos limitados en herramientas ASR de código abierto; un ajuste fino de Whisper large-v3-turbo con licencia MIT ofrece una alternativa desplegable localmente para transcripción en este idioma sin depender de APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), base large-v3-turbo de OpenAI |
| Parametros totales | 808.878.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | Télugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un modelo de reconocimiento de voz de OpenAI con arquitectura encoder-decoder transformer. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel y genera tokens de texto de forma autorregresiva. La variante turbo reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo calidad cercana.

El autor indica que v8 es un checkpoint intermedio del entrenamiento de YuLabs Telugu STT, "desde v7; misma mezcla" (misma composición de datos de entrenamiento). No se detalla en la model card el número de tokens de audio, la composición exacta del dataset, ni si se emplearon técnicas como RLHF o DPO (no aplicables habitualmente a ASR). Los detalles completos de entrenamiento se remiten a la model card del modelo principal `yeshh008/yulabs-telugu-stt`.

## Capacidades

- Reconocimiento automático del habla (ASR) en télugu: transcripción de audio a texto.
- Procesamiento de audio en ventanas de 30 segundos, característica estándar de Whisper.
- Salida de texto en télugu con soporte de puntuación y mayúsculas según el formato de Whisper.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al télugu según los metadatos (`language: [te]`).

## Casos de uso

- Transcripción de reuniones y llamadas en télugu: el modelo convierte grabaciones de audio en texto para actas o subtítulos, aprovechando la ventana de 30 s de Whisper para segmentar audio largo en bloques.
- Subtitulado de vídeo en télugu: generación de subtítulos automáticos para contenido en plataformas educativas o medios regionales, con la ventaja de ejecutarse localmente sin coste por minuto.
- Atención al cliente en télugu: transcripción de llamadas de soporte para su posterior análisis, búsqueda o archivado en sistemas CRM.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenido hablado en télugu.
- Archivado y búsqueda de audio: indexación de grabaciones (entrevistas, podcasts, sesiones clínicas) para hacerlas consultables por texto.
- Evaluación comparativa de ASR: uso como checkpoint de referencia intermedio para medir la evolución del entrenamiento frente a v7 y al modelo principal en FLEURS e IndicVoices.
- Investigación en idiomas de bajos recursos: base para experimentos de ajuste fino adicional o destilación en télugu.

## Benchmarks y rendimiento

Datos reportados en la model card del checkpoint v8:

| Conjunto de prueba | WER % |
|---|---|
| FLEURS te test (471 clips) | 23,11 |
| IndicVoices te valid (500 clips) | 28,59 |

Referencia del modelo principal `yeshh008/yulabs-telugu-stt` citada por el autor: FLEURS WER 21,62 e IndicVoices WER 27,91. No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,6-2 GB para los pesos (808 M parámetros) más overhead de activaciones y buffers de audio; en la práctica, entre 2 y 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. En CPU es viable con latencia mayor.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), faster-whisper (si se convierte a CTranslate2), Whisper.cpp (requiere conversión a GGML), vLLM no aplica de forma estándar a ASR Whisper.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER télugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v8 (este) | 808,9 M | 30 s | 23,11 (FLEURS) / 28,59 (IndicVoices) | MIT | Hugging Face |
| YuLabs Telugu STT (principal) | No disponible | 30 s | 21,62 (FLEURS) / 27,91 (IndicVoices) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808,9 M | 30 s | No disponible en la información | MIT | Hugging Face |

No se dispone de datos de otros modelos ASR específicos para télugu en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el propio autor recomienda usar `yeshh008/yulabs-telugu-stt` para producción, ya que obtiene mejor WER.
- Entrenado exclusivamente para télugu; no debe esperarse buen rendimiento en otros idiomas.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio ruidoso: puede generar texto inventado o repetido.
- La ventana de audio de 30 s obliga a segmentar audios largos; errores en la segmentación pueden degradar la transcripción.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base Whisper large-v3-turbo (MIT) y las condiciones de los datasets de entrenamiento no detallados.
- Sin cuantizaciones oficiales publicadas (GGUF, ONNX); el despliegue en entornos ligeros requiere conversión manual.
- Sin métricas de latencia, throughput ni evaluación en dominios específicos (médico, legal, ruido de fondo) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v8
- Modelo principal recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
