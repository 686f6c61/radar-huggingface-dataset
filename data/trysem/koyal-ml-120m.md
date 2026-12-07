# trysem/koyal-ml-120m

## Resumen

Koyal Malayalam ASR 120M (ONNX) es la exportación a formato ONNX del modelo de reconocimiento automático de voz en malabar `adalat-ai/koyal-ml-120m-1.0`, desarrollado por Adalat AI. El modelo transcribe audio en malabar con ortografía enriquecida, es decir, incluye puntuación y numerales escritos tal y como aparecerían en un documento mecanografiado, en lugar de una transcripción literal sin formato. Esta exportación la mantiene el usuario `trysem` y su objetivo es permitir la inferencia sin depender de PyTorch ni de NeMo, facilitando su uso en Python, en otros lenguajes con bindings de ONNX Runtime o directamente en el navegador.

Arquitectura y tamaño: se trata de un modelo Conformer de aproximadamente 120 millones de parámetros con decodificador TDT (Transducer) y una cabeza auxiliar CTC que no se exporta. La salida se organiza en dos grafos: un encoder que convierte características de audio en un vector cada 40 ms y un decoder + joint network que ejecuta un paso de decodificación. El vocabulario consta de 512 tokens SentencePiece más el token blank.

La relevancia actual radica en que ofrece ASR de calidad para malabar (un idioma con recursos limitados) en un paquete ligero (desde 201 MB en int8) que puede ejecutarse en CPU o en navegador mediante WebAssembly o WebGPU, lo que reduce la barrera de despliegue en entornos sin GPU y en aplicaciones web. El modelo base reporta un WER_SCRIBE del 14,74 % en FLEURS-RO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + TDT transducer (decoder + joint network); cabeza CTC auxiliar no exportada |
| Parametros totales | aproximadamente 120 M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por frames de 40 ms; sin ventana de contexto declarada) |
| Tipos de cuantizacion | float32, fp16, int8 (cuantización dinámica de pesos MatMul y Gemm; convoluciones en float32) |
| Idiomas soportados | malabar (ml) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx` y variantes `.fp16`, `.int8`), más `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un Conformer híbrido TDT-CTC. La exportación ONNX selecciona el decodificador TDT y descarta la cabeza CTC auxiliar, generando dos grafos: el encoder, que transforma las características de audio en un vector por cada frame de 40 ms, y el decoder + joint network, que ejecuta un paso de decodificación. El front end de audio (80 bandas log-mel con normalización por característica, al estilo de NeMo) no forma parte de los ficheros ONNX y lo aporta `onnx-asr`. El vocabulario tiene 512 tokens SentencePiece más el blank.

El encoder se inicializa a partir del Conformer preentrenado MahaDhwani de AI4Bharat, con licencia MIT. Los detalles sobre datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la model card original para esa información. La exportación se realizó con `export_onnx.py` a partir del checkpoint `.nemo` original, con versiones fijadas (Python 3.11, nemo-toolkit 2.8.0rc0, torch 2.11.0, onnx 1.21.0, onnxruntime 1.32.0, onnxconverter-common 1.16.0) que reproducen los ficheros byte a byte. La decodificación es greedy TDT, la misma que la opción por defecto de NeMo.

## Capacidades

- Reconocimiento automático de voz (ASR) en malabar con transcripción en ortografía enriquecida: puntuación y numerales escritos.
- Salida con formato tipo documento mecanografiado, no transcripción literal sin formato.
- Inferencia sin PyTorch ni NeMo mediante ONNX Runtime.
- Ejecución en CPU (incluido navegador con WebAssembly) y en GPU (WebGPU en Chrome, CoreML en macOS con fp16).
- Entrada de audio a 16 kHz mono; `onnx-asr` remuestrea otras frecuencias de WAV.
- Soporte de cuantización seleccionable en carga (float32, fp16, int8) descargando solo la variante elegida.
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en malabar: el modelo convierte audio de 16 kHz en texto con puntuación y numerales, adecuado para actas y notas que requieran formato legible.
- Subtitulado y documentación de contenido audiovisual en malabar: la salida con puntuación reduce el postprocesado necesario para generar subtítulos.
- Aplicaciones web de dictado sin backend GPU: la variante int8 (201 MB) puede ejecutarse en el navegador con WebAssembly, permitiendo transcripción local sin enviar audio a servidores.
- Digitalización de archivos orales y corpus lingüísticos: útil para proyectos de preservación del malabar donde se necesita transcripción con formato documental.
- Asistentes de voz para atención al ciudadano en malabar: integrable mediante ONNX Runtime en servicios de CPU, con latencia adecuada para turnos cortos.
- Procesamiento por lotes en entornos sin PyTorch: al cargarse con `onnx-asr`, se integra en pipelines Python existentes sin dependencias de NeMo.
- Aplicaciones móviles o de escritorio multiplataforma: los bindings de ONNX Runtime permiten portar el modelo a otros lenguajes fuera de Python.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WER_SCRIBE en FLEURS-RO | 14,74 % | Dato reportado en la model card original; métrica con ortografía enriquecida |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de ficheros, float32 ocupa 500 MB, fp16 250 MB e int8 201 MB en disco, con requisitos de memoria en inferencia del mismo orden.
- GPU recomendadas: no especificadas; la variante fp16 se ha probado con WebGPU en Chrome y CoreML en macOS.
- Cabe en GPU de consumo: sí, por el tamaño reducido (250 MB en fp16); no se indican modelos concretos de GPU.
- Despliegue: ONNX Runtime (Python, otros lenguajes con bindings), `onnx-asr` (pip install "onnx-asr[cpu,hub]"), navegador vía WebAssembly (int8) o WebGPU (fp16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de ASR en malabar con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo específico para malabar; no soporta otros idiomas.
- El front end de audio no está incluido en los ficheros ONNX; es necesario aportarlo (por ejemplo, con `onnx-asr`).
- La cabeza CTC auxiliar no se exporta; solo se dispone de decodificación TDT greedy.
- La exportación está fijada a versiones concretas de librerías; versiones más recientes de torch u onnx producen ficheros con diferencias en bytes.
- No se dispone de información sobre sesgos, tasa de alucinación o robustez ante ruido en la documentación proporcionada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar las referencias de la model card original.
- El encoder deriva del Conformer MahaDhwani de AI4Bharat (licencia MIT); conviene revisar las condiciones de atribución combinadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; validación comunitaria inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trysem/koyal-ml-120m
- Modelo base original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
- Repositorio `onnx-asr`: https://github.com/istupakov/onnx-asr
- NeMo Toolkit: https://github.com/NVIDIA-NeMo/NeMo
- Conformer preentrenado MahaDhwani de AI4Bharat: no disponible en la información proporcionada
