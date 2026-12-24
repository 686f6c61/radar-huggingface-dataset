# turkishai/pocket-tts-turkish

## Resumen

Pocket TTS Turkish es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por turkishai como adaptación del modelo base kyutai/pocket-tts de Kyutai. El modelo tiene aproximadamente 110 millones de parámetros (incluido el códec) y ocupa unos 440 MB, lo que lo sitúa en la categoría de modelos ligeros capaces de ejecutarse en CPU sin aceleración dedicada.

Resuelve el problema de generar voz turca natural, con clonación de voz a partir de unos pocos segundos de audio y control de emociones mediante cinco etiquetas (mutlu, üzgün, kızgın, şaşkın y sakin). Su relevancia actual radica en que ofrece una alternativa open source, con licencia CC-BY-4.0, que funciona entre 5 y 20 veces más rápido que en tiempo real, lo que la hace apta para despliegues locales y embebidos.

El repositorio de Hugging Face es un espejo comunitario de la versión original de wite-tech/pocket-tts-turkish; los pesos no han sido modificados y solo se añadieron notas de atribución y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de 6 capas construido sobre kyutai/pocket-tts (arquitectura interna no detallada) |
| Parametros totales | 109.502.146 (incluye el codec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Tamano del repositorio | 0,4 GB |
| Libreria | pocket-tts / pocket-tts-turkish |
| Voces integradas | 6 (female_1, female_2, female_3, male_1, male_2, male_3) |
| Etiquetas de emocion | mutlu, uzgun, kizgin, saskin, sakin |

## Arquitectura y entrenamiento

El modelo se describe como un sistema TTS de 6 capas construido sobre Kyutai Pocket TTS, con unos 110 millones de parámetros en total incluyendo el codec de audio. Produce audio a 24 kHz en mono y su funcionamiento en tiempo real se apoya en una salida en streaming: el primer fragmento de audio está disponible en menos de 0,1 segundos en un solo hilo de CPU, tras una primera llamada de unos 0,4 segundos que prepara la voz.

No se han detallado en la información disponible los datos de entrenamiento (número de tokens o horas de audio, composición del dataset ni si hubo ajuste con RLHF o DPO). La model card tampoco describe innovaciones técnicas internas más allá de las del modelo base: streaming de audio de baja latencia, clonación de voz a partir de grabaciones cortas y control de emoción mediante etiquetas de texto. Las seis voces integradas son sintéticas, diseñadas a partir de descripciones textuales, y no son grabaciones de personas reales.

## Capacidades

- Síntesis de voz en turco a partir de texto, con salida de 24 kHz mono.
- Clonación de voz: permite generar audio con una voz derivada de unos pocos segundos de grabación (voice_from_file).
- Control de emoción mediante cinco etiquetas: mutlu (feliz), üzgün (triste), kızgın (enfadado), şaşkın (sorprendido) y sakin (calmado).
- Seis voces integradas con perfiles diferenciados (tres femeninas y tres masculinas).
- Generación en streaming: la API stream devuelve fragmentos cortos de audio mientras se sintetiza.
- Manejo de textos con números, fechas y horas (por ejemplo, el paquete escribe los números como palabras automáticamente).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Atención al cliente telefónica: el modelo puede generar respuestas habladas en turco en streaming con menos de 0,1 segundos hasta el primer fragmento, lo que permite integrarlo en flujos de voz interactivos con baja latencia percibida.
- Lectura de notificaciones y avisos: permite convertir citas con fechas y precios (como en el ejemplo de la model card, con fecha y cantidad en liras) en audio hablado, ya que el paquete normaliza los números a palabras.
- Audiolibros y narración: la voz male_1 (estilo narrador, grave y calmada) y el control de emoción permiten generar narración turca con cambios de tono según el contenido.
- Clonación de voz para accesibilidad: un usuario puede grabar unos segundos de su propia voz y generar contenido hablado con su timbre, útil para personas que pierden la voz.
- Aplicaciones embebidas sin conexión: al ejecutarse entre 5 y 20 veces más rápido que en tiempo real, cabe en dispositivos con CPU compacta o Raspberry Pi sin necesidad de GPU ni conexión a internet, según la propia model card.
- Prototipado de interfaces de voz en turco: la demo en Hugging Face Spaces y el paquete de Python permiten probar la síntesis desde navegador o desde línea de comandos antes de integrarlo en un producto.
- Sistemas de mensajería o IVR con emociones: las etiquetas de emoción permiten adaptar el tono (por ejemplo, sakin para mensajes corporativos o mutlu para avisos de bienvenida).

## Benchmarks y rendimiento

Los datos publicados en la model card proceden de una evaluación con dos conjuntos de test públicos: Freya-TR-Eval (T1, 495 frases conversacionales cotidianas) y FLEURS turco (T2, 200 frases largas de lectura). La métrica de inteligibilidad es el WER medido con Whisper large-v3 sobre audio limitado a 8 kHz, y la velocidad se midió en una RTX 5090. Los sistemas comparados son FreyaTTS-small, Piper (tr_TR-dfki-medium), MMS-TTS, VoxCPM2, Trendyol-TTS, Chatterbox Multilingual, Qwen3-TTS 0.6B Turkish y XTTS-v2.

Los resultados numéricos concretos por sistema no aparecen en la información proporcionada; la model card solo incluye una figura (fig2_speed_vs_wer.png) con velocidad frente a WER, sin valores transcritos. Los únicos datos cuantitativos de rendimiento disponibles son los de velocidad: unas 5 veces más rápido que en tiempo real en un hilo de CPU y unas 20 veces en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB y la ejecución de referencia es en CPU, por lo que cabe en memoria de sistema convencional.
- GPU recomendadas: RTX 5090 para las mediciones de velocidad (~20x tiempo real); no se indican requisitos mínimos de GPU.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (~110 M parámetros y 440 MB de descarga), aunque no se publican cifras de VRAM concretas.
- EJecución en CPU: entre 5 y 20 veces por encima del tiempo real en un solo hilo de CPU (según la model card), lo que permite despliegue sin GPU.
- Opciones de despliegue: paquete de Python pocket-tts-turkish, herramienta de línea de comandos del mismo paquete, librería pocket-tts de Kyutai (uvx pocket-tts), y demo en Hugging Face Spaces.
- Latencia: primer fragmento en menos de 0,1 segundos en un hilo de CPU tras una primera llamada de unos 0,4 segundos que prepara la voz.
- Throughput: unas 5 veces el tiempo real en CPU y unas 20 veces en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Clonacion de voz | Emociones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pocket TTS Turkish | ~110 M (con codec) | Turco | Si (unos segundos de audio) | 5 etiquetas | CC-BY-4.0 | Hugging Face, Spaces, GitHub |
| Piper tr_TR-dfki-medium | No disponible | Turco | No disponible | No disponible | No disponible | Publico (incluido en la evaluacion) |
| XTTS-v2 | No disponible | Multilingue | Si (no disponible en detalle) | No disponible | No disponible | Publico (incluido en la evaluacion) |
| Qwen3-TTS 0.6B Turkish | 0,6 B | Turco (variante) | No disponible | No disponible | No disponible | Publico (incluido en la evaluacion) |
| Trendyol-TTS | No disponible | Turco | No disponible | No disponible | No disponible | Publico (incluido en la evaluacion) |

Los datos de parámetros, contexto y resultados numéricos de los modelos comparables no se detallan en la información disponible; la comparativa se limita a los sistemas que aparecen en la evaluación de la model card.

## Limitaciones y advertencias

- Las seis voces integradas son sintéticas y se diseñaron a partir de descripciones textuales; no son grabaciones de personas reales, lo que limita su naturalidad frente a voces reales.
- La model card advierte de que, sin el paquete pocket-tts-turkish, hay que escribir los números como palabras, generar frase a frase, empezar cada frase en minúscula y usar una referencia de voz que termine entre dos palabras; el paquete automatiza estas tareas.
- Riesgo de alucinación en el sentido de errores de pronunciación o entonación en textos fuera de dominio: no se documentan tasas de error específicas por tipo de texto.
- Soporte exclusivo de turco; no se documenta multilingüismo.
- No se han publicado datos sobre sesgos, longitudes máximas de texto o comportamiento ante textos muy largos.
- La licencia CC-BY-4.0 exige atribución al autor original; el repositorio de turkishai es un espejo comunitario de wite-tech/pocket-tts-turkish, por lo que la atribución debe dirigirse a los autores originales.
- El número de descargas y likes del repositorio es 0, y el modelo se creó el 24 de diciembre de 2026, por lo que no hay evidencia de uso en producción en la información disponible.

## Enlaces

- [Hugging Face: turkishai/pocket-tts-turkish](https://huggingface.co/turkishai/pocket-tts-turkish)
- [Repositorio original: wite-tech/pocket-tts-turkish](https://huggingface.co/wite-tech/pocket-tts-turkish)
- [Version concreta del repositorio original](https://huggingface.co/wite-tech/pocket-tts-turkish/tree/fcbd37c74dc127be846face0ff36062e9a939f7b)
- [Modelo base: kyutai/pocket-tts](https://huggingface.co/kyutai/pocket-tts)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/wite-tech/pocket-tts-turkish)
- [Paquete y CLI en GitHub](https://github.com/witetech/pocket-tts-turkish)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [arXiv:2509.06926](https://arxiv.org/abs/2509.06926)
