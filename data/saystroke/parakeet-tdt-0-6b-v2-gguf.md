# Saystroke/parakeet-tdt-0.6b-v2-gguf

## Resumen

Parakeet TDT 0.6B v2 en formato GGUF es una redistribución del modelo de reconocimiento automático del habla (ASR) de NVIDIA, empaquetado para su uso con el runtime transcribe.cpp y distribuido por Saystroke. El modelo original emplea una arquitectura Token-and-Duration Transducer (TDT) con 617.869.958 parámetros (aproximadamente 618 millones) y está especializado en transcripción de audio en inglés con marcas de tiempo.

Esta ficha corresponde a la cuantización Q8_0 (729,6 MB en disco, repositorio de 0,7 GB), orientada a inferencia local en el propio equipo del usuario, sin depender de servicios en la nube. El modelo está pensado para transcripción posterior a la grabación ("transcription after recording"), es decir, procesado por lotes de audio ya capturado, no necesariamente en tiempo real.

Su relevancia actual reside en que permite ejecutar un modelo ASR de calidad comercial en hardware de consumo, con una licencia permisiva (CC-BY-4.0) y un formato (GGUF) compatible con motores de inferencia ligeros. El modelo no incluye capacidades de generación de texto, razonamiento ni visión: es un modelo puramente de voz a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), basada en el modelo original de NVIDIA |
| Parametros totales | 617.869.958 (aproximadamente 618M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR; no se especifica ventana de audio maxima) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivo `parakeet-tdt-0.6b-v2-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet TDT 0.6B v2, un modelo de reconocimiento automático del habla basado en una arquitectura Token-and-Duration Transducer. En este tipo de arquitectura, el decoder predice conjuntamente el token de texto y su duración, lo que permite modelar de forma explícita la alineación temporal entre audio y transcripción sin depender de un CTC convencional ni de un sistema de atención encoder-decoder separado.

Esta ficha no contiene información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio de Saystroke es una redistribución sin cambios de la conversión GGUF realizada por handy-computer sobre el modelo original de NVIDIA; no se ha realizado un reentrenamiento ni una destilación propia. El modelo soporta marcas de tiempo ("timestamps") como característica destacada. No se documentan innovaciones adicionales en la información proporcionada.

## Capacidades

- Transcripción de audio a texto en inglés, orientada a grabaciones ya finalizadas ("transcription after recording").
- Generación de marcas de tiempo alineadas con el audio transcrito.
- Ejecución de inferencia completamente local en el equipo del usuario mediante el runtime transcribe.cpp.
- Distribución en formato GGUF con cuantización Q8_0, pensada para reducir el tamaño en disco a 729,6 MB.
- No incluye tool calling, function calling, soporte de agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- No es un modelo de propósito general: no genera texto libre ni responde a instrucciones; su única tarea es ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones en inglés en texto con marcas de tiempo, útil para actas y búsqueda posterior de contenido. La cuantización Q8_0 y su tamaño de 729,6 MB permiten ejecutarlo en portátiles sin GPU dedicada.
- Subtitulado de vídeo en inglés: al emitir timestamps, el modelo puede generar archivos de subtítulos sincronizados a partir de la pista de audio, reduciendo el trabajo manual de alineación.
- Dictado por voz en aplicaciones de escritorio: integrado en herramientas tipo bloc de notas o editores, permite transcribir notas dictadas en inglés en local, sin enviar audio a terceros.
- Archivado y búsqueda de contenido hablado: transcripción por lotes de bibliotecas de podcasts o grabaciones para construir índices de texto y habilitar búsqueda por palabras clave.
- Accesibilidad: generación de transcripciones para contenido audiovisual destinado a personas con discapacidad auditiva, ejecutándose en el propio equipo sin coste por minuto.
- Procesamiento de audio en entornos con requisitos de privacidad: al no requerir conexión a internet, encaja en flujos donde el audio no puede salir de la organización (por ejemplo, grabaciones clínicas o legales en inglés).
- Prototipado de pipelines ASR en investigación: al ser un GGUF ligero y de licencia CC-BY-4.0, sirve como línea base reproducible para comparar cuantizaciones o motores de inferencia.

## Benchmarks y rendimiento

Los datos publicados proceden de mediciones del autor de la conversión GGUF (handy-computer) recogidas en la model card de Saystroke; Saystroke indica que no ha reproducido estas puntuaciones de forma independiente. La métrica es la tasa de error por palabra (WER), donde valores más bajos son mejores.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,69% |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no se proporciona una cifra oficial. El archivo Q8_0 ocupa 729,6 MB en disco; la model card advierte de que hay que reservar memoria adicional para el motor de inferencia y los búferes de audio, por lo que el consumo real de memoria será superior al tamaño del archivo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: por tamaño (menos de 1 GB de pesos), es previsible que quepa en casi cualquier GPU de consumo moderna, así como en CPU; no obstante, no se publican requisitos mínimos verificados.
- Opciones de despliegue: transcribe.cpp como runtime oficial de este GGUF; también puede ejecutarse la versión original de NVIDIA fuera de este repositorio, aunque la model card no detalla otros motores compatibles con este archivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke Parakeet TDT 0.6B v2 GGUF (Q8_0) | 618M | no disponible | WER 1,69% en LibriSpeech test-clean (medición de terceros) | CC-BY-4.0 | GGUF en Hugging Face, runtime transcribe.cpp |
| handy-computer parakeet-tdt-0.6b-v2-gguf | 618M (misma base) | no disponible | Origen de la medición citada | no disponible en la información proporcionada | GGUF en Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 | 618M | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Modelo original en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores (por ejemplo, modelos Whisper) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta inglés: no hay capacidades multilingües documentadas.
- Es un modelo exclusivamente ASR; no admite instrucciones, razonamiento ni generación de texto libre.
- Al ser una cuantización Q8_0, puede existir una degradación menor de precisión frente a los pesos originales de NVIDIA, aunque la model card solo cita el WER de 1,69% en LibriSpeech test-clean sin comparación directa con el modelo sin cuantizar.
- Las puntuaciones de calidad no han sido reproducidas de forma independiente por Saystroke; proceden de la conversión de handy-computer.
- La licencia CC-BY-4.0 exige atribución; el uso comercial está permitido, pero debe conservarse la atribución correspondiente. La propia model card señala que el modelo tiene su licencia separada de la aplicación Saystroke (MIT).
- El modelo está orientado a transcripción posterior a la grabación; no se documenta su comportamiento en streaming o tiempo real.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la información disponible.
- La cuantización Q8_0 es la única publicada en este repositorio, lo que limita la elección de tamaño frente a otras cuantizaciones GGUF.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v2-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v2-gguf/resolve/main/parakeet-tdt-0.6b-v2-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v2-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/parakeet-tdt-0.6b-v2-gguf/blob/main/NOTICE
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Conversión GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v2-gguf
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
