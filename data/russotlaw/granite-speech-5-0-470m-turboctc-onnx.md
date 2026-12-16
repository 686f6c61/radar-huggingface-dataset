# russotlaw/granite-speech-5.0-470m-turboctc-onnx

## Resumen

`russotlaw/granite-speech-5.0-470m-turboctc-onnx` es una conversión a ONNX en fp16 del modelo de reconocimiento automático del habla `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, publicada por el usuario `russotlaw` para que la aplicación de dictado Dictator pueda ejecutarlo con onnxruntime (DirectML o CPU) sin depender de PyTorch. IBM no publica una versión ONNX de este modelo, de modo que esta conversión cubre un hueco de despliegue en entornos Windows y dispositivos sin GPU NVIDIA.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) con 470 millones de parámetros y salida greedy sobre un vocabulario de 16384 tokens. Acepta características log-mel de 80 bins a 16 kHz (más deltas, con dos tramas apiladas) y produce una trama de salida cada 80 ms, escribiendo puntuación y mayúsculas de forma autónoma.

La relevancia de esta ficha radica en que permite ejecutar un ASR multilingüe (inglés, francés, alemán, español, portugués, italiano y japonés) en hardware modesto mediante un único grafo ONNX de aproximadamente 0,9 GB, con licencia Apache 2.0 y sin necesidad de framework de deep learning completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre encoder tipo transformer con block attention |
| Parametros totales | 470 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; una trama de salida cada 80 ms) |
| Tipos de cuantizacion | fp16 (pesos y operaciones en fp16, entradas y salidas en fp32) |
| Idiomas soportados | en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ctc470m_fp16_az0.onnx` + `ctc470m_fp16_az0.onnx.data`), tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla con cabeza CTC de IBM, con 470 millones de parámetros. La conversión a ONNX se realizó con el exportador dynamo de `torch.onnx` (opset 18) a partir del `model.safetensors` original. Durante la exportación se parcheó la block attention del encoder para que el padding de secuencia sea incondicional (el padding por filas de ceros es una operación nula); los logits parcheados y originales difieren en 0.

Posteriormente se convirtieron pesos y operaciones a fp16 con `onnxruntime.transformers.float16` manteniendo tipos de E/S en fp32 (`keep_io_types=True`). Todos los nodos `Reshape` se reescribieron de `allowzero=1` a `allowzero=0` para que DirectML acepte el grafo; como ninguna forma objetivo contiene un 0, el resultado no cambia y los logits de DirectML y CPU coinciden dentro de 5e-5. El `tokenizer.json` es el archivo original de IBM sin modificar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Decodificación CTC greedy con blank id 0 y una trama de salida cada 80 ms.
- Generación autónoma de puntuación y mayúsculas.
- Entrada de características log-mel de 80 bins a 16 kHz (n_fft 512, ventana 400, hop 160) más deltas, con dos tramas apiladas, en tensor float32 `[1, T, 320]`.
- Salida de logits float32 `[1, T/4, 16384]`.
- Ejecución con onnxruntime en DirectML o CPU, sin PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Aplicación de dictado en escritorio Windows: el modelo se integra en Dictator mediante onnxruntime con DirectML o CPU, permitiendo transcripción en tiempo real sin instalar PyTorch ni CUDA. Su tamaño de 0,9 GB y su salida cada 80 ms lo hacen adecuado para dictado continuo.
- Transcripción de reuniones y notas de voz en entornos sin GPU NVIDIA: al ejecutarse sobre DirectML, funciona en equipos con GPU integrada Intel o AMD y en CPU, cubriendo portátiles y estaciones de trabajo ofimáticas.
- Subtitulado y transcripción multilingüe de contenido audiovisual: el soporte de siete idiomas permite procesar material en inglés, francés, alemán, español, portugués, italiano y japonés con un único modelo.
- Pipelines de accesibilidad en aplicaciones web o de escritorio: la conversión ONNX facilita el despliegue embebido en aplicaciones nativas que necesitan transcripción local sin enviar audio a la nube.
- Procesamiento por lotes de grabaciones de atención al cliente: la naturaleza CTC permite decodificación greedy eficiente sobre audios de duración variable, útil para transcripciones masivas en servidores con CPU.
- Integración en sistemas de búsqueda de voz y asistentes locales: el modelo puede alimentar índices de texto a partir de audio en aplicaciones de productividad que requieren privacidad y funcionamiento offline.
- Evaluación comparativa de ASR en fp16 frente al modelo original en fp32: al conservar logits equivalentes (diferencia inferior a 5e-5 entre DirectML y CPU), sirve como referencia para validar conversiones ONNX propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que únicamente se midió el inglés para Dictator, sin aportar métricas numéricas (WER u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX en fp16 ocupa aproximadamente 0,9 GB en disco (`ctc470m_fp16_az0.onnx.data` de 945.922.048 bytes más el grafo de 2.776.302 bytes); el consumo en memoria durante la inferencia es del orden de 1 a 2 GB, dependiendo de la duración del audio y del backend.
- GPU recomendadas: no se especifican modelos concretos; el backend DirectML cubre GPUs Intel, AMD y NVIDIA en Windows, y también se contempla ejecución en CPU.
- Cabe en GPU de consumo: sí, por su tamaño reducido (470 millones de parámetros en fp16) es viable en GPUs de gama baja y en GPU integradas compatibles con DirectML.
- Opciones de despliegue: onnxruntime con DirectML o CPU (objetivo principal de esta conversión); también es posible ejecutarlo con onnxruntime estándar en Linux o macOS, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles. La model card solo indica una trama de salida cada 80 ms como referencia temporal de la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| russotlaw/granite-speech-5.0-470m-turboctc-onnx | 470 M | no disponible | no disponible | Apache 2.0 | ONNX (fp16) en Hugging Face |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470 M | no disponible | no disponible | Apache 2.0 | safetensors en Hugging Face |
| Whisper large-v3 (referencia de la categoría) | ~1.550 M | 30 s por ventana | no disponible en esta ficha | MIT | múltiples formatos (incluido ONNX comunitario) |

La comparativa se limita al modelo base de IBM y a Whisper como referencia habitual de ASR multilingüe; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es una conversión comunitaria (no oficial de IBM); la validez de los logits depende de las modificaciones aplicadas (patched block attention, fp16, reescritura de `Reshape`), aunque el autor reporta equivalencia numérica dentro de 5e-5 entre DirectML y CPU.
- Solo se midió el inglés en la aplicación Dictator; el rendimiento en francés, alemán, español, portugués, italiano y japonés no está verificado por el autor de la conversión.
- Al ser un modelo CTC con decodificación greedy, no incorpora corrección de contexto ni modelos de lenguaje externos; la precisión en dominios especializados puede ser limitada.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; como todo ASR, puede producir transcripciones erróneas en audio con ruido, acentos marcados o vocabulario técnico.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los archivos `LICENSE` y `NOTICE` de IBM según la sección 4(b) de la licencia.
- El modelo está pensado para onnxruntime con DirectML o CPU; no se garantiza compatibilidad con otros runtimes ONNX ni con aceleradores como TensorRT sin validación adicional.
- La longitud de contexto y el comportamiento con audios muy largos no están documentados; la salida crece como T/4 tramas, por lo que audios extensos requieren gestión de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/russotlaw/granite-speech-5.0-470m-turboctc-onnx
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Repositorio de la conversión: no disponible
- Paper: no disponible
- Blog o demo: no disponible
