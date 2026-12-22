# samaar/speecht5-finetuned-voxpopuli-fr

## Resumen

`speecht5-finetuned-voxpopuli-fr` es un modelo de sintesis de voz (text-to-speech) en frances, obtenido mediante fine-tuning de `microsoft/speecht5_tts` sobre el conjunto de datos VoxPopuli en su variante francesa (`facebook/voxpopuli`). Lo publica el usuario `samaar` en Hugging Face bajo licencia MIT, con 144,4 millones de parametros y un repositorio de 0,6 GB en formato safetensors.

El modelo resuelve la generacion de audio hablado a partir de texto en frances mediante la arquitectura SpeechT5, un modelo encoder-decoder que combina representaciones de habla y texto en un espacio compartido. Se distribuye como un checkpoint de `transformers` listo para el pipeline `text-to-speech`, acompanado de un `speaker_embedding.npy` para fijar la identidad de la voz.

Su relevancia es limitada pero util: se trata de un fine-tuning ligero (2000 pasos, 20,8 epocas) de un modelo base pequeno y bien conocido, lo que lo hace adecuado para experimentacion, prototipado rapido y despliegue en entornos con recursos modestos. No obstante, la model card esta practicamente sin completar y no aporta evaluaciones objetivas de calidad de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con representaciones compartidas de habla y texto) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocoder | SpeechT5HifiGan (`microsoft/speecht5_hifigan`), externo al repo |
| Frecuencia de muestreo | 16 kHz (segun el ejemplo de la model card) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/speecht5_tts`, un SpeechT5 orientado a text-to-speech. SpeechT5 es una arquitectura encoder-decoder que unifica tareas de habla y texto mediante representaciones compartidas: el encoder procesa texto tokenizado y el decoder genera espectrogramas mel que posteriormente se convierten en audio con el vocoder HiFi-GAN de SpeechT5. El checkpoint incluye un `speaker_embedding.npy` que se pasa al decoder para condicionar la voz.

El fine-tuning se realizo sobre `facebook/voxpopuli` (subconjunto frances) con los siguientes hiperparametros: learning rate 5e-5, batch de entrenamiento 16, batch de evaluacion 8, acumulacion de gradientes 2 (batch total 32), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal con 200 pasos de warmup, 2000 pasos de entrenamiento, semilla 42 y precision mixta nativa (AMP). La perdida de validacion evoluciono de 0,5045 en el paso 250 a 0,4606 en el paso 1500, estabilizandose en torno a 0,4610 en el paso 2000 (20,8 epocas).

Un detalle tecnico relevante es que los caracteres franceses ausentes en el vocabulario de SpeechT5 se sustituyeron antes del entrenamiento mediante un mapeo explicito (`è`→`é`, `ë`→`é`, `à`→`a`, `â`→`a`, `ä`→`a`, `ç`→`s`, `î`→`i`, `ï`→`i`, `ô`→`o`, `ö`→`o`, `ù`→`u`, `û`→`u`, `ü`→`u`, `’`→`'`). Es obligatorio aplicar el mismo mapeo en inferencia, lo que degrada la fidelidad ortografica del frances.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en frances, con salida de audio a 16 kHz.
- Condicionamiento de la voz mediante un speaker embedding externo (`speaker_embedding.npy` incluido en el repositorio).
- Integracion nativa con la libreria `transformers` (clases `SpeechT5Processor`, `SpeechT5ForTextToSpeech` y `SpeechT5HifiGan`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de audio.
- No dispone de modo de razonamiento (thinking), vision ni audio de entrada.
- Capacidad multilingue: no; solo frances.

## Casos de uso

- Prototipado de asistentes de voz en frances: el modelo permite generar locuciones a partir de texto en un pipeline de `transformers` en pocas lineas, adecuado para validar interfaces conversacionales antes de invertir en un TTS comercial.
- Generacion de audiolibros y contenido accesible: con un speaker embedding fijo se pueden sintetizar parrafos largos de texto frances para lectura asistida, aunque la calidad dependera del vocoder HiFi-GAN.
- Locuciones para videos y demos internas: al ser un modelo de 144 M de parametros y 0,6 GB, se puede ejecutar en una GPU de consumo para producir narraciones de prueba en frances sin depender de servicios en la nube.
- Aumento de datos para entrenamiento de ASR: el modelo puede generar corpus sinteticos en frances que, combinados con datos reales, amplian la cobertura de un sistema de reconocimiento de voz.
- Investigacion en fine-tuning de TTS: sirve como punto de partida reproducible (hiperparametros y curva de perdida documentados) para experimentar con otros subconjuntos de VoxPopuli o con tecnicas de adaptacion de hablante.
- Pruebas de integracion en pipelines de `transformers`: util para verificar el flujo `SpeechT5Processor` + `SpeechT5ForTextToSpeech` + `SpeechT5HifiGan` en entornos de CI o notebooks de evaluacion.
- Generacion de avisos y mensajes cortos en frances: frases de sistema, notificaciones o menus telefonicos donde no se requiere una calidad de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor esta vacio (`results: []`). El unico dato cuantitativo de evaluacion es la perdida de validacion durante el entrenamiento:

| Paso | Epoca | Training loss | Validation loss |
|---|---|---|---|
| 250 | 2,6073 | 1,1306 | 0,5045 |
| 500 | 5,2094 | 1,0235 | 0,4789 |
| 750 | 7,8168 | 0,9998 | 0,4690 |
| 1000 | 10,4188 | 0,9695 | 0,4649 |
| 1250 | 13,0209 | 0,9661 | 0,4623 |
| 1500 | 15,6283 | 0,9577 | 0,4606 |
| 1750 | 18,2304 | 0,9386 | 0,4611 |
| 2000 | 20,8377 | 0,9569 | 0,4610 |

No hay metricas de calidad perceptual (MOS, WER de re-sintesis) ni comparaciones con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa (fp32) para los 144 M de parametros, mas el vocoder HiFi-GAN y los buffers de audio; en fp16 o bf16 puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso una GTX 1650 de 4 GB son adecuadas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de gama media o baja.
- Tambien es viable en CPU para generacion de frases cortas, con mayor latencia.
- Opciones de despliegue: `transformers` (flujo nativo con `SpeechT5Processor` y `SpeechT5ForTextToSpeech`), endpoints de Hugging Face (tag `endpoints_compatible`). No hay evidencia de soporte en llama.cpp, Ollama, vLLM ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Notas |
|---|---|---|---|---|
| `samaar/speecht5-finetuned-voxpopuli-fr` | 144,4 M | Frances | MIT | Fine-tuning sobre VoxPopuli fr; model card incompleta |
| `microsoft/speecht5_tts` | ~144 M | Ingles (base) | MIT | Modelo base oficial; requiere adaptacion para frances |
| `facebook/mms-tts-fra` | no disponible | Frances | MIT (familia MMS) | TTS de VITS entrenado en muchos idiomas, alternativa consolidada |
| `microsoft/speecht5_hifigan` | no disponible | N/A (vocoder) | MIT | Vocoder HiFi-GAN usado por este modelo, no es un TTS completo |

La comparativa se limita a modelos de la misma familia y categoria; no hay datos de benchmarks que permitan ordenar por calidad. `facebook/mms-tts-fra` es la alternativa mas directa para TTS en frances con soporte oficial, mientras que el modelo aqui descrito destaca por su licencia MIT y su integracion directa con el flujo de `transformers` de SpeechT5.

## Limitaciones y advertencias

- La model card esta generada automaticamente y sin completar: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento dicen "More information needed".
- El mapeo forzado de caracteres franceses a equivalentes sin diacriticos degrada la pronunciacion y la ortografia: `ç` se convierte en `s`, `è` en `é`, `à` en `a`, etc. Es imprescindible replicar el mapeo en inferencia, y aun asi se pierden matices.
- Solo soporta frances; el texto en otros idiomas producira resultados impredecibles.
- No hay evaluaciones objetivas de calidad (MOS, inteligibilidad, naturalidad) ni comparaciones con otros TTS; el unico indicador es la perdida de validacion.
- Riesgo de alucinacion en el sentido de artefactos de audio, prosodia incorrecta o pronunciacion defectuosa en palabras poco frecuentes o fuera del dominio de VoxPopuli (discurso parlamentario).
- El speaker embedding incluido fija una unica voz; para otras voces hay que aportar embeddings externos compatibles con SpeechT5.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset VoxPopuli tienen sus propias condiciones que conviene revisar antes de un despliegue en produccion.
- El modelo se creo en diciembre de 2026 segun los metadatos del Hub; no hay historial de mantenimiento ni soporte del autor.
- No es adecuado para tareas de comprension, razonamiento, codigo ni agentes: es exclusivamente un generador de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samaar/speecht5-finetuned-voxpopuli-fr
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset: https://huggingface.co/datasets/facebook/voxpopuli
- Paper de SpeechT5: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
