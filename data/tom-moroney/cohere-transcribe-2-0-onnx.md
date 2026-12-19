# tom-moroney/cohere-transcribe-2.0-onnx

## Resumen

`tom-moroney/cohere-transcribe-2.0-onnx` es una exportación no oficial a ONNX de `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs y convertido por un tercero (tom-moroney) para su uso en la herramienta AutoSubs. El paquete incluye un encoder cuantizado a int8 mediante `MatMulNBits` y un decoder en fp32, siguiendo el layout de tensores de sherpa-onnx para Cohere Transcribe.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que permite ejecutar un modelo ASR de aproximadamente 2B de parámetros en CPU con ONNX Runtime, sin necesidad de GPU, manteniendo una precisión prácticamente idéntica a la versión fp32 según las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (layout sherpa-onnx Cohere Transcribe) |
| Parametros totales | Aproximadamente 2B en el encoder (dato mencionado en la model card); total del modelo no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder: int8 con `MatMulNBits` (block size 32, simetrico, weight-only). Decoder: fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`cohere-encoder.int8.onnx` + `.onnx.data`, `cohere-decoder.onnx`, `tokens.txt`) |

## Arquitectura y entrenamiento

La model card describe el modelo base `CohereLabs/cohere-transcribe-2.0` como un sistema ASR encoder-decoder. La exportación ONNX mantiene dos grafos: un encoder que recibe características mel `[1, 128, T]` y produce las claves/valores de cross-attention `[8, 1, T', 1024]`, y un decoder que recibe tokens, caché de self-attention `[8, 1, 4, 1024, 128]`, cross K/V y un offset, devolviendo logits y la caché actualizada. El vocabulario tiene 16.384 tokens.

El proceso de conversión utilizó el script `export_v2.py` de sherpa-onnx con 8 capas de decoder y `model_type=cohere-transcribe-2.0`, seguido de una cuantización int8 de todos los `MatMul` del encoder mediante `MatMulNBits` (bloque 32, simétrico, solo pesos). El decoder se mantuvo en fp32 porque una versión int8 producía el mismo texto pero era aproximadamente 1,6 veces más lenta en CPU. Los pesos `MatMulNBits` del encoder se almacenan en un archivo externo `.onnx.data` por superar el límite de 2 GB del protobuf de ONNX; el resto de pesos y el decoder completo están embebidos en los archivos `.onnx`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>` en el prompt.
- Control de puntuación y mayúsculas mediante tokens de prompt (`<|pnc|>`) y modo verbatim (`<|verbatim|>`).
- Extracción de características compatible con `CohereAsrFeatureExtractor` de transformers: audio a 16 kHz, pre-énfasis 0.97, STFT centrado de 512 puntos con ventana Hann de 400 muestras y hop 160, 128 bins mel Slaney y normalización por bin.
- Inferencia en CPU mediante ONNX Runtime (probado con la versión 1.24.2).
- Integración con AutoSubs para generación de subtítulos.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Generación de subtítulos automáticos en vídeo: el modelo se integra en AutoSubs para transcribir pistas de audio de 16 kHz y producir subtítulos en cualquiera de los 14 idiomas soportados, con control de puntuación mediante el token `<|pnc|>`.
- Transcripción de reuniones y llamadas multilingües: al soportar detección automática de idioma con `<|unklang|>`, puede procesar grabaciones donde los hablantes cambian de idioma sin configurar el idioma manualmente.
- Procesamiento por lotes en servidores sin GPU: la cuantización int8 del encoder y el decoder fp32 permiten ejecutar la transcripción en CPU con ONNX Runtime, reduciendo costes de infraestructura frente a despliegues con GPU.
- Indexación y búsqueda de contenido audiovisual: transcripción de archivos de audio o vídeo para generar texto buscable en los 14 idiomas, útil en archivos de medios o plataformas de contenido.
- Accesibilidad y documentación: generación de transcripciones para personas con discapacidad auditiva o para cumplir requisitos de accesibilidad en contenidos en varios idiomas.
- Integración en pipelines de edición de vídeo: uso del grafo ONNX dentro de herramientas de edición que necesiten subtitulado automático sin dependencias de frameworks de deep learning pesados.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio: al no requerir GPU y usar ONNX Runtime, es adecuado para despliegues en dispositivos con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (WER, MMLU, etc.) en la información disponible. La model card solo reporta una prueba de equivalencia: sobre 28 clips de FLEURS que cubren los 14 idiomas, AutoSubs con estos grafos (ONNX Runtime 1.24.2, CPU) produce exactamente el mismo texto que la exportación ONNX completamente fp32. En los 4 clips con referencias fp32 de transformers, las únicas diferencias son espacios en blanco circundantes y una coma en japonés.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el repositorio ocupa 7,3 GB en disco. Para ejecución en GPU con ONNX Runtime no se proporcionan cifras de VRAM.
- GPU recomendadas: no disponible. El autor probó la inferencia en CPU con ONNX Runtime 1.24.2.
- Cabe en consumer GPU: no disponible; el modelo está orientado a ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (probado con CoreML execution provider, aunque este no ejecuta los nodos `MatMulNBits` y no puede leer datos externos), AutoSubs y sherpa-onnx (layout de tensores compatible).
- Latencia y throughput: no disponible. Solo se indica que un decoder int8 era aproximadamente 1,6 veces más lento en CPU que el decoder fp32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparativas en la información proporcionada para establecer una comparativa rigurosa con alternativas como Whisper o modelos ASR de Cohere. Los datos disponibles se limitan al propio modelo y su modelo base `CohereLabs/cohere-transcribe-2.0`.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-onnx (esta ficha) | ~2B en encoder | no disponible | 14 | Apache 2.0 | ONNX (int8 encoder + fp32 decoder) |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 | Apache 2.0 | no disponible |
| Alternativas ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión no oficial: no está hecha ni respaldada por Cohere, por lo que no hay garantía de soporte ni de actualizaciones.
- El encoder int8 con `MatMulNBits` requiere que el archivo `cohere-encoder.int8.onnx.data` permanezca junto a `cohere-encoder.int8.onnx`; si se mueve o elimina, la inferencia falla.
- El execution provider CoreML de ONNX Runtime no puede leer datos externos para los nodos que ejecuta y nunca ejecuta `MatMulNBits`, lo que limita el despliegue en macOS con aceleración CoreML.
- La cuantización int8 puede introducir diferencias menores en la salida (espacios y puntuación, como la coma japonesa observada en las pruebas).
- No se dispone de información sobre sesgos, tasas de alucinación, límites de duración de audio ni comportamiento en condiciones de ruido.
- El modelo no soporta tool calling, agentes ni otras capacidades beyond ASR según la información disponible.
- Aunque la licencia es Apache 2.0, al ser una conversión de terceros conviene verificar la licencia y condiciones del modelo base antes de uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tom-moroney/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AutoSubs (repositorio del autor): https://github.com/tmoroney/auto-subs
