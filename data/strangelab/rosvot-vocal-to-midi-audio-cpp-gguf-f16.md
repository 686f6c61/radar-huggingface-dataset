# strangelab/ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16

## Resumen

ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16 es una conversión a GGUF en precisión mixta F16 del modelo ROSVOT, orientada a la extracción de melodía cantada y su exportación a MIDI mediante el runtime audio.cpp. Lo publica el usuario strangelab a partir del modelo base Soul-AILab/SoulX-Singer-Preprocess, y su propósito es sustituir al fichero F32 original (456 MB) por uno de 275 MB (un 39,77 % menos) manteniendo prácticamente idéntica la salida en notas, índices de palabra y tiempos de frontera.

El modelo resuelve una tarea concreta de MIR (music information retrieval): dada una grabación de voz solista limpia, detecta alturas (pitch), inicios y finales de nota y fronteras de palabra, y devuelve eventos JSON o un MIDI editable. Con 114.073.663 parámetros y un pipeline declarado de feature-extraction, está pensado para flujos que ya usan la orden `audiocpp_cli --task midi --family rosvot` y necesitan conservar los índices de palabra que produce el modelo original.

Su relevancia es acotada pero clara: demuestra que la cuantización mixta F16 de este extractor no degrada la salida respecto al F32 en el conjunto de evaluación vocadito (37 clips, 28 cantantes), aunque la precisión absoluta del modelo es baja (F1 de inicio y altura del 25,97 %), por lo que el propio autor recomienda GAME small o medium si el flujo de trabajo admite ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extraccion de caracteristicas derivado de Soul-AILab/SoulX-Singer-Preprocess) |
| Parametros totales | 114.073.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el autor recomienda clips de menos de 160 segundos |
| Tipos de cuantizacion | F16 en precision mixta (unico fichero publicado en este repo) |
| Idiomas soportados | no disponible (la salida son notas MIDI y fronteras de palabra, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada: la model card no describe capas, atencion ni esquema de entrenamiento. Lo unico conocido es que se trata de una cuantizacion del modelo base Soul-AILab/SoulX-Singer-Preprocess, con relacion `base_model_relation: quantized`, y que el pipeline declarado es feature-extraction. El recuento de parametros (114.073.663) corresponde a los metadatos del Hub para los pesos completos.

La innovacion tecnica documentada es la propia cuantizacion en precision mixta F16: el fichero pasa de 456.486.848 bytes (F32) a 274.941.696 bytes, una reduccion del 39,77 %, sin cambiar la salida del modelo. En la evaluacion sobre vocadito se conservaron las 1.886 alturas y todos los indices de palabra del original; 35 de 37 clips produjeron eventos JSON identicos y en los dos restantes solo se desplazaron dos fronteras (5 ms y 21,33 ms como maximo). No se declaran datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Extraccion de melodia cantada a partir de voz solista limpia, con deteccion de altura (pitch) por nota.
- Deteccion de inicios y finales de nota (onset y offset) y exportacion a MIDI editable.
- Segmentacion en fronteras de palabra, con indices de palabra asociados a cada nota en la salida JSON.
- Salida en dos formatos: eventos JSON con notas y fronteras, y fichero MIDI (`.mid`).
- Funcionamiento en un unico fichero GGUF, sin necesidad de cargar otros modelos auxiliares.
- Ejecucion en CPU (el ejemplo de la model card usa `--backend cpu --threads 4` en un Apple Silicon con Metal disponible en el binario).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Transcripcion de maquetas vocales: a partir de una pista de voz aislada, generar un MIDI con la melodia para editarla en un DAW y rearmonizarla; el modelo devuelve notas con altura, inicio y fin, y el autor recomienda revisar los inicios a oido antes de arreglar la pista.
- Alineacion letra-melodia: los indices de palabra que acompanan a cada nota permiten sincronizar texto cantado con notas en herramientas de karaoke o subtitulado, aprovechando que la cuantizacion F16 conserva todos los indices de palabra del F32.
- Investigacion en MIR sobre vocadito: el fichero sirve como referencia reproducible para comparar extraccion de pitch en voz solista con 37 clips y 28 cantantes, con la ventaja de un unico binario y un modelo de 275 MB.
- Pipelines existentes de audio.cpp: cualquier flujo que ya invoque `audiocpp_cli --task midi --family rosvot` puede sustituir el F32 por este F16 reduciendo el tamano de descarga un 39,77 % sin cambiar el comando ni los indices de palabra.
- Prototipado en portatiles Apple Silicon: el ejemplo oficial se ejecuta en CPU con 4 hilos sobre macOS ARM64, lo que permite probar la extraccion de melodia en equipos sin GPU dedicada.
- Analisis de interpretacion vocal: al obtener notas con tiempos, se pueden estudiar vibrato aproximado, rangos y densidad de notas por frase en grabaciones solistas, siempre con clips de menos de 160 segundos y sin pista de acompanamiento.
- Generacion de datos de entrenamiento para modelos de sintesis cantada: las notas y fronteras exportadas pueden alimentar pipelines de anotacion automatica, aunque la baja F1 (25,97 % en inicio y altura) obliga a filtrar o corregir manualmente.

## Benchmarks y rendimiento

Datos declarados por el autor sobre vocadito (Zenodo 5578807): 37 grabaciones solistas de 28 cantantes, dos anotaciones de musicos, CPU M4, fronteras de palabra automaticas, excluyendo S1 y sin pistas de acompanamiento.

| Modelo y salida | Descarga | F1 inicio y altura | F1 inicio, altura y fin |
|---|---:|---:|---:|
| Este ROSVOT F16 mixto, JSON | 275 MB | 25,97 % | 19,48 % |
| ROSVOT F32 original, JSON | 456 MB | 25,97 % | 19,48 % |
| Este ROSVOT F16 mixto, MIDI exportado | 275 MB | 25,94 % | 19,48 % |
| GAME small, notas redondeadas | 46 MB | 64,05 % | 32,08 % |
| GAME medium, notas redondeadas | 180 MB | 63,55 % | 33,13 % |

| Metrica de fidelidad frente al F32 | Valor |
|---|---:|
| Bytes del fichero F16 | 274.941.696 |
| Bytes del fichero F32 | 456.486.848 |
| Reduccion de descarga | 39,77 % |
| Alturas MIDI conservadas | 1.886 |
| Clips con las mismas alturas e indices de palabra | 37 de 37 |
| Clips con JSON de notas identico | 35 de 37 |
| Fronteras desplazadas | 2 |
| Mayor desplazamiento de frontera | 21,33 ms |

Los tamanos de GAME corresponden a archivos ONNX comprimidos y los de ROSVOT a los ficheros GGUF reales; ninguno incluye el runtime. El autor no hace afirmaciones sobre velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero GGUF ocupa 274.941.696 bytes (aproximadamente 262 MiB) y el modelo tiene 114 millones de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `--backend cpu --threads 4` en un Apple Silicon con binario Metal (`audio-v0.9.8-mr3-acemusic-bin-macos-arm64-metal.tar.gz`).
- Cabe en GPU consumer: si, dado el tamano de pesos; no hay datos de consumo de VRAM en ejecucion.
- Opciones de despliegue: runtime audio.cpp (release v0.9.8-mr3-acemusic), con CLI `audiocpp_cli --task midi --family rosvot --model rosvot-vocal-to-midi-f16-mixed.gguf`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no realiza afirmaciones de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | F1 inicio y altura (vocadito) | Licencia | Formato |
|---|---|---|---|---|---|
| ROSVOT F16 mixto (este) | 114.073.663 | clips < 160 s | 25,97 % | apache-2.0 | GGUF (audio.cpp) |
| ROSVOT F32 original | no disponible | clips < 160 s | 25,97 % | no disponible | audio.cpp F32 |
| GAME small | no disponible | no disponible | 64,05 % | pesos con terminos propios (v1.0.0) | ONNX comprimido, 46 MB |
| GAME medium | no disponible | no disponible | 63,55 % | pesos con terminos propios (v1.0.0) | ONNX comprimido, 180 MB |

GAME obtiene una F1 de inicio y altura mas del doble que ROSVOT en los mismos 37 clips, pero requiere un pipeline ONNX y aceptar los terminos de sus pesos; este fichero existe para quien quiera seguir usando el comando de audio.cpp y sus indices de palabra.

## Limitaciones y advertencias

- Precision absoluta baja: F1 de inicio y altura del 25,97 % y F1 con final del 19,48 % en vocadito; el propio autor advierte de que ambas versiones (F16 y F32) pierden muchas notas marcadas por los musicos.
- Requiere voz solista limpia y sin pista de acompanamiento; hay que separar la instrumentacion antes de usarlo.
- Limite de duracion: usar clips de menos de 160 segundos.
- La evaluacion se hizo con fronteras de palabra automaticas y excluyendo S1; no hay datos sobre otros generos, idiomas o condiciones de grabacion.
- La salida MIDI debe revisarse a oido, en especial los inicios de nota, antes de arreglar una pista.
- La cuantizacion F16 se valida solo por acuerdo con el F32 en 37 clips; no hay mediciones de velocidad ni de memoria, y el redondeo a ticks MIDI desplaza tiempos hasta 0,5 ms.
- Licencia apache-2.0 para este fichero, pero el modelo base Soul-AILab/SoulX-Singer-Preprocess no tiene licencia indicada en la informacion disponible; conviene verificarla antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de voz cantada solista.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/ROSVOT-vocal-to-MIDI-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess
- Runtime audio.cpp (release probada): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- GAME (release v1.0.3): https://github.com/openvpi/GAME/releases/tag/v1.0.3
- Terminos de pesos de GAME (v1.0.0): https://github.com/openvpi/GAME/releases/tag/v1.0.0
- Dataset vocadito: https://zenodo.org/records/5578807
- Ejemplo de audio vocadito 1 (mirdata): https://raw.githubusercontent.com/mir-dataset-loaders/mirdata/8915fe4b54b7ae03ca64b466a802ea2aef464a67/tests/resources/mir_datasets/vocadito/Audio/vocadito_1.wav
