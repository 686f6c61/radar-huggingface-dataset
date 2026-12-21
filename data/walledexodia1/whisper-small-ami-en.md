# WalledExodia1/whisper-small-ami-en

## Resumen

`whisper-small-ami-en` es un ajuste fino (fine-tuning) de `openai/whisper-small` desarrollado por el usuario WalledExodia1 y publicado en Hugging Face. El modelo está especializado en reconocimiento automático del habla (ASR) sobre grabaciones de reuniones en inglés, concretamente entrenado con el corpus AMI (Augmented Multi-party Interaction) en su variante de micrófonos de diadema individuales (IHM, individual headset microphones). Resuelve el problema de la transcripción de audio de reuniones reales, donde el habla espontánea, las muletillas y los solapamientos degradan notablemente el rendimiento de los modelos genéricos.

El modelo parte de la arquitectura Whisper small de OpenAI, con 241.734.912 parámetros y una ventana de contexto de audio de 30 segundos por segmento. El ajuste se realizó sobre 108.498 segmentos del split de entrenamiento de AMI, con 6.782 pasos, batch efectivo de 16 y una única época. La relevancia práctica es directa: reduce el WER en AMI IHM del 19,7 % del modelo base al 10,1 %, casi a la mitad, lo que lo convierte en una opción útil para pipelines de transcripción de reuniones en inglés.

La ficha describe un modelo pequeño, de licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 1,5 GB, pensado para despliegue en hardware modesto y para tareas de transcripción especializada en dominios de reuniones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estándar de Whisper) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-small`, un transformer encoder-decoder con 241.734.912 parámetros. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas Mel y genera texto de forma autorregresiva. El ajuste se realizó sobre el corpus AMI (edinburghcstr/ami) en su split de entrenamiento, con 108.498 segmentos de audio correspondientes a micrófonos de diadema individuales (IHM).

El entrenamiento se ejecutó durante 6.782 pasos con un batch efectivo de 16, 1,00 épocas y una tasa de aprendizaje de 1e-05 con decaimiento lineal y 500 pasos de warm-up. Se activó fp16, no se usó gradient checkpointing y se aplicó SpecAugment con probabilidad de time-mask de 0,05. El mejor checkpoint se seleccionó por WER sobre un subconjunto fijo de validación de 2.000 segmentos, alcanzando un 11,1 % en el paso 5.500, frente al 24,5 % del modelo base en zero-shot sobre el mismo subconjunto. Las transcripciones de entrenamiento están en minúsculas salvo la letra *I* y las letras deletreadas, conservan muletillas (uh, um, mm-hmm) y no añaden puntuación.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de reuniones.
- Transcripción de habla espontánea con muletillas y sin puntuación añadida, fiel al formato del corpus AMI.
- Procesamiento de audio en ventanas de 30 segundos por segmento.
- Integración con el pipeline `automatic-speech-recognition` de Transformers.
- Soporte de decodificación greedy y de pipelines de audio largo (long-form) mediante segmentación externa, como el pipeline WhisperX usado en las evaluaciones del autor.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones corporativas en inglés: el modelo está ajustado específicamente sobre el corpus AMI de reuniones, por lo que transcribe habla espontánea con muletillas y solapamientos con un WER del 10,1 % en IHM, muy por debajo del 19,7 % del modelo base.
- Generación de actas y notas de reunión: al integrarse en un pipeline de segmentación de audio largo (por ejemplo WhisperX), permite obtener transcripciones completas de reuniones de 16 grabaciones completas con un WER del 25,7 % en la evaluación long-form del autor.
- Subtitulado y accesibilidad de grabaciones de reuniones: el modelo produce texto en inglés listo para revisión humana, con menor tasa de error que el modelo base en audio de micrófono cercano.
- Análisis de conversaciones para investigación: al estar entrenado sobre AMI, es adecuado para proyectos que analicen dinámicas de reunión, turnos de palabra o calidad de transcripción en corpus académicos.
- Pipelines de ASR en producción con hardware limitado: con 241 millones de parámetros y pesos safetensors de 1,5 GB, puede desplegarse en GPU de consumo y servir como componente de transcripción en herramientas internas.
- Evaluación comparativa de fine-tunings: sirve como referencia reproducible para medir el impacto del ajuste sobre AMI frente a `openai/whisper-small`, dado que el autor publica los registros de ejecución de cada evaluación.

## Benchmarks y rendimiento

Resultados de WER (%) con normalización inglesa de Whisper, según la model card:

| Evaluación | openai/whisper-small | this model |
|---|---:|---:|
| AMI IHM test segments (greedy) | 19,7 | 10,1 |
| AMI SDM test segments (greedy) | 41,8 | 34,8 |
| AMI 16 full test meetings, pipeline WhisperX | 28,1 | 25,7 |

El mejor checkpoint en validación (2.000 segmentos) alcanzó un WER del 11,1 % en el paso 5.500, frente al 24,5 % del modelo base en zero-shot sobre el mismo subconjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 241 millones de parámetros, el modelo es pequeño y cabe holgadamente en GPU de consumo, pero no se publican cifras concretas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño del modelo (241M parámetros, repo de 1,5 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers (documentado en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER AMI IHM test | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| WalledExodia1/whisper-small-ami-en | 241.734.912 | 30 s de audio por segmento | 10,1 % | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 30 s de audio por segmento | 19,7 % | apache-2.0 | Hugging Face |
| openai/whisper-medium | no disponible en la información proporcionada | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa directa disponible es con el modelo base `openai/whisper-small`, del que hereda arquitectura y tamaño. No se proporcionan datos de otros modelos ajustados sobre AMI ni de variantes de mayor tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al estar entrenado solo con el corpus AMI, el modelo puede degradarse fuera del dominio de reuniones y de micrófonos de diadema.
- Riesgo de alucinación: no se documenta explícitamente, pero es un riesgo conocido en modelos Whisper en segmentos de silencio o audio ruidoso.
- Limitaciones de contexto o idioma: solo soporta inglés (`en`) y procesa audio en ventanas de 30 segundos; para reuniones largas requiere segmentación externa, como el pipeline WhisperX empleado en las evaluaciones.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft.
- Caveats para producción: las transcripciones de entrenamiento están en minúsculas salvo *I* y letras deletreadas, conservan muletillas y no incluyen puntuación, por lo que la salida no tendrá formato de texto natural; el rendimiento en micrófono de sala (SDM, 34,8 % WER) es notablemente peor que en micrófono de diadema (IHM, 10,1 % WER); el modelo tiene 0 descargas y 1 like en el Hub, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/WalledExodia1/whisper-small-ami-en
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
