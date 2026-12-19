# veripazari/pocket-tts-turkish

## Resumen

Pocket TTS Türkçe es un modelo de síntesis de voz (text-to-speech) en turco desarrollado originalmente por wite-tech y archivado por VeriPazarı. Se trata de un ajuste fino del modelo Pocket TTS de Kyutai, una arquitectura ligera de 6 capas con aproximadamente 110 millones de parámetros (incluido el códec de audio), pensada para funcionar en tiempo real incluso en una sola hebra de CPU.

El modelo resuelve la síntesis de voz en turco con clonación de voz a partir de unos pocos segundos de audio de referencia y control de emociones mediante etiquetas (`mutlu`, `üzgün`, `kızgın`, `şaşkın`, `sakin`). Incluye seis voces integradas (tres femeninas y tres masculinas) y genera audio mono a 24 kHz.

Su relevancia radica en que ofrece una alternativa de código abierto (CC-BY-4.0) y muy ligera (440 MB de descarga) para TTS en turco, un idioma con menos opciones de calidad entre los modelos abiertos. Según la model card, es unas 5 veces más rápido que el tiempo real en una sola hebra de CPU y unas 20 veces en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 6 capas (TTS basada en el modelo Pocket TTS de Kyutai) |
| Parametros totales | 109.502.146 (aproximadamente 110 M, incluido el códec) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Frecuencia de salida | 24 kHz mono |
| Tamano del repositorio | 0,4 GB |
| Biblioteca | pocket-tts |

## Arquitectura y entrenamiento

El modelo se basa en Kyutai Pocket TTS, una arquitectura de síntesis de voz de 6 capas con aproximadamente 110 millones de parámetros incluyendo el códec de audio. La model card no detalla la composición del dataset de entrenamiento, el número de tokens de audio utilizados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el proceso de ajuste fino sobre el modelo base `kyutai/pocket-tts` para adaptarlo al turco.

La innovación técnica destacable es su eficiencia computacional: el modelo puede generar audio más rápido que el tiempo real en una sola hebra de CPU (aproximadamente 5 veces) y unas 20 veces en GPU. Además, soporta streaming con una latencia inicial de aproximadamente 0,4 segundos para la primera llamada y menos de 0,1 segundos por fragmento posterior en CPU. El modelo incorpora clonación de voz a partir de unos pocos segundos de audio y control de emociones mediante etiquetas en el texto de entrada.

## Capacidades

- Síntesis de voz en turco con salida mono a 24 kHz.
- Clonación de voz a partir de una grabación corta de unos pocos segundos.
- Seis voces integradas: `female_1`, `female_2`, `female_3`, `male_1`, `male_2` y `male_3`, con características descritas (energética, cálida, segura, narrador, etc.).
- Control de emociones mediante cinco etiquetas: `mutlu` (feliz), `üzgün` (triste), `kızgın` (enfadado), `şaşkın` (sorprendido) y `sakin` (calmado).
- Generación en streaming con fragmentos de audio de baja latencia.
- Funcionamiento sin conexión a internet una vez descargado el modelo.
- No dispone de capacidades de visión, audio de entrada (salvo la referencia de voz para clonación) ni razonamiento multimodal.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en turco con tono calmado (`sakin`) para gestionar interacciones de voz en centros de contacto, funcionando en CPU sin necesidad de GPU dedicada.
- Audiolibros y narración: la voz `male_1` de estilo narrador y el control de emociones permiten generar lecturas de textos largos con variaciones expresivas, procesando el texto por frases para mantener la coherencia.
- Sistemas de megafonía y avisos: integración en aplicaciones de transporte, comercio o administración pública para anunciar horarios, precios o avisos en turco con pronunciación clara de números y fechas (el paquete convierte números a palabras automáticamente).
- Asistentes de voz embebidos: al ejecutarse en una sola hebra de CPU a velocidad superior al tiempo real, es adecuado para dispositivos con recursos limitados como Raspberry Pi o sistemas IoT que necesiten TTS en turco sin conexión.
- Clonación de voz para accesibilidad: usuarios que hayan perdido la voz pueden grabar unos segundos de referencia y generar mensajes personalizados con su propia voz.
- Generación de contenido para vídeo y pódcast: producción de locuciones en turco con emociones controladas para creadores de contenido que necesiten múltiples voces sin coste de licencia por uso comercial (CC-BY-4.0).
- Pruebas de accesibilidad y prototipado: desarrollo de interfaces de voz para aplicaciones en turco durante fases de prototipado, aprovechando el bajo requisito de hardware y la licencia permisiva.

## Benchmarks y rendimiento

La model card menciona una evaluación comparativa con ocho sistemas de código abierto con soporte de turco: FreyaTTS-small, Piper (`tr_TR-dfki-medium`), MMS-TTS, VoxCPM2, Trendyol-TTS, Chatterbox Multilingual, Qwen3-TTS 0.6B Turkish y XTTS-v2. Se utilizaron dos conjuntos de prueba públicos: Freya-TR-Eval (T1, 495 frases de conversación cotidiana) y FLEURS turco (T2, 200 frases de lectura extensa). La métrica WER se calculó con Whisper large-v3 sobre audio limitado a 8 kHz, y las mediciones de velocidad se realizaron en una RTX 5090.

Sin embargo, los valores numéricos concretos de la tabla comparativa no están disponibles en la información proporcionada; solo se incluye una referencia a una figura (`fig2_speed_vs_wer.png`) sin los datos tabulados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 110 millones de parámetros y 440 MB de descarga, la inferencia en GPU requiere muy poca memoria (del orden de 1-2 GB incluyendo overhead, estimación no confirmada en la documentación).
- GPU recomendadas: la model card menciona mediciones en una RTX 5090 (aproximadamente 20 veces más rápido que el tiempo real). No se especifican otras GPU.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo es viable en GPU de consumo, aunque no se detallan modelos concretos.
- Ejecución en CPU: sí, funciona en una sola hebra de CPU a aproximadamente 5 veces el tiempo real, lo que permite su uso en dispositivos sin GPU.
- Opciones de despliegue: paquete Python `pocket-tts-turkish` (recomendado), biblioteca `pocket-tts` de Kyutai, interfaz de línea de comandos `pocket-tts-turkish generate`, y demo en Hugging Face Spaces.
- Latencia y throughput: en streaming, la primera llamada tarda aproximadamente 0,4 segundos en preparar el audio y el primer fragmento está listo en menos de 0,1 segundos en una sola hebra de CPU; el resto de fragmentos se generan a velocidad superior al tiempo real.

## Comparativa con modelos similares

La model card cita ocho sistemas comparables con soporte de turco, pero no proporciona los valores numéricos de la comparación en el texto disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS Türkçe | ~110 M (con códec) | no disponible | no disponible (datos en figura) | CC-BY-4.0 | Hugging Face, GitHub, demo |
| FreyaTTS-small | no disponible | no disponible | no disponible | no disponible | no disponible |
| Piper (tr_TR-dfki-medium) | no disponible | no disponible | no disponible | no disponible | no disponible |
| MMS-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |
| VoxCPM2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Trendyol-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |
| Chatterbox Multilingual | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3-TTS 0.6B Turkish | ~0,6 B | no disponible | no disponible | no disponible | no disponible |
| XTTS-v2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta turco; no está entrenado para otros idiomas.
- Las voces integradas son sintéticas y diseñadas a partir de descripciones textuales, no son grabaciones de personas reales; su uso debe respetar las implicaciones éticas de la síntesis de voz.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.
- La model card advierte que, al usar directamente la biblioteca `pocket-tts` sin el paquete `pocket-tts-turkish`, es necesario escribir los números como palabras, generar las frases una a una, empezar cada frase en minúscula y usar una referencia de voz con pausas entre palabras; el paquete automatiza estas tareas.
- No se dispone de información sobre sesgos del modelo, tasas de alucinación (en TTS, errores de pronunciación o omisión de texto) ni límites máximos de longitud de texto por generación.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor original (wite-tech) y mantener la licencia.
- El repositorio de VeriPazarı es un archivo con documentación traducida al turco del modelo original de wite-tech; conviene verificar que los pesos y la configuración coinciden con el repositorio original.
- No hay información sobre cuantizaciones disponibles ni sobre el rendimiento en hardware distinto de la RTX 5090 y CPU de un solo hilo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/pocket-tts-turkish
- Repositorio original del modelo: https://huggingface.co/wite-tech/pocket-tts-turkish
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wite-tech/pocket-tts-turkish
- Repositorio GitHub (paquete y CLI): https://github.com/witetech/pocket-tts-turkish
- Plataforma VeriPazarı: https://veripazari.com.tr
- Paper de referencia (arXiv): https://arxiv.org/abs/2509.06926
