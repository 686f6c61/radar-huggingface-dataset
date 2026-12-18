# Younicorn/whisper-tiny.en-ONNX

## Resumen

`Younicorn/whisper-tiny.en-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático del habla `openai/whisper-tiny.en`, publicada por el usuario Younicorn. El repositorio reúne en un único lugar los grafos ONNX de todos los componentes del modelo (encoder y decoder) en distintas precisiones, con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La propuesta de valor es la portabilidad: al estar en ONNX, el modelo puede ejecutarse en GPU con CUDA, en CPU, en navegador con WebGPU o WASM, y en NPU o WebNN, según la precisión elegida. Se publican tres precisiones: `fp32` (referencia, 151 MB), `fp16` (76 MB) e `int16` (191 MB, con activaciones int16 y pesos int8, esquema A16W8). El modelo base es un Whisper tiny en inglés, con arquitectura transformer encoder-decoder y licencia Apache 2.0.

Es relevante para desarrolladores que necesitan transcripción de audio en inglés en entornos con recursos limitados o en el navegador, sin depender de PyTorch, y que quieren elegir el compromiso entre fidelidad, tamaño y velocidad de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) exportado a ONNX |
| Parametros totales | No disponible (modelo base: whisper-tiny.en, ~39 M según el modelo original de OpenAI; no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la información proporcionada) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `openai/whisper-tiny.en`, el modelo Whisper de tamaño tiny especializado en inglés. La arquitectura subyacente es un transformer encoder-decoder para reconocimiento automático del habla, que procesa audio y genera transcripciones. El repositorio no documenta el proceso de entrenamiento del modelo original: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta publicación es el empaquetado multi-precisión en un solo repositorio: cada componente se ofrece como `onnx/{componente}_{precision}.onnx` con sus pesos externos al lado. Se descartaron las variantes que perdían calidad o no aportaban ganancia. Se incluye el grafo `fp32` como referencia a partir del cual se construyen las demás precisiones. La fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico).

## Capacidades

- Reconocimiento automático del habla en inglés (pipeline `automatic-speech-recognition`).
- Transcripción de audio mediante grafos ONNX ejecutables en ONNX Runtime.
- Ejecución en múltiples backends: CUDA (GPU), CPU, WebGPU, WASM, NPU y WebNN según la precisión.
- Uso en navegador con `onnxruntime-web` 1.30 o posterior (WebGPU y WASM).
- Integración directa desde Python, C++, C# y transformers.js.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en el navegador: cargar el grafo `fp16` (76 MB) con `onnxruntime-web` y `executionProviders: ["webgpu"]` para transcribir audio en inglés del lado del cliente sin enviar datos a un servidor.
- Aplicaciones de escritorio en C++ o C#: integrar los grafos ONNX directamente con ONNX Runtime para subtitulado o dictado en inglés sin dependencia de PyTorch.
- Servicios en CPU sin GPU: usar la precisión `int16` (A16W8, 191 MB) en entornos con NPU, WebNN o WASM donde no hay aceleración CUDA.
- Prototipado y evaluación de pipelines ASR: el grafo `fp32` sirve como referencia de fidelidad para comparar cuantizaciones y medir WER.
- Transcripción por lotes en GPU: con `fp32` o `fp16` sobre CUDA se alcanzan decenas de ejecuciones por segundo (ver benchmarks), adecuado para procesar grabaciones en inglés a gran escala.
- Integración en aplicaciones web ligeras: el tamaño reducido de `fp16` (76 MB) permite incluirlo en aplicaciones con restricciones de ancho de banda o memoria.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo `fp32`; menor WER es mejor. El tamaño es lo que carga un programa (decoder fusionado o su par dividido, no ambos). La memoria es la del proceso bajo carga ligera.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 151 MB | GPU, CPU, WebGPU, WASM | fidelidad a fp32: referencia | 39,2 runs/s (GPU) | 865 MB |
| `fp16` | 76 MB | GPU, CPU, WebGPU, WASM | transcripcion fleurs-en: WER 12,64 % | 41,2 runs/s (GPU) | 581 MB |
| `int16` | 191 MB | NPU, CPU, WebNN, WASM | fidelidad a fp32: 1,000 | No disponible | No disponible |

Una ejecución ("run") es una llamada de todos los componentes sobre entradas grabadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida es de 865 MB (`fp32`) y 581 MB (`fp16`) en carga ligera, con un lote mayor o el pool de memoria por defecto de ONNX Runtime se consume más.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA compatible con ONNX Runtime debería funcionar.
- Cabe en GPU de consumo: sí, con los tamaños de grafo indicados (76-191 MB) y memoria de proceso inferior a 1 GB en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o posterior (WebGPU y WASM), NPU y WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,2 runs/s en GPU con `fp32` y 41,2 runs/s con `fp16` (RTX 4070 Ti); no hay datos de latencia ni de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny.en-ONNX (este) | No disponible (~39 M en el base) | No disponible | WER 12,64 % en fleurs-en (fp16) | Apache 2.0 | Hugging Face, ONNX |
| openai/whisper-tiny.en | No disponible (~39 M) | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face, PyTorch |
| Otras exportaciones ONNX de Whisper | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no transcribe otros idiomas.
- El modelo base es Whisper tiny, la variante más pequeña, con menor precisión que variantes mayores; el WER medido en fleurs-en es del 12,64 % en `fp16`.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario especializado, propio de modelos ASR pequeños.
- La precisión `int16` no tiene datos de velocidad ni memoria medidos en sus propias condiciones.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` (importación simple) puede dar salidas incorrectas con algunos grafos `fp16`; se requiere `onnxruntime-web` 1.30 o posterior con `onnxruntime-web/webgpu`.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base `openai/whisper-tiny.en`.
- El repositorio tiene 80 descargas y 0 likes; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-tiny.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
