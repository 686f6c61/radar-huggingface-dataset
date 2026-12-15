# Younicorn/distil-large-v3.5-ONNX

## Resumen

`Younicorn/distil-large-v3.5-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático de voz `distil-whisper/distil-large-v3.5`, publicada por el usuario Younicorn. El repositorio reúne en un único lugar varias precisiones numéricas del mismo grafo (`fp16`, `fp8`, `int16` y `q4f16`), lo que permite desplegar el modelo en GPU, CPU, NPU, WebGPU y WASM sin depender de un framework concreto, cargando los grafos directamente con ONNX Runtime desde Python, C++, C#, transformers.js u otros entornos compatibles.

El modelo base es un Whisper destilado de la familia distil-whisper, pensado para transcripción de voz con una huella de memoria y unos requisitos de cómputo reducidos frente a Whisper large-v3. La relevancia de esta publicación radica en que ofrece variantes cuantizadas ya validadas por el autor: la versión `q4f16` ocupa 534 MB y alcanza un WER de 5,89 % en fleurs-en con 44,7 veces tiempo real sobre una RTX 4070 Ti, mientras que `fp16` ocupa 1.513 MB con un WER de 7,51 % y 42,3 veces tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo float16) |
| Idiomas soportados | no disponible (el modelo base es multilingue Whisper; la model card solo reporta evaluacion en fleurs-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 8,5 GB |
| Libreria | onnx |
| Modelo base | distil-whisper/distil-large-v3.5 |
| Descargas / likes | 34 / 0 |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-14 |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: exporta a ONNX el checkpoint `distil-whisper/distil-large-v3.5`, que a su vez es un Whisper destilado de la familia large de OpenAI. La arquitectura subyacente es un transformer encoder-decoder orientado a transcripción de audio, con el vocabulario y el tokenizador propios de Whisper. El autor organiza los grafos como `onnx/{component}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes, e incluye tanto decodificadores fusionados como su par dividido.

Las precisiones publicadas son `fp16` (pesos y cómputo float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16 con pesos int8, A16W8) y `q4f16` (pesos de 4 bits con cómputo float16). El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia, a partir de los cuales se construyen las demás precisiones, no se publican. Las mediciones se realizaron sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Reconocimiento automático de voz (ASR) y transcripción de audio a texto mediante el encoder-decoder de Whisper.
- Ejecución en múltiples backends gracias al formato ONNX: CUDA y TensorRT en GPU, CPU, NPU, WebGPU y WASM.
- Cuatro niveles de precisión seleccionables según el compromiso entre calidad, velocidad y memoria.
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js, sin necesidad de un runtime específico de Hugging Face.
- El modelo base distil-whisper large-v3.5 es de la familia Whisper, por lo que hereda su soporte multilingüe, aunque la model card no detalla la lista de idiomas ni resultados por idioma.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en servidor: cargando `fp16` o `q4f16` con ONNX Runtime sobre CUDA se obtienen velocidades de 42 a 45 veces tiempo real en una RTX 4070 Ti, suficiente para procesar audio en lote con un único proceso.
- Subtitulado y transcripción en el navegador: la variante `q4f16` (534 MB) es compatible con WebGPU y WASM, lo que permite transcribir audio localmente en el cliente sin enviar datos a un servidor.
- Despliegue en dispositivos de borde con NPU: la precisión `int16` (A16W8, 1.298 MB) está orientada a NPU, CPU, WebNN y WASM, con una fidelidad de 0,999 respecto al grafo float32, adecuada para dispositivos con aceleradores de bajo consumo.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar con pesos externos, se pueden incrustar en servicios C# o C++ mediante ONNX Runtime sin dependencias de Python.
- Pipelines de transcripción masiva con restricción de memoria: `q4f16` consume 1.635 MB de memoria de proceso en carga ligera, lo que permite ejecutar varias instancias en paralelo en una GPU de 12 GB o en un servidor CPU.
- Servicios de transcripción con TensorRT: la variante `fp8` (901 MB, W8A8) está pensada para TensorRT y CUDA, con una fidelidad de 0,984 frente a float32, útil en despliegues de inferencia de baja latencia en GPU NVIDIA.
- Evaluación y prototipado rápido: al reunir todas las precisiones en un mismo repositorio, se puede comparar calidad y rendimiento entre variantes sin cambiar de código ni de fuente de pesos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (RTX 4070 Ti 12 GB, Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.513 MB | GPU, CPU, WebGPU, WASM | WER 7,51 % en fleurs-en | 42,3x tiempo real (GPU) | 2.735 MB |
| fp8 | 901 MB | TensorRT, CUDA | Fidelidad a float32: 0,984 | no disponible | no disponible |
| int16 | 1.298 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 0,999 | no disponible | no disponible |
| q4f16 | 534 MB | GPU, CPU, WebGPU, WASM | WER 5,89 % en fleurs-en | 44,7x tiempo real (GPU) | 1.635 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). El autor advierte que la memoria medida corresponde a una carga ligera y que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.635 MB (`q4f16`) y 2.735 MB (`fp16`) de memoria de proceso en carga ligera; `fp8` ocupa 901 MB en disco y `int16` 1.298 MB.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti de 12 GB; `fp8` requiere TensorRT o CUDA; `fp16` y `q4f16` funcionan en GPU, CPU, WebGPU y WASM; `int16` está orientado a NPU, CPU, WebNN y WASM.
- Cabe holgadamente en cualquier GPU de consumo con al menos 4 GB de VRAM en `q4f16` o `fp16`, y en CPU de escritorio (medido con un Intel i7-8700K).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WebNN, WASM y TensorRT para la variante `fp8`.
- Latencia y throughput: 42,3 veces tiempo real en `fp16` y 44,7 veces tiempo real en `q4f16` sobre GPU; no se reportan cifras para `fp8` ni `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-large-v3.5-ONNX | no disponible | no disponible | WER 5,89 % (`q4f16`) y 7,51 % (`fp16`) en fleurs-en | MIT | ONNX, 4 precisiones |
| distil-whisper/distil-large-v3.5 (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | PyTorch / Transformers |
| Whisper large-v3 | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | PyTorch / Transformers / ONNX comunitario |

La información disponible solo permite comparar este repositorio con su modelo base y con Whisper large-v3 a nivel de linaje y licencia; no se han proporcionado métricas de los modelos alternativos para una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio es una conversión de formato y cuantización, no un modelo entrenado; hereda todas las limitaciones del checkpoint `distil-whisper/distil-large-v3.5`.
- La model card solo reporta evaluación en inglés (fleurs-en); no hay datos de WER para otros idiomas pese al carácter multilingüe del modelo base.
- No se publican los grafos float32 de referencia, por lo que no es posible reproducir la medición de fidelidad desde el propio repositorio.
- Las cifras de memoria corresponden a una carga ligera; lotes mayores o la configuración por defecto del pool de memoria de ONNX Runtime incrementan el consumo.
- La variante `fp8` depende de TensorRT y CUDA, lo que limita su portabilidad frente a `fp16` y `q4f16`.
- El repositorio tiene un uso muy bajo (34 descargas, 0 likes) y fue creado y actualizado en diciembre de 2026, por lo que no cuenta con validación comunitaria extensa.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de Whisper.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio ruidoso o con acentos; deben evaluarse antes de usar el modelo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-large-v3.5-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
