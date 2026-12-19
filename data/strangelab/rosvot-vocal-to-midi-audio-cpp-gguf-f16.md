# strangelab/ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16

## Resumen

ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16 es una conversión a formato GGUF del modelo ROSVOT (base: Soul-AILab/SoulX-Singer-Preprocess), empaquetada por el usuario strangelab para su uso con la librería audio.cpp. Su tarea es la transcripción de voz cantada a MIDI: a partir de una grabación de una sola voz, extrae las notas (pitch, inicio y fin) y las fronteras de palabra, produciendo un fichero MIDI o un JSON de eventos. El modelo integra en un único fichero tanto la detección de pitch como la segmentación de palabras, sin requerir modelos auxiliares.

El artefacto pesa 275 MB (274.941.696 bytes) frente a los 456 MB de la versión F32 original, una reducción del 39,77 % lograda mediante cuantización mixta F16. El modelo tiene 114.073.663 parámetros y se distribuye bajo licencia Apache 2.0. Su relevancia práctica radica en que permite ejecutar transcripción vocal a MIDI en CPU (el autor reporta pruebas en un Apple M4) con el comando estándar de audio.cpp, manteniendo los índices de palabra que ese pipeline espera.

La precisión, sin embargo, es baja: en el conjunto vocadito (37 clips de 28 cantantes) el F1 de inicio y pitch es del 25,97 %, muy por debajo de alternativas como GAME small (64,05 %). El propio autor lo señala y recomienda GAME para flujos nuevos; este fichero está pensado para quien quiera conservar el comando de audio.cpp y sus índices de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 114.073.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta F16 (fichero GGUF unico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El modelo se presenta como una cuantización del modelo base Soul-AILab/SoulX-Singer-Preprocess, con relación `quantized` respecto a este.

La innovación destacable de esta versión es la cuantización mixta en F16: el autor reporta que preserva los 1.886 pitches y todos los índices de palabra del modelo F32 original en los 37 clips evaluados, con solo dos fronteras desplazadas (5 ms y 21,3 ms como máximo). El JSON de notas coincide exactamente con el original en 35 de los 37 clips. No se hacen afirmaciones sobre velocidad o memoria.

## Capacidades

- Transcripción de voz cantada (solo vocal) a MIDI: detección de pitch, inicio y fin de nota.
- Segmentación de fronteras de palabra integrada en el mismo fichero.
- Salida en dos formatos: JSON de eventos de nota y MIDI exportado.
- Funciona con el comando `--task midi --family rosvot` de audio.cpp, en backend CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio general ni multilingüismo.

## Casos de uso

- Transcripción de maquetas vocales a MIDI: el modelo convierte una grabación limpia de una sola voz en un fichero MIDI editable, útil para compositores que quieran recuperar la melodía cantada en su DAW. El autor advierte de que conviene revisar los inicios de nota a oído.
- Integración en pipelines existentes de audio.cpp: al conservar los índices de palabra y el comando estándar, permite sustituir el modelo F32 por uno de 275 MB sin cambiar el flujo de trabajo.
- Prototipado en Apple Silicon: el ejemplo del autor se ejecuta en un Mac M4 con backend CPU y 4 hilos, adecuado para pruebas locales sin GPU.
- Extracción de características para investigación musical: la salida JSON de notas y fronteras de palabra sirve como entrada para análisis de entonación o alineamiento lírico.
- Corrección asistida de afinación: los eventos de pitch extraídos pueden alimentar herramientas de corrección tonal en postproducción.
- Educación musical: transcripción de ejercicios de canto para comparar la melodía interpretada con la partitura esperada, siempre con revisión manual dada la precisión reportada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, evaluados sobre vocadito (Zenodo 5578807): 37 grabaciones en solo de 28 cantantes, dos músicos puntuando por separado, CPU M4, fronteras de palabra automáticas, excluye S1 y sin pistas de acompañamiento.

| Modelo y salida | Descarga | F1 inicio y pitch | F1 con fin de nota |
|---|---:|---:|---:|
| Este ROSVOT mixto F16, JSON | 275 MB | 25,97 % | 19,48 % |
| ROSVOT F32 original, JSON | 456 MB | 25,97 % | 19,48 % |
| Este ROSVOT mixto F16, MIDI exportado | 275 MB | 25,94 % | 19,48 % |
| GAME small, notas redondeadas | 46 MB | 64,05 % | 32,08 % |
| GAME medium, notas redondeadas | 180 MB | 63,55 % | 33,13 % |

Métricas de fidelidad frente al F32 original: 1.886 pitches preservados, 37 clips con los mismos pitches e índices de palabra, 35 clips con JSON de notas idéntico, 2 fronteras desplazadas (máximo 21,33 ms), reducción de descarga del 39,77 %. El redondeo a ticks MIDI desplazó los tiempos como máximo 0,5 ms.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero GGUF ocupa 275 MB, por lo que cabe en memoria de cualquier equipo moderno.
- GPU recomendadas: no se especifican; el autor valida el modelo en CPU (Apple M4 con backend CPU y 4 hilos).
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no hay datos publicados de ejecución en GPU concreta.
- Opciones de despliegue: audio.cpp (versión probada v0.9.8-mr3-acemusic, binario macOS arm64 Metal), mediante `audiocpp_cli --task midi --family rosvot --backend cpu --threads 4`.
- Latencia y throughput: no disponibles; el autor declara explícitamente que no hace afirmaciones de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 inicio y pitch (vocadito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROSVOT mixto F16 (este) | 114 M | no disponible | 25,97 % | Apache 2.0 | GGUF en HF, audio.cpp |
| ROSVOT F32 original | 114 M | no disponible | 25,97 % | Apache 2.0 | audio.cpp |
| GAME small | no disponible | no disponible | 64,05 % | no disponible | ONNX, GitHub (openvpi/GAME) |
| GAME medium | no disponible | no disponible | 63,55 % | no disponible | ONNX, GitHub (openvpi/GAME) |

GAME supera a ROSVOT en tiempo de inicio y pitch en los 37 clips, pero requiere su pipeline ONNX y aceptar sus términos de pesos. ROSVOT se elige cuando se quiere mantener el comando de audio.cpp y los índices de palabra.

## Limitaciones y advertencias

- Precisión baja: el F1 de inicio y pitch es del 25,97 %; ambos modelos (ROSVOT y el original) fallan muchas notas marcadas por los músicos.
- El autor recomienda revisar los inicios de nota a oído en el editor MIDI.
- Para tarareo (humming), cabe esperar correcciones tanto de pitch como de ritmo.
- Diseñado para grabaciones limpias de una sola voz; no hay datos sobre voces múltiples ni pistas de acompañamiento.
- La comparativa de fidelidad mide acuerdo con el F32 original, no precisión absoluta.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial; las alternativas GAME tienen términos de pesos propios que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
- Release de audio.cpp probada: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- GAME (alternativa recomendada): https://github.com/openvpi/GAME/releases/tag/v1.0.3
- Términos de pesos de GAME: https://github.com/openvpi/GAME/releases/tag/v1.0.0
- Dataset vocadito: https://zenodo.org/records/5578807
