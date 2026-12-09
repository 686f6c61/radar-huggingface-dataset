# wojtke/fastconformer-pl-stream-109m

## Resumen

El modelo `wojtke/fastconformer-pl-stream-109m` es una adaptación al polaco de la arquitectura FastConformer de NVIDIA, derivada del checkpoint base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado a inferencia en streaming, con un tamaño de aproximadamente 109 millones de parámetros y exportación a ONNX, lo que facilita su despliegue en entornos de producción con baja latencia.

El modelo resuelve el problema del reconocimiento de voz en polaco en tiempo real, una tarea para la que existen pocos modelos abiertos de calidad y menos aún con soporte nativo de streaming. Al estar construido sobre NeMo, hereda las capacidades de decodificación CTC y atención por chunks de la familia FastConformer, lo que permite procesar audio de forma incremental sin necesidad de esperar a la totalidad de la señal.

Su relevancia actual radica en la combinación de tres factores: licencia de evaluación, tamaño reducido (apto para hardware modesto) y formato ONNX listo para producción. Sin embargo, la licencia de solo evaluación y el acceso restringido limitan seriamente su uso comercial, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Conformer con atención por chunks para streaming), con cabeza CTC |
| Parametros totales | ~109 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de streaming por chunks, no especificada) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | Polaco (pl) |
| Licencia | other (evaluation-only) |
| Formato de pesos | ONNX, NeMo (formato nativo de la librería NeMo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer, una variante del Conformer que reduce el coste computacional mediante downsampling de la secuencia de entrada y atención con ventanas limitadas, lo que habilita el procesamiento en streaming. El modelo incorpora una cabeza de decodificación CTC, tal como indica la etiqueta `ctc`, y se distribuye en formato ONNX, lo que sugiere una orientación clara a inferencia en producción sin dependencia del framework de entrenamiento.

No se dispone de información sobre el dataset de entrenamiento específico para la adaptación al polaco: no se documentan el número de horas de audio, la composición del corpus, ni si se aplicaron técnicas de fine-tuning supervisado, destilación o regularización. El modelo base es el checkpoint multilingüe en inglés de NVIDIA con soporte de streaming (`stt_en_fastconformer_hybrid_large_streaming_multi`), sobre el que se habría realizado el ajuste al polaco. Tampoco se detalla si hubo entrenamiento con CTC o con decodificación híbrida CTC/atención en la adaptación final.

## Capacidades

- Reconocimiento automático del habla en polaco, incluyendo transcripción de audio en tiempo real mediante streaming.
- Decodificación CTC, adecuada para inferencia de baja latencia y alineamiento temporal.
- Procesamiento incremental de audio por chunks, apto para aplicaciones de dictado y subtitulado en vivo.
- Exportación a ONNX, lo que permite ejecución en runtimes ligeros (ONNX Runtime) y despliegue en CPU o GPU sin NeMo.
- No se documentan capacidades de traducción, diarización, puntuación automática ni detección de idioma.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidad multilingüe limitada al polaco; el modelo base era multilingüe en inglés, pero la adaptación se restringe a `pl`.

## Casos de uso

- Subtitulado en directo de reuniones y webinars en polaco: el modo streaming permite emitir transcripciones parciales con baja latencia, adecuado para plataformas de videoconferencia que necesiten subtítulos en tiempo real.
- Dictado por voz en aplicaciones de productividad: el tamaño de 109 M y la exportación ONNX permiten ejecutar el modelo en local (incluso en CPU) dentro de editores de texto o herramientas de notas, preservando la privacidad del audio.
- Transcripción de atención al cliente: integrado en un pipeline de telefonía o chat de voz, el modelo puede convertir llamadas en polaco en texto para análisis posterior, búsqueda o cumplimiento normativo.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de podcasts, grabaciones de clases o archivos multimedia en polaco para alimentar motores de búsqueda semántica.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo real en retransmisiones o eventos presenciales con captación de audio en directo.
- Automatización de actas y notas de reunión: combinado con un modelo de lenguaje posterior, el ASR en streaming puede alimentar sistemas de resumen automático en entornos corporativos polacos.
- Investigación en ASR de bajos recursos: sirve como punto de partida para fine-tuning en otras lenguas eslavas o para experimentos de destilación y cuantización sobre FastConformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los ~109 M de parámetros, y del orden de 200-400 MB en cuantizaciones de 8 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobradamente dimensionadas y permiten lotes grandes o múltiples streams concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo reciente (GTX 1650, RTX 3050, RTX 4060 o superiores) e incluso en CPU para un único stream.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), NeMo Toolkit (framework de origen), y potencialmente servidores compatibles con ONNX como Triton Inference Server. No se documenta soporte directo en vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput estimados: no disponibles; dependen del tamaño de chunk configurado en el modo streaming y del hardware. El tamaño reducido sugiere latencias de decenas de milisegundos por chunk en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| wojtke/fastconformer-pl-stream-109m | ~109 M | Streaming ASR | pl | evaluation-only | ONNX, NeMo |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | no disponible (large) | Streaming ASR | en (multilingüe en origen) | no disponible | NeMo |
| Whisper (large-v3) | ~1.550 M | ASR por lotes (no streaming nativo) | multilingüe | MIT | safetensors, GGUF |
| Whisper (small) | ~244 M | ASR por lotes | multilingüe | MIT | safetensors, GGUF |

La comparativa con Whisper es orientativa: Whisper no está diseñado para streaming nativo y su licencia MIT facilita el uso comercial, frente a la licencia de solo evaluación de este modelo. El modelo base de NVIDIA es el antecesor directo y comparte arquitectura, pero está orientado al inglés.

## Limitaciones y advertencias

- Licencia `other` con restricción de solo evaluación: no se permite el uso comercial sin autorización expresa; es un caveat crítico para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la integración automatizada.
- Entrenado únicamente para polaco; no debe esperarse un rendimiento aceptable en otras lenguas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico no visto durante el entrenamiento.
- No se documentan sesgos específicos del corpus de entrenamiento, pero al ser una adaptación de un modelo base en inglés, pueden persistir sesgos heredados.
- Ausencia de información sobre el dataset de adaptación impide evaluar la cobertura de dominios (médico, legal, técnico).
- El modo streaming introduce errores de frontera entre chunks que no aparecen en la transcripción por lotes.
- No se documentan métricas de WER ni comparativas con otros modelos en polaco, lo que dificulta la validación objetiva antes de adoptarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wojtke/fastconformer-pl-stream-109m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Documentación de NeMo Toolkit (NVIDIA): https://github.com/NVIDIA/NeMo
- Documentación de ONNX Runtime: https://onnxruntime.ai/
