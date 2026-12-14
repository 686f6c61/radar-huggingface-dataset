# strangelab/BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed

## Resumen

BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed es una cuantización mixta Q8/F16 del modelo BS-RoFormer de eliminación de reverberación de sala, publicada por el usuario strangelab sobre el modelo base de thepatch. Se trata de un modelo de audio-a-audio especializado en dereverberación de voz: recibe una grabación mono con eco de sala y devuelve una versión seca, sin la cola de reverberación. No es un modelo de lenguaje, sino una red de separación de fuentes basada en la arquitectura RoFormer con 29,4 millones de parámetros.

La relevancia de esta ficha concreta está en la compresión: el autor reduce el peso de 117,80 MB (F32) a 37,82 MB manteniendo la misma calidad de salida medida en SI-SDR de voz (3,176 dB en las cuatro grabaciones de referencia, idéntico a F32 y F16). Está empaquetado en formato GGUF y pensado para ejecutarse con la herramienta stems.cpp en Apple Silicon mediante Metal, lo que permite procesar audio en un Mac sin GPU dedicada.

El modelo no soporta texto, código ni razonamiento: su única tarea es la supresión de reverberación en voz hablada a 44,1 kHz mono. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atención rotatoria para separación de fuentes de audio) |
| Parametros totales | 29.437.446 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por segmentos; segmentación por defecto en stems.cpp) |
| Tipos de cuantizacion | Mezcla Q8 y F16 (matrices Q8, resto F16); existe versión F32 y conversión F16 |
| Idiomas soportados | no disponibles (procesa voz independientemente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de entrada | 44,1 kHz mono |
| Tamaño del archivo | 37,82 MB (mixed Q8/F16) |
| Modelo base | thepatch/bs-roformer-dereverb-room-GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BS-RoFormer, un transformer con atención rotatoria (rotary positional embeddings) adaptado a la separación de fuentes de audio. En este caso, la tarea concreta es la dereverberación: separar la señal seca de voz de la componente de reverberación de sala. El modelo base del que deriva es thepatch/bs-roformer-dereverb-room-GGUF, y esta publicación es únicamente una recuantización del mismo, no un reentrenamiento.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de audio ni si se aplicaron técnicas de ajuste fino como RLHF o DPO, ya que la model card se centra en la evaluación de la cuantización y no en el proceso de entrenamiento. La innovación técnica de esta publicación es la estrategia de cuantización mixta: se cuantizan a Q8 las matrices de pesos y se mantienen en F16 el resto de tensores, logrando una reducción del 67,9 % frente a F32 y del 36,0 % frente a F16 con una diferencia máxima de 0,2164 dB en SI-SDR de voz en las dos muestras reservadas.

## Capacidades

- Dereverberación de voz: elimina la cola de reverberación de sala de grabaciones mono a 44,1 kHz.
- Salida estéreo duplicada: el programa de referencia escribe la misma señal procesada en ambos canales.
- Procesamiento por segmentos con solapamiento mediante stems.cpp, con segmentación por defecto.
- Ejecución en Apple Silicon mediante Metal (probado en Apple M4).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas ni visión.
- No dispone de modo thinking ni capacidades multimodales más allá del audio.
- El idioma de la voz es irrelevante para el procesamiento; no hay soporte multilingüe en sentido lingüístico.

## Casos de uso

- Limpieza de podcast grabados en salas con eco: el modelo reduce la reverberación antes de la mezcla final, mejorando la inteligibilidad; en las pruebas, el SI-SDR de voz frente a la referencia de micrófono de solapa pasó de −6,418 dB (sin tratar) a 3,176 dB de mediana en cuatro grabaciones.
- Postproducción de voz para vídeo en interiores: se aplica sobre pistas de voz con reverberación natural de habitación y se obtiene una señal más seca para insertar reverberación artificial controlada en la mezcla.
- Preparación de datos de entrenamiento para ASR: la dereverberación previa puede mejorar la transcripción de grabaciones reverberadas, aunque el autor advierte que no se ha validado esta cadena completa.
- Reuniones y videoconferencias grabadas: limpieza de audio de micrófonos de sala antes de transcribir o archivar, ejecutable localmente en un Mac sin subir el audio a la nube.
- Restauración de archivos de audio domésticos: recuperación de grabaciones de voz con eco de habitación en entornos sin tratamiento acústico.
- Evaluación de cadenas de mejora de voz en investigación: el modelo sirve como etapa de dereverberación dentro de pipelines de speech enhancement, con la ventaja de un tamaño de 37,82 MB que facilita su distribución y despliegue en dispositivos.
- Prototipado en Apple Silicon: desarrolladores que quieran integrar dereverberación en una app de macOS pueden usar stems.cpp con Metal y este GGUF sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). La comparación mide la salida del modelo mixto frente a la salida F32 del mismo modelo, no la calidad absoluta de la dereverberación.

| Metrica | Valor |
|---|---|
| Muestras de audio evaluadas | 9 (4 grabaciones de micrófono y 5 extractos de PodcastMix) |
| Muestras reservadas para selección de precisión | 2 |
| Descarga F32 | 117.804.928 bytes (117,80 MB) |
| Conversión F16 | 59.145.600 bytes (59,15 MB) |
| Mezcla Q8 y F16 | 37.824.000 bytes (37,82 MB) |
| Reducción de peso frente a F32 | 67,9 % |
| Reducción de peso frente a F16 | 36,0 % |
| SNR de salida mínimo frente a F32 (todas las muestras) | 40,908 dB |
| SNR de salida mínimo frente a F32 (dos muestras reservadas) | 44,254 dB |
| Mayor cambio absoluto en SI-SDR de voz frente a F32 (muestras reservadas) | 0,2164 dB |
| Tiempo total F32 en M4 Metal | 158,77 s |
| Tiempo total F16 en M4 Metal | 154,92 s |
| Tiempo total mixto en M4 Metal | 155,58 s |
| SI-SDR de voz mediano frente a solapa, F32 | 3,176 dB |
| SI-SDR de voz mediano frente a solapa, F16 | 3,176 dB |
| SI-SDR de voz mediano frente a solapa, mixto | 3,176 dB |
| SI-SDR de voz mediano sin tratar frente a solapa | −6,418 dB |

Desglose por clip (SNR de salida frente a F32 y SI-SDR de voz):

| Clip | SNR vs F32 (dB) | SI-SDR F32 (dB) | SI-SDR mixto (dB) |
|---|---:|---:|---:|
| Charlie_01 | 47,25 | 2,833 | 2,830 |
| Sarah_01 | 45,86 | 3,519 | 3,521 |
| Charlie_02 | 46,70 | 2,717 | 2,716 |
| Sarah_02 | 47,86 | 4,202 | 4,198 |
| pod4 | 46,94 | −13,299 | −13,296 |
| pod8 | 40,91 | −31,706 | −31,785 |
| pod16 | 50,01 | 10,358 | 10,424 |
| pod10 | 45,71 | −26,354 | −26,570 |
| pod17 | 44,25 | −7,599 | −7,593 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de dereverberación en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 37,82 MB en disco y es lo bastante pequeño para caber en memoria unificada de cualquier Mac moderno.
- GPU recomendadas: Apple Silicon con Metal (probado en Apple M4). No se han probado otros dispositivos según el autor.
- Cabe en GPU de consumo: sí, por tamaño; la limitación real es la disponibilidad de la herramienta stems.cpp con soporte Metal, no la memoria.
- Opciones de despliegue: stems.cpp (compilado con `-DSTEMS_METAL=ON`), disponible en el repositorio de GitHub enlazado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: 155,58 s para 64,8 segundos de audio de entrada en 9 extractos con Apple M4 Metal, incluyendo carga y escritura de salida por comando. El tiempo es prácticamente idéntico entre F32 (158,77 s), F16 (154,92 s) y mixto (155,58 s), por lo que la cuantización no aporta mejora de velocidad, solo de tamaño.
- Requisitos de software: CMake, Git, FFmpeg y Hugging Face CLI.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed (este) | 29,4 M | 37,82 MB | Dereverberación de voz | GPL-3.0 | Hugging Face, GGUF |
| thepatch/bs-roformer-dereverb-room-GGUF (base) | 29,4 M | 117,80 MB (F32) | Dereverberación de voz | GPL-3.0 | Hugging Face, GGUF |
| Conversión F16 del base | 29,4 M | 59,15 MB | Dereverberación de voz | GPL-3.0 | Conversión local, no publicada como repo |
| Modelos de dereverberación alternativos | no disponible | no disponible | Dereverberación | no disponible | no disponible |

La comparativa se limita al propio linaje del modelo porque la información proporcionada no incluye otros modelos de dereverberación con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El test de calidad es pequeño: 9 extractos, 4 grabaciones reales de 2 hablantes y 5 extractos de PodcastMix con reverberación añadida. El propio autor indica que no puede establecer preferencia de escucha.
- En una cámara de eco simulada, todas las versiones (F32, F16 y mixta) empeoraron la puntuación de referencia. El autor recomienda conservar el audio original y comprobar el resultado.
- Una voz ya seca puede alterarse al pasar por el modelo.
- El programa de referencia solo se probó con WAV mono a 44,1 kHz; no se probaron otros dispositivos ni contenido estéreo.
- La salida se escribe duplicada en ambos canales, no como estéreo real.
- Este archivo no sustituye al modelo dentro de Gary ni de UVR; está pensado para stems.cpp.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden impedir su integración en productos propietarios; revisar antes de uso comercial.
- No hay datos publicados sobre sesgos por tipo de voz, idioma, acento o género; el rendimiento podría variar según las condiciones acústicas y el hablante.
- Riesgo de artefactos o sobreprocesado en grabaciones con reverberación muy baja o con ruido de fondo distinto de la reverberación.
- El modelo no verifica ni corrige otros problemas de audio (ruido de fondo, clipping, DC offset); solo aborda la reverberación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed
- Modelo base: https://huggingface.co/thepatch/bs-roformer-dereverb-room-GGUF
- Repositorio stems.cpp (commit fijado): https://github.com/betweentwomidnights/stems.cpp/tree/6b0d3db0382e2647d02d9a79e9b1b461d838766d
- Audio de ejemplo (anvuew/dereverb_room): https://huggingface.co/anvuew/dereverb_room/resolve/0b85f5b80b7f779b2dfe80f33a1b35b38af9376d/example/input.flac
- Paper Personalized Dereverberation of Speech: https://dereverb.github.io/
- Dataset PodcastMix: https://zenodo.org/records/5597047
- Web Audio samples (reverberación sintética): https://github.com/GoogleChromeLabs/web-audio-samples
