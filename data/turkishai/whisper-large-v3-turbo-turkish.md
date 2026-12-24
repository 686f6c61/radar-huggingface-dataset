# turkishai/whisper-large-v3-turbo-turkish

## Resumen

Whisper Large v3 Turbo TR es un ajuste fino del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, especializado en transcripción de turco. Lo desarrolla el autor independiente Selim Çavaş y lo distribuye el espejo comunitario turkishai en Hugging Face, que solo añade atribución y licencia sin modificar los pesos. Resuelve el problema de la transcripción precisa de audio en turco, un idioma con menos recursos que el inglés en los modelos ASR generalistas.

El modelo parte de la arquitectura encoder-decoder de Whisper en su variante turbo, con 808,9 millones de parámetros y una ventana de audio de 30 segundos por fragmento procesable en modo chunking. Se ha ajustado sobre el 25 % del subconjunto turco del dataset Common Voice 17.0, con 4000 pasos de entrenamiento y una tasa de palabras erróneas (WER) declarada de 18,92 en la partición de test.

Su relevancia es práctica: ofrece una alternativa ligera y con licencia MIT frente a modelos ASR multilingües de mayor tamaño y menor especialización en turco. Resulta útil para subtitulado automático, comandos de voz y transcripción de reuniones, y puede desplegarse en GPU de consumo gracias a su reducido tamaño de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) variante turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 30 segundos de audio por fragmento; soporte de chunking para audios largos |
| Tipos de cuantizacion | no disponible en la documentación; pesos exportables a cuantizaciones estándar compatibles con whisper |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estándar de Whisper en su versión turbo: encoder de audio y decoder de texto basados en transformadores, con 808,9 millones de parámetros totales. Esta variante turbo reduce el número de capas del decoder respecto a whisper-large-v3 para bajar el coste de inferencia manteniendo calidad cercana en tareas de transcripción. No emplea arquitecturas MoE ni SSM.

El ajuste fino se realizó sobre el subconjunto de turco del dataset Common Voice 17.0, utilizando solo un 25 % de los datos disponibles por limitaciones de GPU en Colab. Los hiperparámetros declarados son: tasa de aprendizaje de 1e-05 con scheduler lineal y 500 pasos de calentamiento, batch de entrenamiento de 16, batch de evaluación de 8, optimizador Adam (beta 0,9/0,999, epsilon 1e-08), seed 42 y precisión mixta nativa AMP. Se entrenó durante 4000 pasos, con una pérdida de validación final de 0,3123 y un WER de 18,9229 en la partición de test.

No se documenta el uso de técnicas de refuerzo como RLHF o DPO, ni el número total de tokens de audio procesados en el entrenamiento.

## Capacidades

- Reconocimiento automático de voz (ASR) para turco con salida de texto.
- Transcripción de audio con marcas de tiempo mediante `return_timestamps=True`.
- Procesamiento de audios largos mediante chunking de fragmentos de 30 segundos y batching (batch de 16 en el ejemplo oficial).
- Compatibilidad directa con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Inferencia en GPU (fp16) o CPU (fp32) sin cambios de código.
- No se declaran capacidades de traducción, respuesta a instrucciones, tool calling ni agentes.

## Casos de uso

- Subtitulado automático de vídeos en turco: el modelo puede generar transcripciones con timestamps usando la opción `return_timestamps=True` del pipeline, integrándolo en un flujo post-procesado que exporta a SRT.
- Transcripción de reuniones y llamadas: con chunking de 30 segundos y batching se puede procesar audio de larga duración en lotes, reduciendo coste en GPU de gama media.
- Comandos de voz en aplicaciones locales: el tamaño contenido (808,9 millones de parámetros) permite ejecutar el modelo en un portátil con GPU de consumo para reconocer comandos cortos en turco.
- Archivado y búsqueda de contenido oral: transcripción por lotes de podcasts o grabaciones para indexarlas en motores de búsqueda de texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido sanitario, legal o educativo en turco.
- Evaluación de sistemas ASR: servir como modelo base de referencia en experimentos de investigación sobre reconocimiento del habla en turco.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Config / split | Metrica | Valor |
|---|---|---|---|---|
| Automatic Speech Recognition | Common Voice 17.0 | tr / test | WER | 18,9229 |
| Evaluacion (model card) | Common Voice 17.0 | eval | Loss | 0,3123 |

Evolución reportada durante el entrenamiento (WER de validación):

| Epoch | Step | Validation Loss | WER |
|---|---|---|---|
| 1,6 | 1000 | 0,3187 | 24,4415 |
| 3,2 | 2000 | 0,3123 | 20,9720 |
| 4,8 | 3000 | 0,3010 | 19,6183 |
| 6,4 | 4000 | 0,3123 | 18,9229 |

No se publican otros benchmarks como MMLU o HumanEval (no aplicables a un modelo ASR). Para wisper-large-v3-turbo de base no se proporcionan números en la información disponible.

## Requisitos de hardware

- Pesos en safetensors de aproximados 3,2 GB en fp32; con fp16 el modelo ocupa alrededor de 1,6 GB en VRAM, más los tensores de activaciones.
- GPU recomendadas para producción: NVIDIA A100, H100 o L40S para alto throughput; GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080 son suficientes para inferencia en fp16.
- También puede ejecutarse en GPUs de gama media como RTX 3060 (12 GB) o en CPU, aunque con mayor latencia en CPU.
- Opciones de despliegue: pipeline de `transformers` (como en el ejemplo oficial), además de frameworks ASR compatibles con pesos Whisper como faster-whisper, whisper.cpp o servidores de inferencia basados en TGI. No se proporcionan configuraciones específicas en la documentación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El uso de batching (batch_size=16) y chunking de 30 segundos sugiere que está pensado para procesar múltiples fragmentos en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Idiomas | Rendimiento declarado |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-turkish (este) | 808,9 M | 30 s por fragmento (chunking) | MIT | Turco | WER 18,92 en Common Voice 17.0 (test) |
| openai/whisper-large-v3-turbo | no disponible en la ficha | no disponible en la ficha | MIT (según el modelo base) | Multilingüe (Whisper) | no disponible en la información |
| openai/whisper-large-v3 | no disponible en la ficha | no disponible en la ficha | MIT (según el modelo base) | Multilingüe (Whisper) | no disponible en la información |

No se dispone de datos de comparación con otros ajustes finos específicos de turco en la información proporcionada; las cifras de los modelos base de OpenAI no se incluyen en la ficha y no deben asumirse.

## Limitaciones y advertencias

- Entrenado solo con el 25 % de los datos turcos de Common Voice 17.0, por lo que el rendimiento podría mejorar con un ajuste completo.
- WER de 18,92 en test: sigue siendo elevado para producción en dominios con ruido, acentos o jerga específica; conviene evaluar en el dominio real antes de desplegar.
- Solo soporta turco; las transcripciones en otros idiomas no son fiables.
- Sesgo de dominio: entrenado con Common Voice, que tiene una composición concreta de hablantes y condiciones de grabación; puede degradarse con audio de telefonía, música o reuniones multiturno.
- Riesgo de alucinación típico de Whisper en silencios o segmentos ambiguos, que puede generar texto inventado.
- La licencia MIT permite uso comercial, pero exige mantener aviso de copyright y de licencia; el espejo comunitario indica que se deben citar a los autores originales.
- La model card no documenta cuantizaciones oficiales ni benchmarks adicionales; los resultados proceden de una model card generada automáticamente por Trainer y no cuentan con verificación externa (`verified: false` en los resultados).
- El espejo turkishai no incluyó `training_args.bin` ni el log de entrenamiento; los pesos están en safetensors sin modificaciones.

## Enlaces

- Repositorio del espejo: https://huggingface.co/turkishai/whisper-large-v3-turbo-turkish
- Repositorio original: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish
- Revisión original referenciada: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish/tree/e914cebbaa5f7eefd2b77c2441f2d9a5e30e0286
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia MIT: https://opensource.org/license/mit
