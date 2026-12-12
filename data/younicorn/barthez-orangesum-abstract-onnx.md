# Younicorn/barthez-orangesum-abstract-ONNX

## Resumen

barthez-orangesum-abstract-ONNX es una conversión a formato ONNX del modelo moussaKam/barthez-orangesum-abstract, un modelo de resumen abstractivo en francés basado en la arquitectura BARThez (BART adaptado al francés). El autor de la conversión es el usuario Younicorn, que publica en un único repositorio los grafos ONNX en varias precisiones (bf16, fp8, int16, int8, q8 y yd-q8mf16) junto con los pesos externos. El modelo original lo desarrolló moussaKam y está especializado en la generación de resúmenes del corpus OrangeSum.

La relevancia de esta ficha radica en que ofrece una vía de despliegue multiplataforma mediante ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, NPU), algo que el modelo original en PyTorch no facilita de forma directa. El repositorio ocupa 3,8 GB e incluye todas las precisiones, con métricas de calidad y consumo medidas sobre una NVIDIA RTX 4070 Ti de 12 GB. La licencia es apache-2.0, heredada del modelo base.

No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada; se trata de una conversión de formato, no de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo BART (BARThez, adaptación al francés) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), yd-q8mf16 (8,4 bits de media, cómputo float16) |
| Idiomas soportados | no disponible en la model card (el modelo base está orientado al francés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BARThez, una adaptación de BART al francés desarrollada por moussaKam, con encoder y decoder Transformer y preentrenamiento de tipo denoising. El modelo base barthez-orangesum-abstract está ajustado para resumen abstractivo sobre el corpus OrangeSum. Esta ficha describe la conversión a ONNX, no el entrenamiento original; no se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta conversión es la publicación de múltiples grafos ONNX en un mismo repositorio, con nombres del tipo `onnx/{component}_{precision}.onnx` y pesos externos adyacentes. Se documentan seis precisiones con distintas estrategias de cuantización: bf16 con pesos y cómputo en bfloat16; fp8 E4M3 con activaciones y pesos en 8 bits (W8A8); int16 con activaciones int16 y pesos int8 (A16W8), orientado a NPU; int8 estático W8A8; q8 dinámico; y yd-q8mf16, una variante propia de Younicorn de 8,4 bits de media con cómputo en float16. Las variantes que perdieron calidad fueron descartadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Generación de resumen abstractivo, tarea principal del modelo base, evaluada sobre OrangeSum.
- Generación de texto condicionada por un documento de entrada (encoder-decoder).
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en CPU, GPU CUDA, TensorRT y NPU según la precisión elegida.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües: no disponibles en la model card; el modelo base está orientado al francés.

## Casos de uso

- Resumen de artículos de prensa en francés: el modelo está ajustado sobre OrangeSum y puede generar resúmenes abstractivos de noticias; la variante bf16 ofrece rougeL de 25,42 % con 1.281 MB de VRAM en una RTX 4070 Ti.
- Resumen de documentos largos en pipelines de datos: al ser un encoder-decoder BART, admite entradas de documento completo y genera resúmenes; conviene validar la longitud de contexto real del modelo base antes de producción.
- Despliegue en entornos sin GPU: la variante q8 (481 MB) corre en CPU con rougeL de 24,59 %, adecuada para servicios con recursos limitados.
- Integración en aplicaciones web mediante transformers.js o WebGPU: la variante yd-q8mf16 (552 MB) está pensada para GPU, CPU y wasm, lo que permite resumen en el navegador.
- Procesamiento en NPU: la variante int16 (699 MB) está orientada a NPU con fidelidad 1.000 respecto a float32, útil en dispositivos de borde con acelerador neuronal.
- Servicios de resumen de alta concurrencia en GPU: la variante bf16 alcanza 2,6 elementos/s y yd-q8mf16 3,2 elementos/s en la RTX 4070 Ti medida, lo que permite estimar el throughput por instancia.
- Evaluación comparativa de precisiones: el repositorio permite medir fidelidad y calidad por precisión, útil para seleccionar el equilibrio entre tamaño, velocidad y rougeL.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, salvo las precisiones solo CPU:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| bf16 | 956 MB | CUDA | rougeL 25,42 % (OrangeSum) | 2,6 items/s | 1.281 MB |
| fp8 | 368 MB | CUDA, TensorRT | fidelidad a float32 0,997 | no disponible | no disponible |
| int16 | 699 MB | NPU | fidelidad a float32 1,000 | no disponible | no disponible |
| int8 | 699 MB | NPU, TensorRT, CPU | fidelidad a float32 0,836 | no disponible | no disponible |
| q8 | 481 MB | CPU | rougeL 24,59 % (OrangeSum) | no disponible | no disponible |
| yd-q8mf16 | 552 MB | GPU, CPU, wasm | rougeL 24,26 % (OrangeSum) | 3,2 items/s | 807 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.281 MB para bf16 y 807 MB para yd-q8mf16, medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM para bf16; TensorRT para fp8 e int8; NPU para int16 e int8.
- Cabe en GPU de consumo: sí, con menos de 1,3 GB de VRAM en las variantes medidas; una RTX 4070 Ti de 12 GB es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y WebGPU; TensorRT para fp8 e int8; ejecución en CPU para q8 e int8.
- Latencia y throughput: 2,6 items/s en bf16 y 3,2 items/s en yd-q8mf16 sobre RTX 4070 Ti; el resto de precisiones no tiene cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/barthez-orangesum-abstract-ONNX | no disponible | no disponible | rougeL 25,42 % (bf16, OrangeSum) | apache-2.0 | ONNX (6 precisiones) |
| moussaKam/barthez-orangesum-abstract | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch (modelo base) |
| Otros modelos de resumen en francés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de resumen en francés en la información proporcionada. La diferencia principal frente al modelo base es el formato ONNX y la disponibilidad de precisiones cuantizadas.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base barthez-orangesum-abstract.
- La variante int8 pierde fidelidad respecto a float32 (0,836), lo que puede degradar la calidad del resumen; conviene validar antes de producción.
- La variante fp8 no tiene cifras de velocidad ni VRAM publicadas.
- No se documentan los idiomas soportados ni la longitud de contexto; el modelo base está orientado al francés y podría rendir mal en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos de resumen; no se han publicado evaluaciones de fidelidad factual.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base.
- El repositorio ocupa 3,8 GB porque incluye todas las precisiones; descargar solo la variante necesaria requiere seleccionar archivos concretos.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las medidas de fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-ONNX
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
