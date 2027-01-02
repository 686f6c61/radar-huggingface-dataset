# Saystroke/moonshine-tiny-gguf

## Resumen

Moonshine Tiny es un modelo de reconocimiento automático del habla (ASR) de código abierto desarrollado originalmente por UsefulSensors, con 27 millones de parámetros y soporte únicamente para inglés. Esta ficha corresponde a la redistribución en formato GGUF cuantizado Q8_0 publicada por Saystroke bajo el identificador `Saystroke/moonshine-tiny-gguf`, pensada para su uso con el motor de inferencia transcribe.cpp dentro de la aplicación Saystroke.

El modelo resuelve la transcripción de voz a texto en local, sin depender de servicios en la nube, y su reducido tamaño (unos 35,5 MB en disco tras la cuantización) permite ejecutarlo en equipos de consumo e incluso en dispositivos con recursos limitados. Es relevante ahora porque el ecosistema GGUF y transcribe.cpp están facilitando el despliegue de modelos de voz portátiles y reproducibles, y porque el modelo base de Moonshine ha demostrado una relación calidad/tamaño notable para su escala.

Esta publicación concreta no incluye datos adicionales sobre arquitectura interna, datos de entrenamiento ni proceso de alineación; la información disponible proviene de la model card de Saystroke y de los metadatos del Hub. Se recomienda consultar la model card del modelo original para detalles técnicos más profundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla) |
| Parámetros totales | 27.092.736 (~27 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única variante publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`moonshine-tiny-Q8_0.gguf`, 35,5 MB) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo ni los datos de entrenamiento empleados por UsefulSensors para el modelo base `UsefulSensors/moonshine-tiny`. Se trata de un modelo de ASR con 27 millones de parámetros, cuantizado a Q8_0 por Handy y redistribuido sin cambios por Saystroke.

No consta en la información proporcionada si hubo RLHF, DPO u otras técnicas de alineación, ni el número de tokens o la composición del dataset de entrenamiento. El proceso de cuantización es de 8 bits (Q8_0) y el motor de ejecución declarado es transcribe.cpp. El repositorio incluye el fichero `moonshine-tiny-Q8_0.gguf` con SHA-256 `2fd348d7b38f97d309cc3ec6848f3f57f537b80244950f07d2637e463f95a3a1`.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en inglés.
- Transcripción posterior a la grabación ("transcription after recording") dentro de la aplicación Saystroke.
- Inferencia local en el equipo del usuario, sin envío de audio a servidores externos.
- Ejecución mediante el motor transcribe.cpp sobre pesos GGUF.
- No consta soporte de tool calling, agentes, visión, audio de salida ni razonamiento multi-paso.
- No consta capacidad multilingüe más allá del inglés.

## Casos de uso

- Notas de voz personales: el usuario graba una nota y obtiene la transcripción en inglés directamente en su equipo, con un modelo de 35,5 MB que no requiere GPU dedicada.
- Subtitulado offline de contenido en inglés: al ejecutarse localmente con transcribe.cpp, permite transcribir grabaciones sin conexión a internet y sin costes por minuto.
- Aplicaciones de escritorio con privacidad por diseño: al no enviar audio a la nube, encaja en herramientas para entornos con requisitos de confidencialidad, como despachos o administraciones.
- Prototipado de pipelines ASR: su tamaño reducido y formato GGUF facilitan la integración en pruebas de concepto y comparativas rápidas frente a modelos mayores.
- Transcripción en dispositivos de recursos limitados: los 35,5 MB en disco y los 27 M de parámetros permiten desplegarlo en Raspberry Pi o portátiles antiguos con RAM modesta.
- Automatización de actas de reuniones en inglés: grabaciones cortas pueden transcribirse en local y procesarse después con otros modelos de texto para resúmenes, manteniendo el audio fuera de terceros.
- Herramientas de accesibilidad: transcripción de voz a texto para personas con dificultades auditivas en aplicaciones de escritorio que funcionen sin red.

## Benchmarks y rendimiento

Datos publicados en la model card de esta redistribución (mediciones upstream, no reproducidas de forma independiente por Saystroke):

| Evaluación | Word error rate (WER) |
|---|---:|
| LibriSpeech test-clean | 4,6% |

No se han publicado otros resultados de benchmarks en la información disponible. La model card advierte de que las métricas provienen de la conversión GGUF de Handy y que deben compararse sobre el mismo idioma y conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27 M de parámetros en Q8_0 (35,5 MB en disco) el consumo de memoria es muy bajo y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No hay datos específicos sobre GPU.
- Cabe en GPU de consumo: sí, con amplio margen, aunque el diseño apunta a inferencia en CPU.
- Opciones de despliegue: transcribe.cpp (motor declarado) y la aplicación Saystroke. No consta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La model card indica que hay que reservar memoria adicional para el motor y los búferes de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-tiny-gguf | ~27 M | no disponible | WER 4,6% en LibriSpeech test-clean | MIT | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| UsefulSensors/moonshine-tiny | ~27 M | no disponible | no disponible en esta ficha | MIT (según el modelo base) | Hugging Face |
| handy-computer/moonshine-tiny-gguf | ~27 M | no disponible | WER 4,6% en LibriSpeech test-clean (origen de las mediciones) | MIT | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos ASR de mayor tamaño como Whisper; se indica como no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Es un modelo de 27 M de parámetros, por lo que su precisión será inferior a la de modelos ASR de mayor tamaño en condiciones de ruido, acentos marcados o audio de baja calidad.
- Las métricas de WER (4,6%) provienen de mediciones upstream no reproducidas por Saystroke; conviene validar en el dominio propio.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en segmentos con silencio o ruido.
- La cuantización Q8_0 puede introducir pequeñas diferencias respecto a los pesos originales; no hay comparativa publicada en esta ficha.
- Licencia MIT: permite uso comercial, pero el modelo tiene su propia licencia separada de la aplicación Saystroke; es necesario revisar el fichero LICENSE y NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en los metadatos del Hub en el momento de la consulta; conviene verificar la disponibilidad real del fichero.
- No hay datos sobre longitud de contexto ni longitud máxima de audio procesable.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/Saystroke/moonshine-tiny-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-tiny-gguf/resolve/main/moonshine-tiny-Q8_0.gguf?download=true
- Licencia en el repositorio: https://huggingface.co/Saystroke/moonshine-tiny-gguf/blob/main/LICENSE
- Créditos en el repositorio: https://huggingface.co/Saystroke/moonshine-tiny-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Conversión GGUF original de Handy: https://huggingface.co/handy-computer/moonshine-tiny-gguf
- Medición upstream referenciada: https://huggingface.co/handy-computer/moonshine-tiny-gguf/blob/f5c11906eba3f44cf305eed30feb9cbfb0b4b9d0/README.md
