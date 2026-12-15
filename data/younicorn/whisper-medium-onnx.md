# Younicorn/whisper-medium-ONNX

## Resumen

`Younicorn/whisper-medium-ONNX` es un repositorio de grafos ONNX del modelo de reconocimiento automático de voz `openai/whisper-medium` de OpenAI, publicado por el usuario Younicorn. No es un modelo nuevo: es una conversión y cuantización del checkpoint original a formato ONNX, con todas las precisiones disponibles en un único repositorio (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`). El objetivo es permitir la carga directa de Whisper medium en cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js), sin depender de PyTorch.

El valor práctico del repositorio es que ofrece variantes cuantizadas (fp16, fp8, int16, q4 y q4f16) con métricas de calidad, velocidad y memoria medidas por el autor en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. La variante `q4f16` ocupa 516 MB y alcanza 14,6x tiempo real en GPU, lo que facilita el despliegue en entornos con recursos limitados, navegador (WebGPU/WASM) o CPU.

El modelo base Whisper medium pertenece a la familia Whisper de transcripción y traducción de audio a texto, con arquitectura encoder-decoder transformer y 769 millones de parámetros. La licencia es Apache 2.0, heredada de `openai/whisper-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper de OpenAI, base `openai/whisper-medium`) |
| Parametros totales | 769 M (modelo base `openai/whisper-medium`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4 (pesos 4 bits, cómputo fp32), q4f16 (pesos 4 bits, cómputo fp16) |
| Idiomas soportados | No disponibles en la información proporcionada (el modelo base Whisper medium es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: convierte `openai/whisper-medium` a ONNX y genera variantes cuantizadas a partir de los grafos float32 de referencia, que no se publican. Whisper medium sigue la arquitectura encoder-decoder transformer de OpenAI para tareas de reconocimiento de voz, traducción y detección de idioma, con una ventana de audio de 30 segundos procesada por el encoder y decodificación autoregresiva en el decoder.

El autor documenta el proceso de cuantización y las precisiones resultantes: `fp16` (pesos y cómputo float16), `fp8` (FP8 E4M3 en pesos y activaciones, W8A8), `int16` (activaciones int16 y pesos int8, A16W8), `q4` (pesos de 4 bits con cómputo float32) y `q4f16` (pesos de 4 bits con cómputo float16). Las variantes que perdían calidad o no aportaban ganancia se eliminaron. No se proporcionan detalles sobre datos de entrenamiento, RLHF ni innovaciones técnicas adicionales del modelo base.

## Capacidades

- Transcripción de audio a texto en inglés y francés (métricas WER publicadas para fleurs-en, fleurs-fr y audio largo en francés).
- Reconocimiento de voz multilingüe heredado de Whisper medium (idiomas exactos no disponibles en la información proporcionada).
- Traducción de audio a texto y detección de idioma, capacidades propias de la familia Whisper.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU, WASM, WebNN y TensorRT.
- Despliegue en GPU, CPU, NPU y navegador según la precisión elegida.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (es un modelo de ASR).

## Casos de uso

- Transcripción de reuniones y llamadas en servidor: usar la variante `fp16` o `q4f16` con ONNX Runtime en GPU para procesar audio en tiempo real (14,6x tiempo real con `q4f16` en RTX 4070 Ti), integrándolo en un pipeline de captura y post-procesado de texto.
- Subtitulado y transcripción en el navegador: la variante `q4f16` (516 MB) es compatible con WebGPU y WASM, lo que permite transcribir audio del cliente sin enviar datos a un servidor, útil por privacidad.
- Transcripción en CPU sin GPU: la variante `q4` (613 MB) corre a 1,8x tiempo real en CPU (i7-8700K) con 1.907 MB de memoria, adecuada para servidores pequeños o edge.
- Procesamiento por lotes de archivos de audio largos: la variante `q4` obtiene el mejor WER en audio largo en francés (7,57 %) según las mediciones del autor, útil para archivado y búsqueda de contenido.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencia de PyTorch, simplificando el despliegue en entornos corporativos.
- Despliegue en NPU o dispositivos con aceleración dedicada: la variante `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, con fidelidad 0,999 respecto a float32.
- Inferencia con TensorRT: la variante `fp8` (W8A8) está orientada a TensorRT y CUDA, con fidelidad 0,985 respecto a float32, para maximizar throughput en GPUs NVIDIA.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.529 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 7,36 %; fleurs-fr WER 6,42 %; long-fr WER 10,26 % | 13,2x tiempo real (GPU) | 2.811 MB |
| `fp8` | 1.227 MB | TensorRT, CUDA | fidelidad a float32: 0,985 | no disponible | no disponible |
| `int16` | 1.517 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,999 | no disponible | no disponible |
| `q4` | 613 MB | CPU, WASM | fleurs-en WER 6,28 %; fleurs-fr WER 6,91 %; long-fr WER 7,57 % | 1,8x tiempo real | 1.907 MB |
| `q4f16` | 516 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 5,71 %; fleurs-fr WER 6,34 %; long-fr WER 10,12 % | 14,6x tiempo real (GPU) | 1.795 MB |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 en entradas reales (1 = idéntico). La memoria es la que ocupa el proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Las celdas vacías no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM/RAM estimada según las mediciones del autor: 2.811 MB con `fp16`, 1.795 MB con `q4f16`, 1.907 MB con `q4`. Las variantes `fp8` e `int16` no tienen memoria medida.
- GPU recomendadas: RTX 4070 Ti de 12 GB es la referencia medida; cualquier GPU NVIDIA con CUDA sirve para `fp16`/`q4f16`, y TensorRT para `fp8`.
- Cabe en GPU de consumo: sí, `q4f16` y `fp16` caben holgadamente en GPUs de 8 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT para `fp8`.
- Latencia y throughput: 14,6x tiempo real con `q4f16` en GPU y 13,2x con `fp16`; 1,8x tiempo real con `q4` en CPU (i7-8700K). No hay datos de latencia absoluta ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Younicorn/whisper-medium-ONNX` | 769 M (base) | 30 s por segmento | Apache 2.0 | ONNX cuantizado (fp16, fp8, int16, q4, q4f16) | Conversión comunitaria; métricas propias del autor |
| `openai/whisper-medium` | 769 M | 30 s por segmento | Apache 2.0 | PyTorch (safetensors) | Modelo original de OpenAI; referencia float32 |
| `openai/whisper-large-v3` | 1.550 M | 30 s por segmento | Apache 2.0 | PyTorch | Mayor tamaño y precisión; más recursos |
| `openai/whisper-small` | 244 M | 30 s por segmento | Apache 2.0 | PyTorch | Menor tamaño, menor precisión; más rápido en CPU |

No se dispone de comparativas de benchmarks entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio comunitario con 29 descargas y 0 likes: no hay validación independiente de las métricas publicadas por el autor.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparación de fidelidad desde el repositorio.
- Los idiomas soportados no están listados en la información disponible; las métricas de calidad solo cubren inglés y francés.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; pueden variar en otros entornos.
- Las celdas vacías de la tabla de precisiones indican que esas combinaciones no se midieron, no que sean inviables.
- Riesgo de alucinación y sesgos propios de Whisper medium no están documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openai/whisper-medium`.
- El tamaño del repositorio es de 10,7 GB, lo que implica una descarga considerable si se quieren todas las precisiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-medium-ONNX
- Modelo base: https://huggingface.co/openai/whisper-medium
