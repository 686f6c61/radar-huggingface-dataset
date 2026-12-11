# pantafive/gigaam-v3-e2e-rnnt-mlx

## Resumen

GigaAM v3 E2E RNN-T para MLX es una conversión de los pesos del modelo de reconocimiento automático del habla (ASR) GigaAM v3 de Sber (ai-sage), adaptada para ejecutarse en Apple Silicon mediante el framework MLX a través de la librería gigaam-swift. El modelo original realiza transcripción de ruso de extremo a extremo con un decodificador RNN-T (Recurrent Neural Network Transducer), produciendo texto con puntuación, mayúsculas y dígitos, sin necesidad de un modelo de lenguaje externo para el formateo.

La relevancia de esta ficha reside en que permite ejecutar un sistema ASR de calidad en hardware de consumo Apple (chips M-series) sin depender de CUDA ni de infraestructura en la nube. El repositorio incluye además el detector de actividad de voz (VAD) de GigaAM, lo que facilita pipelines de segmentación y transcripción completos.

El modelo cuenta con 222.519.937 parámetros (aproximadamente 222,5 millones), un tamaño de repositorio de 0,5 GB y está publicado bajo licencia MIT. Está especializado exclusivamente en ruso y su conversión preserva el dtype original de cada tensor del checkpoint, verificado bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) de extremo a extremo sobre encoder de GigaAM v3 |
| Parametros totales | 222.519.937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors con dtype original del checkpoint) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Modelo base | ai-sage/GigaAM-v3 |
| Biblioteca | mlx |
| Tamano del repositorio | 0,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de extremo a extremo basado en un decodificador RNN-T, que combina un encoder acústico con un predictor y una red conjunta para alinear secuencias de audio con tokens de texto. La conversión a MLX mantiene la arquitectura del checkpoint original de GigaAM v3 (`v3_e2e_rnnt.ckpt`) y su tokenizador SentencePiece (`v3_e2e_rnnt_tokenizer.model`). El repositorio incluye también el detector de actividad de voz `vad.ckpt` en el subdirectorio `vad/`.

Los detalles de entrenamiento del modelo original (número de horas de audio, composición del dataset, uso de RLHF o fine-tuning) no están disponibles en la información proporcionada. La conversión se realizó con la herramienta `gigaam-convert` de gigaam-swift en el commit 667746a, preservando el dtype de cada tensor y comparándolo bit a bit con el checkpoint de referencia (GigaAM en el commit 323ca69). El archivo `SOURCE.json` documenta la URL y el SHA-256 de cada fichero fuente.

## Capacidades

- Reconocimiento automático del habla en ruso con salida de texto que incluye puntuación, mayúsculas y dígitos.
- Transcripción de extremo a extremo sin necesidad de un modelo de lenguaje externo para el formateo.
- Detección de actividad de voz (VAD) integrada mediante el checkpoint `vad.ckpt` incluido en el repositorio.
- Ejecución nativa en Apple Silicon a través de MLX y la librería gigaam-swift.
- Verificación de integridad de los pesos: la librería comprueba el tamaño y el SHA-256 de cada fichero al descargar la revisión fijada.
- No se documentan capacidades de tool calling, agentes, visión, audio distinto de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en macOS: el modelo convierte audio en texto ruso con puntuación y mayúsculas, adecuado para integrarse en aplicaciones nativas de Apple Silicon mediante gigaam-swift.
- Subtitulado de vídeo en ruso: el pipeline puede segmentar el audio con el VAD incluido y transcribir cada segmento, generando subtítulos con formato correcto.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en local sobre MLX, permite dictado sin enviar audio a servidores externos, con implicaciones positivas para la privacidad.
- Procesamiento por lotes de archivos de audio en un Mac: la naturaleza offline del modelo permite transcribir colecciones de grabaciones sin coste por API.
- Investigación en ASR sobre ruso: sirve como referencia reproducible para comparar el rendimiento de RNN-T en MLX frente a implementaciones en PyTorch.
- Prototipado de asistentes de voz locales: combinado con el VAD, permite construir un pipeline de detección de habla y transcripción en un único dispositivo.
- Archivado y búsqueda de contenido audiovisual: la transcripción generada facilita indexar y buscar dentro de grabaciones en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; al ejecutarse con MLX sobre Apple Silicon, consume memoria unificada. Con 222,5 millones de parámetros y un repositorio de 0,5 GB, la huella de memoria es reducida y cabe holgadamente en equipos con 8 GB de memoria unificada o superior.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se soportan GPU NVIDIA o AMD a través de esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPU de consumo NVIDIA.
- Opciones de despliegue: la vía documentada es la librería gigaam-swift, que descarga la revisión fijada y verifica tamaño y SHA-256 de cada fichero. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| pantafive/gigaam-v3-e2e-rnnt-mlx | 222,5 M | no disponible | ruso | MIT | safetensors / MLX |
| ai-sage/GigaAM-v3 (original) | no disponible | no disponible | ruso | MIT | checkpoint PyTorch / GigaAM |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | multilingue | MIT | safetensors / PyTorch, CTranslate2, etc. |
| Whisper small (OpenAI) | 244 M | 30 s de audio | multilingue | MIT | safetensors / PyTorch, CTranslate2, etc. |

La comparación con Whisper small es la más cercana en tamaño (244 M frente a 222,5 M), aunque Whisper es multilingüe y GigaAM v3 está especializado en ruso. No se dispone de datos de benchmarks que permitan comparar la precisión relativa entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en ruso; no soporta otros idiomas.
- No se documentan datos sobre sesgos del modelo original ni sobre su comportamiento con acentos, dialectos o audio ruidoso.
- Riesgo de alucinación inherente a los sistemas ASR: el decodificador puede generar texto plausible que no corresponde al audio, especialmente en segmentos con ruido o silencios mal delimitados.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base ai-sage/GigaAM-v3 y de los ficheros fuente originales.
- La conversión está ligada a la librería gigaam-swift y al runtime MLX; no es portable directamente a otros frameworks sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- No se documentan límites de longitud de audio ni de contexto; el uso con grabaciones largas requiere segmentación previa, para lo cual se incluye el VAD.
- Al ser una conversión de pesos, cualquier limitación del modelo base GigaAM v3 se hereda en esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pantafive/gigaam-v3-e2e-rnnt-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Repositorio gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit fijado): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
- Repositorio GigaAM original: https://github.com/salute-developers/GigaAM
- Código de referencia (commit fijado): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
