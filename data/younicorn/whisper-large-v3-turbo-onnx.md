# Younicorn/whisper-large-v3-turbo-ONNX

## Resumen

Younicorn/whisper-large-v3-turbo-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-large-v3-turbo, publicada por el usuario Younicorn. El repositorio empaqueta en un único lugar los grafos ONNX del modelo base en varias precisiones (fp16, fp8, int16, q4f16 y q8f16), con los pesos externos en ficheros `*.onnx_data` junto a cada grafo. El objetivo es que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar el modelo directamente sin depender del ecosistema PyTorch.

La relevancia de esta ficha está en la portabilidad: al ofrecer variantes cuantizadas en un solo repositorio, permite desplegar Whisper large-v3-turbo en entornos muy distintos, desde GPUs de consumo con WebGPU hasta NPUs y ejecución en CPU o wasm. El autor documenta métricas de calidad (WER, fidelidad a float32) y de rendimiento (velocidad relativa al tiempo real y VRAM) medidas sobre una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29.

Se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: hereda la arquitectura y el conocimiento de Whisper large-v3-turbo de OpenAI y la licencia MIT del modelo base. No hay información sobre el pipeline declarado en la ficha de Hugging Face ni sobre los idiomas soportados más allá de las evaluaciones en inglés y francés que aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible (evaluado en la model card en inglés y francés) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para reconocimiento automático de voz y tareas relacionadas (transcripción, detección de idioma, marcas temporales). Esta publicación no entrena ni ajusta el modelo: se limita a exportarlo a ONNX y a generar variantes cuantizadas a partir de un grafo de referencia en float32 que, según el autor, no se publica. Las precisiones disponibles son fp16 (pesos y cómputo en float16), fp8 (pesos y activaciones en FP8 E4M3, W8A8), int16 (activaciones int16 y pesos int8, A16W8), q4f16 (pesos de 4 bits con cómputo float16) y q8f16 (pesos de 8 bits con cómputo float16).

No se proporcionan datos sobre el conjunto de entrenamiento original, el número de tokens, ni sobre procesos de RLHF o DPO, ya que corresponden al modelo base de OpenAI y no se detallan en esta conversión. La innovación técnica de este repositorio es la ingeniería de exportación y cuantización: el autor indica que las variantes que perdían calidad fueron eliminadas y no se listan, y que las métricas de velocidad y VRAM solo se aportan cuando se midieron en las condiciones propias de cada precisión. Las variantes fp8 e int16 están pensadas para hardware FP8 y NPUs respectivamente, mientras que fp16, q4f16 y q8f16 cubren GPU, WebGPU y wasm.

## Capacidades

- Transcripción de voz a texto, con evaluación documentada en inglés (fleurs-en) y francés (fleurs-fr), incluyendo audio de formato largo (long-fr).
- Detección de idioma: la model card reporta una precisión del 100,00 % en la tarea de identificación de idioma sobre fleurs-5.
- Memoria y seguimiento de ondas: se documenta una métrica de "memory waves-fr" con valores de retención (held) para cada precisión.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Selección de precisión según el hardware disponible, con cinco variantes cuantizadas en un mismo repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción propia de Whisper.

## Casos de uso

- Transcripción por lotes en servidores con GPU: usar la variante fp16 (2.280 MB, 34,8 veces tiempo real y 3.149 MB de VRAM en una RTX 4070 Ti) para procesar archivos de audio largos con la máxima calidad documentada.
- Despliegue en navegador: la variante q4f16 (1.017 MB) está indicada para WebGPU y permite transcripción en cliente sin enviar audio a un servidor, útil en aplicaciones web de dictado o subtitulado.
- Subtitulado de vídeo en tiempo real: q8f16 (1.549 MB, 45,1 veces tiempo real, 1.907 MB de VRAM) ofrece un equilibrio entre velocidad y WER (4,71 % en fleurs-en) adecuado para pipelines de generación de subtítulos.
- Ejecución en CPU o entornos wasm: la variante q8f16 está marcada como compatible con wasm, lo que permite integrar transcripción en aplicaciones de escritorio o edge sin GPU dedicada.
- Inferencia en NPU: la variante int16 (1.397 MB, fidelidad 0,994 respecto a float32) está pensada para aceleradores NPU en dispositivos de bajo consumo.
- Aceleración con hardware FP8 o TensorRT: la variante fp8 (994 MB, fidelidad 0,908) está orientada a CUDA y TensorRT en GPUs con soporte FP8, reduciendo el uso de memoria en entornos de producción.
- Integración en aplicaciones C++ o C#: al ser grafos ONNX con pesos externos, se pueden cargar desde cualquier runtime ONNX sin dependencia de PyTorch, lo que facilita su inclusión en software de escritorio nativo.

## Benchmarks y rendimiento

Datos extraídos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precisión sea solo CPU. La calidad se expresa con la métrica propia de cada tarea (menor es mejor para WER y MASE; mayor es mejor para el resto) o como fidelidad a float32 (similitud coseno de las salidas respecto al grafo float32, donde 1 es idéntico).

| precision | tamano | ejecuta en | calidad | velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 2.280 MB | GPU, WebGPU | idioma fleurs-5: 100,00 % · memory waves-fr: 3179,24 · transcripción fleurs-en: WER 6,63 % · transcripción fleurs-fr: WER 4,94 % · transcripción long-fr: WER 9,77 % | 34,8x tiempo real | 3.149 MB |
| fp8 | 994 MB | CUDA, TensorRT | fidelidad a float32: 0,908 | no disponible | no disponible |
| int16 | 1.397 MB | NPU | fidelidad a float32: 0,994 | no disponible | no disponible |
| q4f16 | 1.017 MB | GPU, WebGPU | idioma fleurs-5: 100,00 % · memory waves-fr: 2134,73 · transcripción fleurs-en: WER 5,37 % · transcripción fleurs-fr: WER 5,13 % · transcripción long-fr: WER 9,49 % | 48,7x tiempo real | 1.971 MB |
| q8f16 | 1.549 MB | GPU, wasm | idioma fleurs-5: 100,00 % · memory waves-fr: 2425,73 · transcripción fleurs-en: WER 4,71 % · transcripción fleurs-fr: WER 5,72 % · transcripción long-fr: WER 8,95 % | 45,1x tiempo real | 1.907 MB |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM medida: 3.149 MB para fp16, 1.971 MB para q4f16 y 1.907 MB para q8f16, sobre una RTX 4070 Ti de 12 GB.
- GPU recomendadas: la model card cita la RTX 4070 Ti como plataforma de medida; fp8 requiere hardware con soporte FP8 (CUDA, TensorRT) e int16 está orientado a NPUs.
- Cabe en GPUs de consumo: las variantes q4f16 y q8f16 ocupan menos de 2 GB de VRAM, por lo que son viables en tarjetas de gama media y en entornos WebGPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, wasm y NPU; fp8 también vía TensorRT.
- Latencia y throughput: entre 34,8x y 48,7x tiempo real según la precisión (fp16, q4f16 y q8f16); no hay cifras de velocidad para fp8 ni int16.
- Tamaño del repositorio: 7,2 GB en total, al incluir todas las precisiones y sus pesos externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad documentada | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/whisper-large-v3-turbo-ONNX | no disponible | no disponible | WER 4,71-6,63 % en fleurs-en según precisión | MIT | ONNX (múltiples precisiones) |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible en esta ficha | MIT | PyTorch/safetensors |
| openai/whisper-large-v3 | no disponible | no disponible | no disponible en esta ficha | MIT | PyTorch/safetensors |

La comparación se limita al modelo base del que deriva esta conversión y a su hermano de mayor tamaño dentro de la familia Whisper; no se dispone en la información proporcionada de datos de parámetros, contexto ni benchmarks de esos modelos para completar la tabla con cifras.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo nuevo: cualquier sesgo o limitación del Whisper large-v3-turbo original se hereda sin cambios.
- Riesgo de alucinación inherente a los modelos ASR de Whisper, especialmente en audio con ruido, silencios largos o idiomas poco representados.
- La model card solo documenta evaluaciones en inglés y francés; no hay información sobre el resto de idiomas soportados por el modelo base.
- Las variantes fp8 e int16 no incluyen medidas de velocidad ni VRAM, y su calidad se expresa únicamente como fidelidad a float32 (0,908 y 0,994), no como WER.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada a partir del repositorio.
- La licencia MIT se hereda del modelo base de OpenAI; conviene verificar las condiciones de uso comercial del modelo original antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado en la ficha de Hugging Face, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a esta conversión.
