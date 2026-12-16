# SebastianBodza/Kartoffel-TinyVoca-v0.1

## Resumen

Kartoffel-TinyVoca-v0.1, apodado "Drillinge", es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza como el miembro ultraligero de la familia Kartoffel de TTS alemán, que también incluye Kartoffel-1B, Kartoffel_Orpheus-3B, Kartoffelbox y Kartoffelbox_Turbo. El modelo resuelve la síntesis de voz en dispositivo (on-device) con un consumo mínimo de recursos: empaqueta 74 voces alemanas distintas en apenas 6,80 millones de parámetros (25,97 MB en safetensors) y sintetiza a 15,7 veces tiempo real en un único hilo de CPU en PyTorch puro, sin necesidad de GPU.

Su relevancia técnica reside en la arquitectura anti-metálica: sustituye los vocoders de tasa de trama estándar (93,75 Hz), cuya frecuencia de trama choca directamente con las frecuencias fundamentales de voces masculinas graves (70-115 Hz), por un vocoder NSF-iSTFTNet a 3000 Hz con activaciones FastSnakeBeta, un FastSineGen de 1 canal con compuerta de energía y soft-voicing continuo de extremo a extremo. El resultado es una síntesis limpia sin el característico timbre metálico, con UTMOS de 4,20 en voces masculinas graves y 4,24 en voces femeninas, igualando o superando la referencia de estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone acústico (4,77M params) + vocoder NSF-iSTFTNet (2,03M params), con activaciones FastSnakeBeta, FastSineGen de 1 canal con compuerta de energía y soft-voicing continuo |
| Parámetros totales | 6.799.144 (6,80M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; el contexto lo determina la longitud del texto de entrada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (25,97 MB), rama `baseline` con baseline cepstral de 74 hablantes (4,56M params, 17,5 MB) |
| Frecuencia de muestreo | 24 kHz |
| Voces | 74 voces alemanas: 26 femeninas (f01-f32), 25 masculinas (m02-m32, incluidas graves/rasposas) y 23 de estudio/narrador (s01-s23) |
| Velocidad | 15,7x tiempo real en 1 hilo de CPU (RTF = 0,0638); 6,6 s de audio en 421 ms |

## Arquitectura y entrenamiento

El modelo combina un backbone acústico de 4,77M parámetros con un vocoder NSF-iSTFTNet de 2,03M parámetros. La innovación principal es la tasa de trama del vocoder: en lugar de los 93,75 Hz habituales (que generan batidos metálicos al interferir con las frecuencias fundamentales graves de 70-115 Hz), emplea una tasa de 3000 Hz con `ups=(8,4)` e iSTFT con `n_fft=32, hop=8`. Además, incorpora activaciones FastSnakeBeta, un generador sinusoidal (FastSineGen) de 1 canal con compuerta de energía y soft-voicing continuo de extremo a extremo para evitar artefactos metálicos.

El entrenamiento se realizó sobre 869 horas de voz alemana curada (553.173 enunciados) repartidas entre los 74 hablantes. No se dispone de información sobre el uso de RLHF, DPO ni de la composición detallada del dataset más allá del total de horas y enunciados. La rama `baseline` del repositorio aloja la versión cepstral original de 74 hablantes (4,56M params, 17,5 MB, 55,5x tiempo real en 1 hilo de CPU) previa a la actualización anti-metálica con NSF-iSTFTNet.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán a 24 kHz con 74 voces distintas.
- Voces diferenciadas por estilo: 26 femeninas (f01-f32), 25 masculinas (m02-m32, incluidas graves y rasposas) y 23 de estudio/narrador (s01-s23).
- Síntesis limpia sin timbre metálico gracias a la arquitectura NSF-iSTFTNet anti-metálica.
- Inferencia en CPU pura (PyTorch) sin GPU, a 15,7x tiempo real en un solo hilo.
- Capacidad de prosodia orientada al alemán ("German-First Prosody").
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada; es un modelo exclusivamente TTS.
- No se menciona soporte multilingüe: el modelo es solo alemán.

## Casos de uso

- **Síntesis de voz en dispositivos sin GPU**: el modelo sintetiza 6,6 s de audio en 421 ms en un único hilo de CPU, lo que lo hace adecuado para aplicaciones de escritorio, Raspberry Pi o sistemas embebidos donde no hay GPU disponible.
- **Lectores de pantalla y accesibilidad en alemán**: con 74 voces y 25,97 MB de pesos, puede integrarse en lectores de pantalla o aplicaciones de accesibilidad que necesiten voces variadas sin ocupar espacio en disco ni requerir aceleración por hardware.
- **Narración de contenido y audiolibros**: las 23 voces de estudio/narrador (s01-s23) permiten generar narraciones con prosodia cuidada para artículos, noticias o audiolibros en alemán, con la voz s01 de presentador de noticias como ejemplo documentado.
- **Asistentes de voz locales y privados**: al ejecutarse completamente en CPU y en local, permite construir asistentes de voz en alemán que no envían texto a la nube, cumpliendo requisitos de privacidad.
- **Generación de audio para prototipado y pruebas**: su reducido tamaño (25,97 MB) y velocidad permiten iterar rápidamente en pipelines de desarrollo de aplicaciones de voz, generando muestras de prueba con distintas voces sin coste de GPU.
- **Integración en aplicaciones web o móviles con backend ligero**: el bajo consumo de CPU y memoria permite servir síntesis de voz desde contenedores pequeños o servidores modestos, con latencia baja (RTF 0,0638) para respuestas casi en tiempo real.
- **Locución de noticias y boletines**: la voz s01 (presentador de noticias) está pensada para la generación de resúmenes informativos hablados, como se muestra en los ejemplos de la model card.

## Benchmarks y rendimiento

Evaluado sobre un conjunto de test alemán hold-out de 36 frases, centrado en voces masculinas graves/rasposas (m07, m10, m14, m22, m32) y femeninas (f01, f29, f3...). La información disponible solo incluye los valores de UTMOS mencionados en la model card:

| Métrica | Valor |
|---|---|
| UTMOS (voces masculinas graves/rasposas) | 4,20 |
| UTMOS (voces femeninas) | 4,24 |
| RTF (1 hilo CPU) | 0,0638 (15,7x tiempo real) |
| Tiempo de síntesis (6,6 s de audio) | 421 ms en 1 hilo CPU |

No se han publicado resultados completos de benchmarks (tabla completa del hold-out, comparativas con otros modelos TTS) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo pesa 25,97 MB en safetensors y se ejecuta en CPU en PyTorch puro.
- **GPU recomendadas**: no aplica; el modelo está diseñado para CPU. Cualquier GPU podría ejecutarlo, pero no es necesario.
- **Cabe en consumer GPU**: sí, con enorme margen (25,97 MB), aunque su diseño es para CPU.
- **Opciones de despliegue**: PyTorch (implementación de referencia); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a TTS). El repositorio incluye la rama `baseline` para la versión cepstral previa.
- **Latencia y throughput**: 421 ms para 6,6 s de audio en 1 hilo de CPU (15,7x tiempo real, RTF 0,0638). La versión baseline alcanza 55,5x tiempo real en 1 hilo de CPU.
- **Memoria RAM**: no se especifica; el tamaño del modelo (25,97 MB) sugiere requisitos muy bajos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-v0.1 | 6,80M | No disponible | UTMOS 4,20-4,24; 15,7x RT en 1 hilo CPU | CC-BY-4.0 | Hugging Face (SebastianBodza) |
| Kartoffel-TinyVoca baseline (rama `baseline`) | 4,56M | No disponible | 55,5x RT en 1 hilo CPU; sin arquitectura anti-metálica | CC-BY-4.0 | Hugging Face (mismo repo, rama `baseline`) |
| Kartoffel-1B | No disponible | No disponible | No disponible | No disponible | Familia Kartoffel (mencionada en la model card) |
| Kartoffel_Orpheus-3B | No disponible | No disponible | No disponible | No disponible | Familia Kartoffel (mencionada en la model card) |
| Kartoffelbox / Kartoffelbox_Turbo | No disponible | No disponible | No disponible | No disponible | Familia Kartoffel (mencionada en la model card) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los otros miembros de la familia Kartoffel ni de modelos TTS comparables externos en la información proporcionada.

## Limitaciones y advertencias

- **Solo alemán**: el modelo está entrenado exclusivamente para alemán (idioma `de`); no soporta otros idiomas.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero un modelo TTS puede producir pronunciaciones incorrectas o prosodia inadecuada en textos fuera de dominio, siglas, números o extranjerismos no vistos en entrenamiento.
- **Sesgos**: no se documentan sesgos específicos, pero al estar entrenado con 74 voces concretas, la diversidad de acentos, edades y registros puede ser limitada.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia en los productos derivados.
- **Caveat de producción**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que su madurez y validación en producción son limitadas; la documentación de benchmarks es parcial (solo UTMOS y RTF).
- **Longitud de contexto**: no se especifica la longitud máxima de texto de entrada; textos muy largos podrían requerir fragmentación.
- **Calidad de audio**: los valores UTMOS (4,20-4,24) son buenos pero no se comparan con referencias externas en la información disponible; la evaluación se limita a 36 frases hold-out.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1
- Rama baseline: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/tree/baseline
- Ejemplos de audio (m10): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/resolve/main/examples/m10_male_deep.wav
- Ejemplos de audio (f01): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/resolve/main/examples/f01_female_clear.wav
- Ejemplos de audio (s01): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/resolve/main/examples/s01_news_anchor.wav
- Imagen del modelo: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1/resolve/main/kartoffel.webp
