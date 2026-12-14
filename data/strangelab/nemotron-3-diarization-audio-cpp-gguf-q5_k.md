# strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K

## Resumen

Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K es una cuantización en formato GGUF (Q5_K) del modelo Nemotron 3 Diarization de NVIDIA, preparada por el usuario strangelab para su uso con la herramienta audio.cpp v0.9.8. El modelo resuelve una tarea concreta de procesamiento de audio: la diarización de hablantes, es decir, determinar qué hablante interviene en cada momento de una grabación y devolver etiquetas numeradas junto con marcas temporales. No transcribe palabras ni identifica personas por nombre.

La relevancia de esta versión radica en su tamaño reducido (aproximadamente 69,9 MB de pesos) y en que permite ejecución completamente offline en CPU, con especial orientación a Apple Silicon (probado en un M4). Frente a la versión Q8_0 del mismo modelo base, reduce el tamaño de descarga un 34,5% manteniendo un error de diarización agregado prácticamente idéntico (5,28% frente a 5,37% en el subconjunto de prueba de VoxConverse), lo que la hace atractiva para despliegues locales con restricciones de almacenamiento.

El modelo se distribuye bajo licencia OpenMDW 1.1 y está pensado para pipelines de audio locales, análisis de reuniones y segmentación de voz en entornos sin conexión. Su ventana de contexto, idiomas y otros parámetros de arquitectura no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarización de hablantes; arquitectura concreta no detallada) |
| Parametros totales | 99.263.443 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K (esta versión); el modelo base incluye Q8_0 y Q4_K |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Sortformer y que la tarea declarada en el pipeline es voice-activity-detection, aplicada a diarización de hablantes. El modelo original fue creado por NVIDIA (Nemotron 3 Diarization) y posteriormente convertido por audio.cpp a un paquete BF16, del que esta versión Q5_K deriva mediante cuantización con audio.cpp v0.9.8 usando la especificación de modelo `nemotron_3_diar`. Se preservaron los cinco archivos embebidos del paquete original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card únicamente documenta que el modelo admite hasta ocho hablantes y que las pruebas se realizaron con dos a cinco hablantes en CPU offline.

## Capacidades

- Diarización de hablantes: asigna etiquetas numéricas de hablante (`speaker_id`) y marcas temporales (`start_sample`, `end_sample`) a cada turno de voz.
- Segmentación de voz en grabaciones de un solo micrófono, con soporte de solapamiento de hablantes.
- Soporte de hasta ocho hablantes (probado con dos a cinco).
- Ejecución completamente offline en CPU, con backend CPU y número de hilos configurable.
- Salida estructurada en JSON (`turns.json`) con posiciones en muestras, convertibles a segundos dividiendo por 16.000 (frecuencia de 16 kHz).
- Orientación específica a Apple Silicon (probado en M4).
- No realiza transcripción de palabras ni identificación nominal de personas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Análisis de reuniones grabadas con un único micrófono: el modelo devuelve quién habló y cuándo, lo que permite construir actas segmentadas por participante sin necesidad de conexión a servicios en la nube. Es adecuado por su ejecución offline en CPU y su tamaño reducido.
- Pipelines de transcripción con atribución de hablante: combinado con un sistema ASR, las marcas temporales del JSON permiten alinear cada fragmento transcrito con su hablante, mejorando la legibilidad de transcripciones de entrevistas o podcasts.
- Procesamiento de audio en dispositivos Apple Silicon: la versión Q5_K está pensada para ejecutarse en Mac con audio.cpp v0.9.8, lo que facilita integrarla en aplicaciones locales de escritorio con recursos limitados.
- Archivado y etiquetado de grabaciones legales o periodísticas: la segmentación por hablante permite indexar grabaciones largas y localizar intervenciones concretas por marca temporal, sin enviar audio sensible a terceros.
- Investigación en procesamiento de voz: el modelo sirve como referencia ligera para experimentos de diarización en entornos con pocos recursos, dado su bajo consumo de almacenamiento (69,9 MB) y su error agregado del 5,28% en VoxConverse.
- Detección de cambios de turno en sistemas de análisis conversacional: el modelo cuenta cambios entre regiones de un solo hablante, lo que puede alimentar métricas de dinámica de reuniones (número de intervenciones, duración media de turno).
- Evaluación comparativa de cuantizaciones: al existir versiones Q8_0, Q5_K y Q4_K del mismo modelo base, esta versión permite estudiar el compromiso entre tamaño y precisión en tareas de diarización.

## Benchmarks y rendimiento

Los datos declarados por el autor corresponden al subconjunto de prueba de VoxConverse (ocho grabaciones, 2-5 hablantes, audio.cpp 0.9.8 offline en CPU M4, sin margen de tolerancia en fronteras).

| Metrica | Q8_0 | Q5_K |
|---|---|---|
| Tamano del archivo de pesos (bytes) | 106.675.136 | 69.912.320 |
| Reduccion de descarga vs Q8 (%) | - | 34,5 |
| Error de diarizacion agregado con solapamiento (%) | 5,365 | 5,281 |
| Cambios perdidos de 90 | 9 | 9 |
| Cambios extra | 5 | 5 |
| Tiempo total CLI en CPU para ocho archivos (s) | 46,04 | 57,11 |
| Error en cuatro archivos de seleccion (%) | 6,988 | 6,962 |
| Error en cuatro archivos de confirmacion (%) | 3,088 | 2,923 |
| Mayor incremento de error de Q5_K frente a Q8 en una grabacion (puntos porcentuales) | - | 0,19 |

Desglose por archivo de VoxConverse:

| Archivo | Hablantes de referencia | Conteo Q8 | Conteo Q5 | Error Q8 (%) | Error Q5 (%) |
|---|---:|---:|---:|---:|---:|
| olzkb | 2 | 3 | 3 | 5,72 | 5,73 |
| tkhgs | 2 | 2 | 2 | 2,45 | 2,31 |
| vylyk | 3 | 3 | 3 | 18,39 | 18,47 |
| iabca | 3 | 3 | 3 | 9,15 | 9,19 |
| bvyvm | 3 | 4 | 4 | 4,47 | 4,66 |
| rmvsh | 2 | 2 | 2 | 1,83 | 1,46 |
| pkwrt | 5 | 5 | 5 | 1,78 | 1,73 |
| isxwc | 4 | 4 | 4 | 4,80 | 4,33 |

El autor advierte que la pequeña diferencia en el error agregado no establece una ganancia de precisión, y que ambas versiones contaron un hablante extra en dos grabaciones. Se usaron las cuatro primeras grabaciones para elegir la precisión (Q4_K aumentó el error 1,69 puntos porcentuales en un archivo) y las cuatro últimas para confirmar Q5_K.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo de pesos Q5_K ocupa 69.912.320 bytes (aproximadamente 69,9 MB); el autor no midió el ahorro de memoria en ejecución.
- GPU recomendadas: no disponible; las pruebas se realizaron en CPU de Apple M4.
- Cabe en cualquier equipo con más de 70 MB libres de almacenamiento, incluidos portátiles y dispositivos Apple Silicon.
- Opciones de despliegue: audio.cpp v0.9.8 con `audiocpp_cli` y backend CPU; el autor no documenta otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: 57,11 segundos en total para ocho archivos en CPU M4 con cuatro hilos, frente a 46,04 segundos de Q8_0; el autor señala que había otro trabajo local ejecutándose en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error VoxConverse (%) | Tamano de pesos | Licencia |
|---|---|---|---|---|---|
| Nemotron-3-Diarization Q5_K (esta version) | 99.263.443 | no disponible | 5,281 | 69,9 MB | openmdw-1.1 |
| Nemotron-3-Diarization Q8_0 (audio.cpp) | 99.263.443 | no disponible | 5,365 | 106,7 MB | openmdw-1.1 |
| Nemotron-3-Diarization Q4_K (audio.cpp) | 99.263.443 | no disponible | no disponible (incremento de 1,69 pp en un archivo) | no disponible | openmdw-1.1 |

No se dispone de datos sobre otros modelos de diarización comparables en la información proporcionada.

## Limitaciones y advertencias

- No identifica personas por nombre ni transcribe el contenido de las palabras; solo asigna etiquetas numéricas de hablante.
- Las etiquetas de hablante solo son válidas dentro de cada grabación; no hay consistencia entre archivos.
- Soporta hasta ocho hablantes, pero solo se probó con dos a cinco.
- No se probó en streaming ni en plataformas distintas de Apple Silicon.
- En dos de las ocho grabaciones de prueba se contó un hablante extra.
- El error individual en algunas grabaciones es alto (18,39% en vylyk con Q8 y 18,47% con Q5_K), muy por encima del error agregado.
- Los resultados se obtuvieron con grabaciones públicas de VoxConverse; el autor advierte que pueden diferir en un entorno de sala de reuniones real.
- Q5_K es más lento que Q8_0 en CPU (57,11 s frente a 46,04 s para los ocho archivos), aunque el autor no aisló el efecto de la carga concurrente.
- La diferencia de error agregado entre Q5_K y Q8_0 no demuestra una mejora de precisión.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de la licencia OpenMDW 1.1 para uso comercial.
- Los resultados de benchmarks declarados por el autor están marcados como no verificados.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K
- Modelo base en audio.cpp: https://huggingface.co/audio-cpp/Nemotron-3-Diarization-GGUF
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization/tree/723e19c601d99b7e58fba6a14e32153e0afe48d9
- Repositorio audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8
- Dataset VoxConverse: https://mm.kaist.ac.kr/datasets/voxconverse/
- Fronteras de turno de referencia de VoxConverse: https://github.com/joonson/voxconverse/tree/24bf60be297701cd7e4ef18550c6d390c1b87365/test
- Sección de cambios de hablante de la model card: https://huggingface.co/strangelab/Nemotron-3-Diarization-audio.cpp-GGUF-Q5_K#speaker-changes
