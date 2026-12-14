# pantafive/gigaam-multilingual-v2-rnnt-mlx

## Resumen

GigaAM Multilingual v2 RNN-T para MLX es una conversión de pesos del modelo de reconocimiento automático del habla GigaAM-Multilingual-v2 de ai-sage (SberDevices), adaptada por el desarrollador independiente pantafive para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo original es un sistema ASR entrenado para transcribir voz en 21 idiomas con detección automática de lengua, y esta versión concreta incorpora los decodificadores RNN-T (transductor recurrente neuronal) del checkpoint original.

La relevancia de esta ficha radica en que permite ejecutar un motor ASR multilingüe de aproximadamente 776 millones de parámetros de forma local en hardware Apple, sin depender de servicios en la nube. La conversión preserva el dtype de cada tensor del checkpoint original y verifica la integridad bit a bit, lo que la hace adecuada para entornos donde la reproducibilidad y la privacidad del audio son requisitos.

El paquete incluye además el detector de actividad de voz (VAD) de GigaAM y dos tokenizadores (texto formateado y texto crudo), lo que habilita flujos de transcripción con segmentación y streaming. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor recurrente neuronal) sobre encoder de GigaAM Multilingual v2 |
| Parametros totales | 776.477.605 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors con dtype original del checkpoint) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR basado en un encoder acústico de GigaAM Multilingual v2 acoplado a un decodificador RNN-T. La variante RNN-T permite transcripción en streaming, ya que el transductor puede emitir tokens de forma incremental a medida que llega el audio, a diferencia de arquitecturas seq2seq que requieren la secuencia completa. El paquete incluye dos tokenizadores diferenciados: uno para texto formateado (con puntuación y mayúsculas) y otro para texto crudo, lo que da control sobre el estilo de salida.

Los detalles de entrenamiento del modelo original (número de horas de audio, composición del dataset, uso de técnicas de aumento de datos o ajuste fino) no están disponibles en la información proporcionada. La conversión a MLX mantiene cada tensor con el dtype del checkpoint y realiza una comparación bit a bit contra el original, lo que garantiza fidelidad numérica respecto a la referencia. El código de referencia corresponde a GigaAM en el commit 323ca69 y el conversor a gigaam-swift en el commit 89a7fc8.

## Capacidades

- Reconocimiento automático del habla en 21 idiomas con detección automática de la lengua de entrada.
- Transcripción en modo streaming gracias al decodificador RNN-T.
- Salida en dos formatos: texto formateado (con puntuación y capitalización) y texto crudo.
- Detección de actividad de voz (VAD) integrada mediante el modelo `vad.ckpt` incluido en el paquete.
- Ejecución local en Apple Silicon mediante MLX, sin llamadas a servicios externos.
- Verificación de integridad de pesos (tamaño y SHA-256 por archivo) en la carga a través de la librería.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción local de reuniones en Apple Silicon: el modelo procesa audio en 21 idiomas con detección automática de lengua, manteniendo el audio en el dispositivo y evitando el envío a servicios en la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Subtitulado en directo de vídeo o streaming: el decodificador RNN-T permite emitir transcripciones de forma incremental, lo que encaja en pipelines de subtitulado con latencia baja.
- Archivado y búsqueda de contenido audiovisual: la salida en texto formateado con puntuación facilita la indexación y el análisis posterior de grandes volúmenes de grabaciones multilingües.
- Atención al cliente con análisis de llamadas: la combinación de VAD y ASR permite segmentar turnos de habla y transcribir conversaciones en varios idiomas para su revisión o cumplimiento normativo.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en aplicaciones macOS o iOS que aprovechen MLX y el hardware Neural Engine/GPU de Apple.
- Investigación en lingüística computacional: el soporte de 21 lenguas, incluidas varias de la familia túrquica y del Cáucaso, permite estudios comparativos de ASR sin depender de APIs propietarias.
- Preprocesado de datasets de voz: transcripción por lotes en local para generar corpus etiquetados antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1,6 GB en safetensors; en ejecución sobre Apple Silicon la memoria unificada necesaria es del orden de 2-4 GB, dependiendo del búfer de audio y del runtime de MLX.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores), ya que MLX no se ejecuta de forma nativa en GPU NVIDIA ni en CPU x86 convencional.
- No cabe en GPU de consumo tipo RTX 4090 mediante esta conversión, porque el formato es específico de MLX; para CUDA habría que usar el checkpoint original de GigaAM.
- Despliegue: librería gigaam-swift sobre MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no soportan esta arquitectura ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia | Runtime |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 RNN-T MLX (este) | 776 M | 21 | Sí (RNN-T) | MIT | MLX (Apple Silicon) |
| Whisper large-v3 (OpenAI) | ~1.550 M | ~99 | No nativo | MIT | PyTorch, CTranslate2, whisper.cpp |
| GigaAM Multilingual v2 original (ai-sage) | no disponible | 21 | Según variante | MIT | PyTorch |

La comparación con Whisper large-v3 es la más directa por categoría (ASR multilingüe de pesos abiertos): Whisper cubre más idiomas y tiene un ecosistema de despliegue mucho más amplio, mientras que este modelo ofrece streaming nativo vía RNN-T y una huella de memoria menor. No se dispone de métricas de WER comparativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La conversión está atada a MLX y Apple Silicon; no es portable a CUDA sin recurrir al checkpoint original.
- No se documentan métricas de calidad (WER/CER) para esta conversión, por lo que el rendimiento real por idioma debe validarse empíricamente.
- El rendimiento puede variar notablemente entre los 21 idiomas; los de menor representación (ba, tk, tg, tt) probablemente tengan mayor tasa de error, aunque no hay datos publicados que lo confirmen.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, inherente a los sistemas ASR.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base ai-sage/GigaAM-Multilingual-v2 y las condiciones de uso de los datos de entrenamiento originales antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.
- La fecha de creación del repositorio (2026-12-14) debe verificarse, ya que puede tratarse de un artefacto de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/pantafive/gigaam-multilingual-v2-rnnt-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Librería gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit): https://github.com/pantafive/gigaam-swift/tree/89a7fc89db2718d9fd51e884cd3d4928e7829d2d
- Código de referencia GigaAM (commit): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
- Repositorio GigaAM: https://github.com/salute-developers/GigaAM
