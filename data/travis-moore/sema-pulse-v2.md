# travis-moore/sema-pulse-v2

## Resumen

Sema Pulse v2 es un modelo de clasificacion de emociones en voz (speech emotion recognition) desarrollado por Angelo Asante bajo el paraguas de Sema (semaink.com). Se construye sobre una arquitectura wav2vec2 de tipo transformer con 315.702.662 parametros y se distribuye en formato safetensors a traves de la libreria transformers, lo que permite integrarlo directamente en pipelines de audio-classification. El modelo clasifica seis emociones (happy, sad, neutral, angry, surprised, fearful) a partir de unos pocos segundos de habla y declara soporte para doce idiomas, con especial enfasis en lenguas africanas de bajos recursos (sw, yo, ha, am, zu, ak) ademas de en, fr, es, pt, de e it.

Su relevancia actual radica en el nicho que ocupa: la mayoria de los sistemas SER comerciales estan entrenados casi exclusivamente sobre corpus de habla occidental (RAVDESS, IEMOCAP, etc.), mientras que Sema Pulse v2 se posiciona explicitamente como un motor cross-lingual orientado a agentes de voz y analitica conversacional en mercados africanos. La model card es inusualmente honesta respecto a sus limitaciones, documentando dos confounds criticos: la musica de fondo fuerte puede sobrescribir la emocion percibida (de 6/6 a 3/6 en las pruebas del autor) y el habla gritada se confunde sistematicamente con anger (dos clips gritados, uno neutral y otro happy, clasificados como angry con 0.96 y 0.82 de confianza).

La licencia es propietaria ("sema-internal", license: other), lo que condiciona seriamente su uso en produccion comercial sin acuerdo previo con el titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer para audio) |
| Parametros totales | 315.702.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de "unos pocos segundos" segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, es, pt, de, it, sw, yo, ha, am, zu, ak |
| Licencia | other / sema-internal (propietaria) |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Numero de clases | 6 (happy, sad, neutral, angry, surprised, fearful) |
| Tamano del repositorio | 1.3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura wav2vec2, un transformer preentrenado de forma auto-supervisada sobre audio crudo que aprende representaciones del habla directamente desde la forma de onda. Sobre ese backbone se anade una cabeza de clasificacion de audio que produce las seis etiquetas emocionales. No se han publicado en la informacion disponible detalles sobre el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado convencional.

La model card menciona de forma explicita que el modelo tuvo un "label teacher", emotion2vec+ large (huggingface.co/emotion2vec/emotion2vec_plus_large), lo que sugiere una estrategia de destilacion o pseudo-etiquetado: el modelo grande actua como profesor generando etiquetas sobre datos no anotados, y Sema Pulse v2 se entrena para reproducir esas etiquetas. El autor senala que ambos modelos obtienen 6/6 en el conjunto de prueba controlado de clips TTS sinteticos, lo que es consistente con esa relacion profesor-alumno. No se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de emociones en voz en seis clases: happy, sad, neutral, angry, surprised, fearful.
- Funcionamiento cross-lingual declarado sobre doce idiomas, con cobertura de lenguas africanas de bajos recursos (swahili, yoruba, hausa, amharico, zulu, akan) junto a ingles, frances, espanol, portugues, aleman e italiano.
- Procesamiento de segmentos cortos de habla (unos pocos segundos), adecuado para analisis por turnos en conversaciones.
- Salida con puntuacion de confianza por clase, lo que permite filtrar predicciones de baja certeza en produccion.
- Integracion nativa con la libreria transformers y el pipeline audio-classification.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio generativo ni modo de razonamiento extendido (thinking). Es un modelo puramente discriminativo de clasificacion.

## Casos de uso

- Analitica de centros de llamadas: procesar los turnos del cliente en tiempo real o en post-procesado para etiquetar el estado emocional de cada llamada. La ventana corta del modelo encaja con segmentos de unos pocos segundos, y la salida con confianza permite descartar predicciones dudosas antes de agregar metricas.
- Agentes de voz con enrutamiento emocional: integrar el modelo como modulo previo a un LLM conversacional para detectar frustracion o enfado y escalar la llamada a un operador humano. Es especialmente util en mercados africanos donde los modelos SER genericos tienen cobertura pobre.
- Moderacion de contenido en audio: detectar agresividad o angustia en grabaciones de usuario subidas a plataformas, usando la clase angry y fearful como senales de alerta. Requiere calibrar el umbral porque la model card advierte que el grito se confunde con anger.
- Investigacion en linguistica afectiva comparada: analizar corpus multilingues (por ejemplo, comparar prosodia emocional en swahili frente a ingles) aprovechando que el modelo declara soporte para doce idiomas con una unica cabeza de clasificacion.
- Evaluacion de calidad en doblaje y locucion: verificar que una locucion TTS o doblada transmite la emocion pretendida (happy, sad, neutral) comparando la etiqueta esperada con la prediccion del modelo, siempre que el audio este limpio y sin musica.
- Sistemas de accesibilidad y salud mental: monitorizar sesiones de voz en aplicaciones de apoyo emocional para detectar cambios de estado de animo, con las cautelas de privacidad y sesgo que se detallan mas abajo.
- Analisis de escenas audiovisuales: etiquetar la emocion vocal de personajes en contenido de video, aunque en este caso la musica de fondo fuerte degrada la precision segun las pruebas del propio autor (de 6/6 a 3/6), por lo que habria que preprocesar con separacion de fuentes.

## Benchmarks y rendimiento

La model card publica resultados cross-corpus (evaluacion sobre audio de dominio distinto al de entrenamiento). Solo se muestran dos filas completas en la informacion disponible:

| Benchmark | Idioma | Tipo de audio | Accuracy | Macro-F1 |
|---|---|---|---|---|
| RAVDESS | Ingles | estudio limpio (actuado) | 57% | 0.53 |
| ASED | Amharico | (datos no disponibles en la informacion proporcionada) | no disponible | no disponible |

Ademas, el autor reporta una prueba controlada con seis clips TTS sinteticos (uno por clase) en la que el modelo acierta 6/6 con confianzas entre 0.71 y 0.96. Esta prueba no es un benchmark de habla humana y el propio autor lo advierte explicitamente. Tambien documenta experimentos de confound:

| Condicion | Aciertos sobre 6 clips |
|---|---|
| Habla limpia | 6/6 |
| Con musica cinematografica de fondo | 6/6 (confianza reducida en happy y neutral) |
| Con musica de fondo fuerte | 3/6 (happy, surprised y angry colapsan hacia sad) |

No se han publicado resultados de benchmarks adicionales (IEMOCAP, MELD, CREMA-D, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1.3 GB de pesos mas overhead de activaciones, del orden de 1.5-2 GB en total.
- En fp16/bf16: alrededor de 0.7-1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve, incluidas RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida. Para despliegue en servidor, A100, H100 o L4 son mas que suficientes y permitiran procesar lotes grandes de audio en paralelo.
- Cabe holgadamente en GPU consumer y en CPU (la inferencia en CPU es viable para audio de pocos segundos, aunque el throughput sera menor).
- Opciones de despliegue: transformers con pipeline audio-classification, y potencialmente exportacion a ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no aplican a un clasificador de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sema Pulse v2 | 315.7 M | segmentos de audio de pocos segundos | RAVDESS 57% acc / 0.53 F1; 6/6 en clips TTS sinteticos | sema-internal (propietaria) | Hugging Face, 49 descargas |
| emotion2vec+ large | no disponible en la informacion | no disponible | 6/6 en el mismo set de clips TTS segun la model card | no disponible | Hugging Face (emotion2vec/emotion2vec_plus_large) |
| wav2vec2-base (backbone generico) | ~95 M | audio de hasta ~10 s | no es un clasificador de emociones por si mismo | MIT/Apache segun variante | Hugging Face |

La comparativa mas directa es con emotion2vec+ large, que actua como profesor del modelo y obtiene los mismos 6/6 en el set controlado. No hay datos suficientes en la informacion proporcionada para comparar accuracy en RAVDESS u otros corpus con alternativas como WavLM-based SER o modelos de speechbrain.

## Limitaciones y advertencias

- Licencia propietaria "sema-internal" (license: other): no se concede uso comercial explicito. Cualquier despliegue en produccion requiere contacto con el titular.
- Confound de musica de fondo: con musica fuerte, la prediccion sigue la emocion de la musica en lugar de la del hablante. En las pruebas del autor la precision cae de 6/6 a 3/6 y las emociones sutiles (happy, neutral, surprised) son las primeras en degradarse.
- Confound de grito: el habla gritada se clasifica como angry independientemente de la emocion real (neutral gritado -> angry 0.96; happy gritado -> angry 0.82). Esto afecta especialmente a corpus como ACE, donde la actuacion es proyectada y ruidosa.
- Sesgo hacia emociones de alta activacion: fearful, sad y angry son mas robustas que happy, surprised y neutral.
- Rendimiento modesto en evaluacion cross-corpus real: 57% de accuracy y 0.53 de macro-F1 en RAVDESS, muy por debajo de lo que sugieren las pruebas sinteticas.
- Riesgo de alucinacion de clase: al ser un clasificador, siempre devuelve una de las seis etiquetas aunque el audio no contenga emocion clara; es imprescindible usar los umbrales de confianza.
- Cobertura idiomatica declarada pero no validada: la model card solo muestra benchmarks en ingles y amharico; no hay datos publicados para el resto de los diez idiomas.
- Sin informacion sobre sesgos demograficos (genero, edad, acento) ni sobre el dataset de entrenamiento, lo que impide auditar su comportamiento en poblaciones diversas.
- Repositorio con muy poca traccion (49 descargas, 0 likes) y creado en noviembre de 2026, lo que limita la evidencia externa sobre su calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/sema-pulse-v2
- Organizacion Sema: https://semaink.com
- Autor: https://angeloasante.com
- Modelo profesor (emotion2vec+ large): https://huggingface.co/emotion2vec/emotion2vec_plus_large
- Clips de muestra limpios: https://huggingface.co/travis-moore/sema-pulse-v2/resolve/main/samples_clean/happy.mp3 (y equivalentes para sad, neutral, angry, surprised, fearful)
- Clips de confound (musica y grito): https://huggingface.co/travis-moore/sema-pulse-v2/resolve/main/samples_confound/happy_clean.mp3, happy_loudmusic.mp3, shout_neutral.mp3, shout_happy.mp3
- Graficas de confound: https://huggingface.co/travis-moore/sema-pulse-v2/resolve/main/assets/confound_gradient.png y music_spectrograms.png
- Paper de wav2vec2 (referencia de arquitectura): no disponible en la informacion proporcionada
- Repositorio de codigo o demo adicional: no disponible en la informacion proporcionada
