# TypeWhisper/Qwen3-ASR-1.7B-sherpa-onnx-int8

## Resumen

Qwen3-ASR-1.7B-sherpa-onnx-int8 es una conversion a ONNX con cuantizacion INT8 del modelo de reconocimiento automatico del habla Qwen3-ASR 1.7B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La version publicada por TypeWhisper sigue el formato `from_qwen3_asr` de la libreria sherpa-onnx y esta pensada para inferencia de voz a texto en CPU sin necesidad de Python en tiempo de ejecucion.

El modelo base tiene 1.700 millones de parametros y cubre 30 idiomas, entre ellos espanol, ingles, chino, arabe, aleman, frances, portugues, coreano, japones, hindi y muchos mas. La conversion aplica cuantizacion INT8 tanto al encoder como al decoder, lo que reduce el peso total a aproximadamente 2,4 GB, y anade mejoras de redondeo respecto a la version INT8 anterior.

Su relevancia radica en que permite desplegar transcripcion multilingue en entornos sin GPU mediante sherpa-onnx, con una tasa de error por palabra del 7,1 % en una prueba de 80 clips en aleman, ingles, neerlandes y ruso sobre un AMD Ryzen 7 7800X3D, segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base Qwen3-ASR de 1.7B con frontend convolucional y encoder/decoder exportados a ONNX |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder y decoder) |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-ASR-1.7B, desarrollado por el equipo Qwen de Alibaba Cloud. La version de TypeWhisper exporta el modelo a ONNX siguiendo la estructura `from_qwen3_asr` de sherpa-onnx, con tres componentes: un frontend convolucional (`conv_frontend.onnx`, 48 MB), un encoder cuantizado INT8 (315 MB) y un decoder cuantizado INT8 (2.040 MB). El vocabulario se distribuye en `tokenizer/vocab.json` y `tokenizer/merges.txt`.

Respecto a la version INT8 anterior (`thieunv-asilla/sherpa-onnx-qwen3-asr-1.7B-int8`, revision `69eb686`), TypeWhisper introduce dos cambios. Primero, cada MatMul del encoder y del decoder usa ahora su propia escala por paso temporal o token, en lugar de una escala unica por bloque. Segundo, los pesos del encoder se almacenan sin signo, lo que evita desbordamientos en ONNX Runtime sobre procesadores x64 sin VNNI. El frontend convolucional y el tokenizer no se modificaron. No se dispone de informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla multilingue en 30 idiomas, incluido espanol.
- Deteccion automatica del idioma si no se especifica el parametro `language`; tambien admite indicar el idioma de forma explicita.
- Inferencia en CPU sin dependencia de Python en tiempo de ejecucion, usando sherpa-onnx 1.13.4 o superior.
- Entrada de audio flexible: acepta muestras mono float32 a 16 kHz mediante `accept_waveform`.
- Integracion en aplicaciones nativas mediante la API C++/C de sherpa-onnx y bindings de Python.
- No se documenta soporte de vision, audio-vision, tool calling ni modo de razonamiento en esta conversion.

## Casos de uso

- Transcripcion de reuniones multilingues: con 1.7B parametros y soporte para 30 idiomas, es adecuado para grabar conferencias o reuniones internacionales en las que los participantes alternan entre espanol, ingles, frances o aleman, sin necesidad de GPU.
- Subtitulado offline en aplicaciones de escritorio: la longitud reducida de los tres archivos ONNX (2,4 GB en total) permite empaquetar el modelo dentro de aplicaciones de escritorio que transcriben audio localmente sin enviar datos a la nube.
- Procesado de voz en servidores sin GPU: dado que corre sobre CPU (con AVX2 o VNNI), puede desplegarse en servidores ARM o x86 economicos para tareas de transcripcion por lotes, como auditar llamadas de atencion al cliente.
- Asistentes personales locales en tiempo real: mediante `sherpa-onnx` se puede integrar en asistentes de voz que convierten comandos de audio en texto antes de pasarlos a un modelo de lenguaje, con bajo coste de memoria (hasta 0,6 GB extra respecto a la version anterior).
- Archivo de contenido audiovisual: la transcripcion en CPU permite indexar y buscar grabaciones historicas de podcasts o videos en varios idiomas, incluidos idiomas menos frecuentes presentes en la lista (turco, hindi, vietnamita, tailandes).
- Aplicaciones de accesibilidad para personas sordas: la transcripcion en tiempo real sobre hardware convencional hace viable mostrar texto en directo en aulas o reuniones sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

El autor publica una comparativa de tasa de error por palabra (WER) sobre 80 clips en aleman, ingles, neerlandes y ruso, con sherpa-onnx 2.0.1 en 4 hilos de CPU sobre Windows x64:

| Procesador | Version INT8 anterior | Esta version |
|---|---:|---:|
| AMD Ryzen 7 7800X3D (con VNNI) | 9,7 % | 7,1 % |
| AMD Ryzen 7 3700X (solo AVX2) | 10,9 % | 7,2 % |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU no esta documentado.
- Tamaño de RAM: el proceso necesita hasta 0,6 GB mas de memoria que la version INT8 anterior, segun el autor. El repo ocupa 2,4 GB en disco.
- GPUs recomendadas: no disponible; el modelo esta orientado a CPU.
- Cabe en consumer hardware: si, funciona en CPU de escritorio y portatil, incluido hardware x86 con AVX2, como el Ryzen 7 3700X.
- Opciones de despliegue: sherpa-onnx 1.13.4 o superior (`OfflineRecognizer.from_qwen3_asr`), con compatibilidad con Python, C++ y bindings para lenguajes nativos.
- Latencia y throughput: no disponibles de forma detallada; el autor indica que el reconocimiento tarda entre un 3 % y un 13 % mas que la version INT8 anterior en los mismos procesadores, y que el proceso usa hasta 0,6 GB mas de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (base, BF16) | 1.700 M | no disponible | no disponible | Apache 2.0 | Hugging Face (`Qwen/Qwen3-ASR-1.7B`) |
| sherpa-onnx-qwen3-asr-1.7B-int8 (anterior) | 1.700 M | no disponible | 9,7 % / 10,9 % (80 clips, 4 idiomas) | Apache 2.0 | Hugging Face (`thieunv-asilla/...`) |
| Qwen3-ASR-1.7B-sherpa-onnx-int8 (esta version) | 1.700 M | no disponible | 7,1 % / 7,2 % (80 clips, 4 idiomas) | Apache 2.0 | Hugging Face (`TypeWhisper/...`) |

No se dispone en la informacion proporcionada de comparaciones con modelos de reconocimiento de voz de otras familias o tamanos.

## Limitaciones y advertencias

- En casos raros, el texto generado contiene la etiqueta `<|endoftext|>` seguida de palabras no pronunciadas; el autor recomienda cortar el texto en esa etiqueta antes de usarlo (`text.split("<|endoftext|>")[0]`).
- La mejora de precision reportada (7,1 % frente a 9,7 % de WER) se ha medido solo en 80 clips de cuatro idiomas (aleman, ingles, neerlandes y ruso); no hay datos publicados para el resto de los 30 idiomas, incluido el espanol.
- El encoding sin signo de los pesos del encoder dependeria de la compatibilidad de ONNX Runtime con procesadores sin VNNI; el autor indica que la version anterior podia desbordar en x64 sin VNNI.
- La exportacion solo se ha verificado en Windows x64 con sherpa-onnx 2.0.1 y 4 hilos; no hay datos de rendimiento en Linux, macOS o ARM.
- Consumo adicional: hasta 0,6 GB mas de memoria y entre un 3 % y un 13 % mas de tiempo de inferencia respecto a la version INT8 anterior.
- Licencia Apache 2.0: permite uso comercial, pero el autor recuerda que Qwen3-ASR pertenece al equipo Qwen de Alibaba Cloud y que los archivos ONNX originales son de thieunv-asilla; conviene conservar las atribuciones al redistribuir.
- No se documenta la longitud de contexto de audio que acepta el modelo, por lo que las grabaciones largas requieren segmentacion previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que valide la conversion.

## Enlaces

- Pagina de Hugging Face: https://huggingface.co/TypeWhisper/Qwen3-ASR-1.7B-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Conversion INT8 anterior: https://huggingface.co/thieunv-asilla/sherpa-onnx-qwen3-asr-1.7B-int8
- Revision de referencia de la conversion anterior: `69eb686fd94a4a865bb5340a3d6ac0d7f1fec0d5`
- Repositorio de sherpa-onnx: no disponible en la informacion proporcionada
