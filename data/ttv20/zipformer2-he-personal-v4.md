# ttv20/zipformer2-he-personal-v4

## Resumen

ttv20/zipformer2-he-personal-v4 es un modelo de reconocimiento automático del habla (ASR) en hebreo con soporte de términos técnicos en inglés, desarrollado por el usuario ttv20 como un ajuste fino personal sobre ivrit-ai/zipformer2-66m-streaming-he (a su vez derivado del Zipformer2 de Yakov Kolani). El modelo está pensado para dictado local en CPU: se distribuye como transductores ONNX cuantizados a INT8 para sherpa-onnx, con variantes offline y streaming (wise90-offline y wise90-c64). El repositorio ocupa 0,2 GB.

La relevancia de este modelo es doble. Por un lado, demuestra un flujo de trabajo de ajuste fino personal con datos propios (unas 80 horas de mensajes de voz y llamadas) usando transcripciones generadas por modelos de lenguaje grandes como profesores, sin acceso a logits del profesor. Por otro, ofrece un ASR hebreo-inglés ligero y desplegable en CPU con WER en torno al 10 % en dictado hebreo puro corregido manualmente, lo que lo hace útil para aplicaciones de dictado y transcripción de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transductor ASR streaming), exportado a ONNX |
| Parámetros totales | 66M (según el modelo base ivrit-ai/zipformer2-66m-streaming-he) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; audio mono a 16 kHz, clips recomendados de hasta 30 s en el flujo de entrenamiento; streaming en bloques de 100 ms con 1,6 s de silencio de cierre |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | hebreo (he) e inglés (en), con cambios de idioma dentro de la misma grabación |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (INT8), empaquetado para sherpa-onnx |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer2 de 66 millones de parámetros, una arquitectura de reconocimiento de voz en streaming basada en codificador Zipformer con decodificador y red de predicción conjunta. El ajuste fino se realizó el 16 de diciembre de 2026 sobre el checkpoint de ivrit-ai, con seis épocas de entrenamiento personal con chunks dinámicos (64, 128 y contexto completo), promediado de checkpoints, mezcla WiSE-FT y exportación a INT8. El sufijo 85 o 90 indica el porcentaje de pesos ajustados; ambos ejemplos usan búsqueda por haz modificada con cuatro caminos activos.

Los datos de entrenamiento proceden de un archivo personal de mensajes de voz salientes, llamadas y dictado de teléfono y escritorio. El conjunto final contiene 12.120 clips: 6.119 del lote inicial y 6.001 del lote posterior centrado en dictado. Las transcripciones de referencia las generaron Gemini y Astra por lotes separados, sin pasar logits del profesor al estudiante; algunas etiquetas provienen de correcciones humanas. Se aplicaron pasadas de puntuación, eliminación de formas de vacilación aisladas en 6.607 clips (preservando preguntas como "אה?") y normalización de formas numéricas en 1.506 clips. El autor advierte que las etiquetas automáticas pueden contener omisiones, palabras inventadas y errores ortográficos.

## Capacidades

- Reconocimiento de voz en hebreo con términos técnicos en inglés, preservando cambios de idioma dentro de la misma grabación.
- Decodificación offline (wise90-offline) para grabaciones completas y decodificación incremental en streaming (wise90-c64) con bloques de 100 ms.
- Ejecución local en CPU mediante sherpa-onnx, sin necesidad de GPU.
- Salida de transcripción con marcas de fragmento ininteligible cuando la señal acústica no permite recuperar las palabras con confianza.
- No dispone de capacidades de generación de texto, razonamiento, visión, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado personal en escritorio: el modelo transcribe mensajes de voz o dictado de teléfono en hebreo con inserción de términos técnicos en inglés, en CPU y sin conexión, gracias a su tamaño de 66M parámetros en INT8.
- Transcripción de mensajes de WhatsApp y llamadas: el flujo original se entrenó con mensajes de voz salientes y llamadas, por lo que es adecuado para transcribir archivos cortos de audio mono a 16 kHz.
- Subtitulado o notas de reuniones en hebreo: la variante offline procesa grabaciones completas con 0,5 s de padding, útil para generar actas tras segmentar audios largos.
- Aplicaciones de accesibilidad: integración en interfaces de voz para personas que dictan en hebreo, con decodificación en streaming que permite mostrar texto parcial en tiempo real.
- Transcripción de voz en entornos sin GPU: el formato ONNX INT8 y sherpa-onnx permiten desplegar en servidores modestos o dispositivos embebidos.
- Procesamiento por lotes de archivos de audio: el script transcribe.py y el ejemplo de streaming permiten automatizar la transcripción de carpetas de WAV o FLAC.

## Benchmarks y rendimiento

| Export | WER dictado | WER conjunto ampliado | WER sin muletillas |
|---|---:|---:|---:|
| wise85-offline | 12,07 % | 18,46 % | 16,53 % |
| wise90-offline | 12,41 % | 18,40 % | 16,47 % |
| wise90-c64 | 12,33 % | 19,27 % | 17,35 % |

Ranking solo en hebreo sobre 39 dictados corregidos manualmente (23 clips solo hebreo, 643 palabras; 16 clips hebreo-inglés, 533 palabras):

| Export | Ediciones hebreo | WER hebreo | WER mixto | Ediciones tras revisión |
|---|---:|---:|---:|---:|
| wise85-offline | 63 | 9,80 % | 14,82 % | 43 |
| wise90-offline | 65 | 10,11 % | 15,20 % | 45 |
| wise90-c64 | 68 | 10,58 % | 14,45 % | 47 |

El resultado de aproximadamente 10 % es el WER final sobre los 23 dictados solo en hebreo corregidos manualmente. En un conjunto separado de 150 clips solo en hebreo con referencias automáticas, wise85-offline obtuvo 16,08 % tras eliminar muletillas. El audio, la fuente de referencia y la métrica difieren entre estas pruebas. La última columna de la tabla hebrea es una clasificación exploratoria asistida por modelo, subjetiva y no estandarizada.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU con ONNX INT8 y el repositorio ocupa 0,2 GB.
- GPU recomendadas: no disponibles; el autor indica explícitamente inferencia local en CPU.
- Cabe en cualquier equipo con CPU moderna; no se especifican requisitos mínimos de RAM ni CPU.
- Opciones de despliegue: sherpa-onnx (formato nativo del modelo), con scripts transcribe.py y requirements.txt incluidos en el repositorio.
- Latencia y throughput: no disponibles; el ejemplo de streaming reproduce el archivo en bloques de 100 ms y añade 1,6 s de silencio antes de finalizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttv20/zipformer2-he-personal-v4 | 66M | Streaming y offline, clips cortos | he, en | CC BY 4.0 | Hugging Face, ONNX INT8 |
| ivrit-ai/zipformer2-66m-streaming-he | 66M | Streaming | he | no disponible en la información | Hugging Face |
| thewh1teagle/zipformer2-66m-streaming-he | 66M | Streaming | he | CC BY 4.0 (según la model card) | Hugging Face |

El modelo es un ajuste fino del checkpoint de ivrit-ai, que a su vez deriva del de thewh1teagle; la diferencia principal es el ajuste con datos personales y la exportación INT8 para sherpa-onnx. No se dispone de benchmarks comparativos con otros modelos ASR hebreos en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son automáticas en su mayoría y pueden contener omisiones, palabras inventadas y errores ortográficos, lo que puede sesgar el modelo hacia esos patrones.
- El modelo se ajustó con el archivo personal del autor; puede rendir peor fuera de ese dominio (voces, acentos, micrófonos y condiciones acústicas distintas).
- El WER en hebreo puro corregido manualmente ronda el 10 %, y sube a 14-15 % en clips mixtos hebreo-inglés y a 16-19 % en el conjunto ampliado con referencias automáticas.
- Los audios largos deben segmentarse previamente; el flujo de entrenamiento limita los clips a 30 s.
- La licencia CC BY 4.0 exige atribución al autor original y a ivrit.ai; es compatible con uso comercial con atribución.
- El modelo es solo ASR: no genera texto ni razona, y no debe usarse como fuente de instrucciones.
- La evaluación de errores semánticos es exploratoria y subjetiva, no una métrica estandarizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v4
- Modelo base (ivrit.ai): https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Modelo original (Yakov Kolani): https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
- Demo del autor: https://adva.ttv20.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
