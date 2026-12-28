# strangelab/BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed

## Resumen

BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed es una cuantización mixta Q8/F16 del modelo BS-RoFormer Dereverb Room en formato GGUF, publicada por el usuario strangelab. El modelo original, desarrollado en el ecosistema de BS-RoFormer (Band-Split RoFormer), resuelve un problema concreto de procesado de audio: la eliminación de reverberación de sala (room echo) en grabaciones de voz mono, una tarea de mejora de voz y separación de fuentes de audio. La versión cuantizada reduce el tamaño de los pesos de 117,80 MB (F32) a 37,82 MB, un 67,9 % menos, manteniendo una salida prácticamente idéntica a la del modelo en precisión completa.

El modelo cuenta con 29.437.446 parámetros según los metadatos del Hub y está diseñado para ejecutarse con el motor stems.cpp sobre Apple Silicon mediante Metal. La relevancia de esta ficha radica en que demuestra que es posible desplegar un modelo de dereverberación de voz de calidad de producción en un Mac consumer con una huella de memoria muy reducida y sin pérdida medible de calidad (SNR mínimo frente a F32 de 40,908 dB en el conjunto completo y 44,254 dB en las dos muestras de retención).

La publicación incluye una metodología de evaluación transparente: nueve extractos de audio (cuatro grabaciones de micrófono y cinco extractos de PodcastMix) ejecutados en un Apple M4 con Metal, con dos extractos reservados para validar la precisión elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer) para separación de fuentes y dereverberación de audio |
| Parametros totales | 29.437.446 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Mixta Q8 y F16 (matrices en Q8, resto en F16); también disponible F32 y F16 locales |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (stems.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en BS-RoFormer, una arquitectura de transformer con band-split pensada para separación de fuentes de audio y aplicada aquí a la tarea de dereverberación de voz. El modelo base es thepatch/bs-roformer-dereverb-room-GGUF, del que esta versión es una cuantización. Los parámetros totales ascienden a 29.437.446, lo que lo sitúa en la categoría de modelos de audio ligeros aptos para inferencia en dispositivos de gama consumer.

La cuantización mixta Q8/F16 mantiene las matrices más sensibles en F16 y comprime el resto a Q8, logrando una reducción del 67,9 % frente a F32 y del 36,0 % frente a una conversión F16 completa, con un impacto mínimo en la calidad de salida: el SNR mínimo frente a F32 es de 40,908 dB en los nueve extractos y de 44,254 dB en los dos de retención, con un cambio máximo absoluto en speech SI-SDR de 0,2164 dB. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o el proceso de ajuste (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Eliminación de reverberación de sala (dereverberación) en grabaciones de voz mono.
- Mejora de voz (speech enhancement) mediante reducción de eco y efecto de sala.
- Separación de fuentes de audio con foco en la extracción de voz seca (stem "noreverb").
- Procesado de audio a audio (pipeline audio-to-audio) con salida en WAV mono a 44,1 kHz.
- Ejecución en Apple Silicon mediante Metal con el motor stems.cpp; el autor no ha probado otros dispositivos ni contenido estéreo.
- Integración mediante línea de comandos (stems-split) con parámetros de modelo, entrada, salida, stem y dispositivo.
- No dispone de capacidades de texto, tool calling, agentes, visión ni audio-to-text; es un modelo exclusivamente de procesado de audio.

## Casos de uso

- Limpieza de grabaciones de voz para podcasting: el modelo elimina la reverberación de sala de entrevistas grabadas con micrófono mono, y la versión Q8 mixed permite procesar en un Mac sin renunciar a la calidad de la señal seca.
- Mejora de grabaciones de campo en producción audiovisual: se usa como paso previo de postproducción para reducir el eco de sala antes de mezclar o ecualizar, con un tamaño de 37,82 MB que facilita incluirlo en pipelines locales.
- Preparación de audio para reconocimiento automático del habla (ASR): el modelo reduce el eco que degrada los sistemas ASR y su tarea de mejora de voz puede ejecutarse como etapa de preprocesado en una tubería de transcripción.
- Restauración de archivos históricos de voz: grabaciones con reverberación de sala se pasan por stems-split para obtener una versión más seca que facilite su escucha y archivado.
- Sistemas de conferencia y toma de voz en entornos con micrófonos de proximidad limitada: el modelo puede integrarse en un flujo local para reducir la sensación de sala en comunicaciones grabadas.
- Pruebas de integración con stems.cpp en Apple Silicon: el modelo sirve como referencia para validar el rendimiento de inferencia con Metal en M4 (158,77 s en F32, 155,58 s en mixed para nueve extractos, unos 64,8 s de audio de entrada).
- Investigación en cuantización de modelos de audio: la ficha ofrece métricas publicadas (SNR, SI-SDR y tiempos) que permiten reproducir el estudio de compresión Q8/F16 en un caso real de dereverberación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre nueve extractos, con stemssplit/segú́n el autor en Apple M4 Metal; los cuatro primeros son grabaciones reales y los cinco restantes extractos de PodcastMix con reverberación añadida:

| Metrica | Valor |
|---|---|
| Tamano F32 publicado | 117.804.928 bytes |
| Tamano conversion F16 | 59.145.600 bytes |
| Tamano mixed Q8/F16 | 37.824.000 bytes |
| Reduccion de peso vs F32 | 67,9 % |
| Reduccion de peso vs F16 | 36,0 % |
| SNR minimo de salida vs F32 (todos los extractos) | 40,908 dB |
| SNR minimo de salida vs F32 (dos de retencion) | 44,254 dB |
| Cambio absoluto maximo en speech SI-SDR vs F32 (retencion) | 0,2164 dB |
| Tiempo total F32 en M4 Metal | 158,77 s |
| Tiempo total F16 en M4 Metal | 154,92 s |
| Tiempo total mixed en M4 Metal | 155,58 s |
| SI-SDR mediana de voz F32 (cuatro grabaciones) | 3,176 dB |
| SI-SDR mediana de voz F16 (cuatro grabaciones) | 3,176 dB |
| SI-SDR mediana de voz mixed (cuatro grabaciones) | 3,176 dB |
| SI-SDR mediana sin procesar (cuatro grabaciones) | -6,418 dB |

Detalle por extracto del autor:

| Extracto | SNR de salida vs F32 (dB) | SI-SDR F32 (dB) | SI-SDR mixed (dB) |
|---|---:|---:|---:|
| Charlie_01 | 47,25 | 2,833 | 2,830 |
| Sarah_01 | 45,86 | 3,519 | 3,521 |
| Charlie_02 | 46,70 | 2,717 | 2,716 |
| Sarah_02 | 47,86 | 4,202 | 4,198 |
| pod4 | 46,94 | -13,299 | -13,296 |
| pod8 | 40,91 | -31,706 | -31,785 |
| pod16 | 50,01 | 10,358 | 10,424 |
| pod10 | 45,71 | -26,354 | -26,570 |
| pod17 | 44,25 | -7,599 | -7,593 |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 37,82 MB, por lo que la huella de memoria de carga de pesos es reducida; la memoria adicional de trabajo depende de la longitud del audio y no se indica en la informacion disponible.
- GPU recomendadas: Apple Silicon con Metal (probado en Apple M4); el autor no ha probado otros dispositivos.
- Cabe en GPU consumer: sí, en Apple Silicon; no se han publicado pruebas en tarjetas NVIDIA o AMD.
- Opciones de despliegue: stems.cpp (compilación con CMake y opcion `-DSTEMS_METAL=ON`), ejecutable `stems-split`; requisitos de compilación: CMake, Git, FFmpeg y Hugging Face CLI.
- Latencia y throughput estimados: en M4 Metal, 158,77 s (F32), 154,92 s (F16) y 155,58 s (mixed) para nueve extractos con aproximadamente 64,8 s de audio de entrada, incluyendo carga y salida por clip.
- Entrada esperada: WAV mono a 44,1 kHz; el programa probado escribe la misma salida en ambos canales.
- Nota de integración: el archivo no sustituye al modelo que usan Gary o UVR; Gary descarga su propio archivo F32 fijado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed (este) | 29.437.446 | no disponible | GPL-3.0 | GGUF / stems.cpp en Apple Silicon | 661 descargas |
| Original F32 publicado (thepatch/bs-roformer-dereverb-room-GGUF) | no disponible | no disponible | no disponible | F32 / stems.cpp | 117,80 MB |
| Conversion F16 local | no disponible | no disponible | no disponible | F16 / stems.cpp | 59,15 MB |

No se han identificado en la información disponible otros modelos comparables de dereverberación de sala en GGUF.

## Limitaciones y advertencias

- El autor indica que la prueba es pequena y no permite establecer preferencia de escucha.
- En una camara de eco simulada, todas las versiones empeoraron la puntuacion de referencia.
- Se recomienda conservar el audio original y comprobar el resultado; una voz seca tambien puede alterarse.
- El modelo solo ha sido probado en Apple Silicon con Metal, con audio mono a 44,1 kHz; otros dispositivos y contenido estereo no se han probado.
- El test comparativo cubre entradas de 6 s por clip en el ejemplo y unos 64,8 s de audio en total en la medicion de tiempos, por lo que el comportamiento con audios muy largos no esta documentado en la informacion disponible.
- La licencia es GPL-3.0, lo que impone obligaciones de distribucion del codigo fuente en caso de uso comercial distribuido; revisar compatibilidad antes de integrarlo en productos propietarios.
- El SNR medido frente a F32 mide acuerdo con el modelo original, no calidad subjetiva de la grabacion.
- La evaluacion no incluye datos verificados externamente (metricas marcadas como no verificadas en el model-index).
- Los datos de las cuatro grabaciones reales se resamplearon a 44,1 kHz y el SI-SDR se midio a 16 kHz; alineacion por correlacion cruzada con tolerancia de 100 ms y recorte de 100 ms en ambos extremos, lo que limita la extrapolacion a otros escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/BS-RoFormer-Dereverb-Room-GGUF-Q8-mixed
- Modelo base: https://huggingface.co/thepatch/bs-roformer-dereverb-room-GGUF
- Repositorio stems.cpp: https://github.com/betweentwomidnights/stems.cpp/tree/6b0d3db0382e2647d02d9a79e9b1b461d838766d
- Proyecto Personalized Dereverberation of Speech: https://dereverb.github.io/
- Dataset PodcastMix: https://zenodo.org/records/5597047
- Audio de ejemplo: https://huggingface.co/anvuew/dereverb_room/resolve/0b85f5b80b7f779b2dfe80f33a1b35b38af9376d/example/input.flac
- Web Audio samples: https://github.com/GoogleChromeLabs/web-au
