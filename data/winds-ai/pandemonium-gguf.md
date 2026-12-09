# winds-ai/Pandemonium-gguf

## Resumen

Pandemonium es un modelo de reconocimiento automático del habla (ASR) multitinterlocutor desarrollado por el grupo BUT-FIT (Brno University of Technology). Su particularidad es que está condicionado por diarización: recibe como entrada la actividad por hablante (quién habla y cuándo) y transcribe las palabras de cada interlocutor por separado, incluso en tramos donde las voces se solapan. Se construye sobre la arquitectura Parakeet TDT 0.6B v3 de NVIDIA y cuenta con aproximadamente 632 millones de parámetros.

El repositorio `winds-ai/Pandemonium-gguf` no es el modelo original, sino una conversión de formato a GGUF con cuantización Q8_0, publicada para su uso con la librería transcribe.cpp. El autor de la conversión es Winds-AI y mantiene la licencia CC-BY-4.0 del modelo base. Esta ficha describe el artefacto GGUF, por lo que varios datos de entrenamiento y evaluación remiten necesariamente a la model card original de BUT-FIT.

La relevancia de esta conversión es práctica: permite ejecutar un ASR multitinterlocutor con soporte de hablante objetivo en un runtime en C++ orientado a despliegue local, con un fichero de unos 750 MB. Es un modelo especializado en transcripción, no un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (FastConformer + decoder TDT) con cabeza CTC usada para decodificacion; condicionado por actividad de hablante (diarizacion) |
| Parametros totales | 631.844.107 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`Pandemonium-Q8_0.gguf`, 750.181.408 bytes) |

## Arquitectura y entrenamiento

El modelo base es `BUT-FIT/Pandemonium`, un reconocedor multitinterlocutor construido sobre `nvidia/parakeet-tdt-0.6b-v3`. La arquitectura Parakeet combina un encoder FastConformer con un decoder Token-and-Duration Transducer (TDT); en esta conversión la decodificación se realiza mediante la cabeza CTC, y según la model card los 4 tokens de atención sumidero (attention sinks) se omiten sin pérdida de precisión observada en sus pruebas. La innovación funcional es el condicionamiento por diarización: el modelo recibe la actividad por hablante y genera una transcripción separada por interlocutor, incluyendo regiones de habla solapada.

Los datos de entrenamiento no se detallan en el repositorio de conversión; la model card original enumera LibriSpeech (CC-BY-4.0), YODAS2 (CC-BY-3.0), NOTSOFAR-1 y AMI (CC-BY-4.0) y Fisher English (acuerdo de usuario LDC). No se especifica el número de tokens ni si hubo etapas de ajuste con RLHF o DPO. La conversión a GGUF no modifica los pesos más allá de la cuantización Q8_0 y de la omisión de los tokens sumidero.

## Capacidades

- Reconocimiento automático del habla con separación por hablante (multi-talker ASR).
- Transcripción de habla solapada cuando se proporciona la actividad por hablante.
- Reconocimiento de hablante objetivo (target-speaker ASR): transcribir solo al interlocutor indicado.
- Decodificación CTC sobre pesos cuantizados a Q8_0.
- Integración con transcribe.cpp mediante `transcribe_parakeet_set_speaker_activity`.
- No soporta tool calling, agentes, visión ni audio generativo; es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de reuniones: con la actividad por hablante de un diarizador previo, el modelo produce actas separadas por participante, incluyendo solapamientos frecuentes en debates.
- Subtitulado de entrevistas y podcasts: asignar cada fragmento al interlocutor correcto facilita la generación de subtítulos etiquetados sin postprocesado manual.
- Análisis de llamadas de atención al cliente: transcribir agente y cliente por separado permite calcular tiempos de habla, interrupciones y métricas de calidad de conversación.
- Investigación en lingüística de corpus: obtener transcripciones atribuidas por hablante en grabaciones multitudinarias para estudios de turnos de palabra.
- Verificación de hablante en entornos controlados: usar el modo target-speaker para aislar la transcripción de una persona concreta en una sala con varias voces.
- Despliegue local en C++: al ser un GGUF de 750 MB ejecutable con transcribe.cpp, encaja en pipelines on-premise con requisitos de privacidad y sin dependencia de servicios en la nube.
- Evaluación comparativa de diarizadores: medir el impacto de la calidad de la actividad por hablante en la transcripción final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión no incluye métricas (WER, DER ni similares) y remite a la model card original de BUT-FIT, que no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa unos 750 MB; la inferencia requiere espacio adicional para activaciones y buffers, por lo que se estima un consumo en torno a 1-2 GB de memoria, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 2 GB de memoria libre debería poder alojar los pesos; no hay datos de rendimiento por modelo de GPU.
- GPU de consumo: previsiblemente cabe en GPUs de consumo modernas (por ejemplo, RTX 3060 o superiores) por el reducido tamaño de los pesos, si bien no se confirma en la documentación.
- Opciones de despliegue: transcribe.cpp, concretamente una build con soporte target-speaker (rama `hex/target-speaker-48a` del repositorio Winds-AI/transcribe.cpp). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pandemonium (GGUF Q8_0) | 631.844.107 | no disponible | ASR multitinterlocutor condicionado por diarizacion | CC-BY-4.0 | GGUF en Hugging Face |
| BUT-FIT/Pandemonium (original) | 631.844.107 | no disponible | ASR multitinterlocutor condicionado por diarizacion | CC-BY-4.0 | Checkpoint original en Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~600 M | no disponible | ASR mono-hablante (TDT) | no disponible en esta informacion | Hugging Face / NeMo |

La comparación se limita a los modelos citados en la documentación; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Depende de una actividad por hablante fiable: si la diarización de entrada es errónea, la separación por interlocutor se degrada.
- Solo se publica cuantización Q8_0; no hay variantes de menor precisión para entornos con memoria muy restringida.
- Requiere una build específica de transcribe.cpp con soporte target-speaker; no funciona en runtimes ASR estándar.
- Los idiomas soportados no están documentados en el repositorio de conversión.
- Riesgo de alucinación y errores en audio ruidoso o con solapamientos severos, inherente a los sistemas ASR; no se aportan métricas de error.
- La licencia CC-BY-4.0 exige atribución a los autores originales de BUT-FIT; es compatible con uso comercial siempre que se cumpla la atribución.
- Los datos de entrenamiento incluyen Fisher English bajo acuerdo de usuario LDC, lo que conviene revisar antes de usos sensibles.
- La conversión omite los 4 tokens de atención sumidero; el autor afirma que no degrada la precisión en sus pruebas, pero no se aportan evidencias públicas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/winds-ai/Pandemonium-gguf
- Modelo base original: https://huggingface.co/BUT-FIT/Pandemonium
- Modelo Parakeet subyacente: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime transcribe.cpp (rama target-speaker): https://github.com/Winds-AI/transcribe.cpp/tree/hex/target-speaker-48a
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
