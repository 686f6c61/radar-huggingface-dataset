# Younicorn/distil-medium.en-ONNX

## Resumen

Younicorn/distil-medium.en-ONNX es una redistribución en formato ONNX del modelo de reconocimiento automático del habla distil-whisper/distil-medium.en, desarrollado originalmente por el equipo Distil-Whisper de Hugging Face. El autor de esta conversión es el usuario Younicorn, que publica en un único repositorio todos los grafos ONNX del modelo en distintas precisiones numéricas, con los pesos externos almacenados en ficheros adyacentes con extensión `.onnx_data`. El objetivo es permitir que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) cargue el modelo directamente sin necesidad de convertir pesos.

El modelo subyacente es un Whisper medium destilado para transcripción en inglés, con aproximadamente 394 millones de parámetros, pensado para reducir la latencia y el coste computacional del Whisper medium original manteniendo una calidad de transcripción cercana. Esta versión ONNX añade valor al ofrecer variantes cuantizadas (fp16, q4f16, q8 y la propietaria yd-q4sf16) con métricas de calidad, velocidad y VRAM medidas sobre una RTX 4070 Ti de 12 GB, lo que facilita la elección de precisión según el hardware disponible.

La relevancia actual radica en la creciente demanda de despliegues de ASR en entornos heterogéneos (servidores con GPU, portátiles, navegadores vía WebGPU y WebAssembly) donde ONNX Runtime ofrece portabilidad frente a frameworks específicos. El repositorio ocupa 2,8 GB y se publica bajo licencia MIT, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium destilado) |
| Parametros totales | no disponible (el modelo base distil-whisper/distil-medium.en tiene aproximadamente 394 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16, q4f16, q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media); se mencionan mxfp4, fp8 e int16 sin metricas publicadas |
| Idiomas soportados | ingles (modelo `.en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base distil-whisper/distil-medium.en sigue la arquitectura encoder-decoder de Whisper (transformer con atención multi-cabeza, embeddings posicionales sinusoidales y vocabulario multilingüe reducido al inglés en esta variante). La destilación se realizó a partir de Whisper large-v3 siguiendo la metodología del equipo Distil-Whisper, que entrena al modelo pequeño para imitar las predicciones del grande sobre un corpus de audio pseudo-etiquetado, reduciendo el número de capas del decoder y manteniendo la calidad de transcripción en inglés.

Esta redistribución no aporta entrenamiento nuevo: el autor ha convertido los pesos a grafos ONNX y ha generado las variantes cuantizadas. La innovación técnica destacable es la precisión propietaria `yd-q4sf16` (Youni Dynamic), que promedia 4,5 bits por peso con cómputo en float16 y está diseñada para ejecutarse en GPU, CPU y WebAssembly, con la salvedad de que WebGPU solo se activa cuando ninguna MatMul queda a 8 bits. El autor indica que las variantes que perdían calidad fueron eliminadas y que los grafos float32 de referencia no se publican.

## Capacidades

- Transcripción de audio en inglés (speech-to-text) con marcas de tiempo a nivel de segmento.
- Reconocimiento robusto a ruido moderado y a distintos acentos del inglés, heredado del entrenamiento de Whisper.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WebAssembly.
- Cuantización seleccionable según el compromiso calidad/velocidad/VRAM.
- No soporta tool calling ni function calling.
- No está orientado a razonamiento multi-paso ni a comportamiento agente.
- Capacidades multilingües limitadas al inglés (variante `.en`).
- No incluye visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa audio de hasta 30 s por ventana con marcas de tiempo, adecuado para generar actas automáticas en herramientas internas.
- Subtitulado de vídeo en inglés: la salida con timestamps permite generar ficheros SRT directamente, y la variante `q4f16` (490 MB) cabe en portátiles con GPU modesta.
- ASR en el navegador: la variante `yd-q4sf16` está pensada para WebGPU y WebAssembly, lo que permite transcripción en cliente sin enviar audio a un servidor.
- Servicio de transcripción en servidor con GPU: la variante `fp16` ofrece WER de 8,00 % en FLEURS-en a 51,4 veces tiempo real con 1.273 MB de VRAM, adecuada para pipelines de alto volumen.
- Procesamiento por lotes en CPU: la variante `q8` (590 MB) está orientada a CPU y permite desplegar transcripción en máquinas sin GPU.
- Integración en aplicaciones .NET o C++: al ser ONNX puro, se puede enlazar con ONNX Runtime en entornos empresariales donde no se dispone de Python.
- Preprocesado de datasets de audio: transcripción masiva de corpus en inglés para etiquetado o búsqueda semántica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo indicación:

| Precision | Tamano | Calidad (WER FLEURS-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.168 MB | 8,00 % | 51,4x tiempo real | 1.273 MB |
| q4f16 | 490 MB | 7,79 % | 52,9x tiempo real | 762 MB |
| q8 | 590 MB | 8,40 % | no disponible (CPU) | no disponible (CPU) |
| yd-q4sf16 | 519 MB | 7,90 % | ≈ 53,8x tiempo real | ≈ 670 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de ASR y no de lenguaje generativo. Tampoco hay comparación directa con el modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 670 MB (`yd-q4sf16`) y 1.273 MB (`fp16`) según la tabla del autor.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; el autor midió sobre RTX 4070 Ti de 12 GB, pero el consumo real es inferior a 1,3 GB, por lo que cabe en GPUs consumer de gama media y baja (por ejemplo, RTX 3060 de 6 GB o superiores).
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 51,4x tiempo real con `fp16`, 52,9x con `q4f16` y aproximadamente 53,8x con `yd-q4sf16` en la RTX 4070 Ti; sin datos para `q8` en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-en | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distil-medium.en-ONNX | aprox. 394 M (base) | audio 30 s | 7,79–8,40 % (segun precision) | MIT | ONNX |
| distil-whisper/distil-medium.en | aprox. 394 M | audio 30 s | no disponible en esta ficha | MIT | safetensors / PyTorch |
| whisper-medium (OpenAI) | 769 M | audio 30 s | no disponible en esta ficha | MIT | PyTorch |
| whisper-small (OpenAI) | 244 M | audio 30 s | no disponible en esta ficha | MIT | PyTorch |

La comparativa se limita a parámetros y licencia porque la información proporcionada no incluye WER de los modelos alternativos. La ventaja principal de esta ficha es el formato ONNX con cuantizaciones listas para producción, que no ofrecen los repositorios originales en PyTorch.

## Limitaciones y advertencias

- Solo transcribe inglés; no soporta otros idiomas.
- Ventana de audio de 30 s por segmento, propia de Whisper; audios más largos requieren troceado y concatenación con solapamiento.
- Riesgo de alucinación en audio con ruido, silencios largos o habla no inglesa, comportamiento conocido de la familia Whisper.
- Sesgos heredados del corpus de entrenamiento de Whisper (predominio de inglés estadounidense y europeo, posibles diferencias de rendimiento por acento).
- La variante `yd-q4sf16` es una cuantización propietaria del autor; su comportamiento en WebGPU depende de que ninguna MatMul quede a 8 bits, lo que puede degradar el rendimiento en algunos navegadores.
- Las variantes `mxfp4`, `fp8` e `int16` se mencionan sin métricas publicadas; no se recomienda su uso en producción sin validación previa.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base (también MIT según la model card).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes de terceros sobre su comportamiento en producción.
- El autor no publica los grafos float32 de referencia, lo que dificulta auditar la fidelidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
- Repositorio del proyecto Distil-Whisper: no disponible en la información proporcionada
- Paper de Distil-Whisper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
