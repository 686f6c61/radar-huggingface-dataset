# Younicorn/whisper-small.en-ONNX

## Resumen

`Younicorn/whisper-small.en-ONNX` es una redistribución en formato ONNX del modelo de reconocimiento automático de voz `openai/whisper-small.en`, publicada por el usuario Younicorn. El repositorio reúne en un único lugar los grafos ONNX del modelo en varias precisiones (fp16, fp8, int16, q4f16 y una cuantización propia denominada yd-q4sf16), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base, Whisper small.en, es un transformer encoder-decoder de OpenAI especializado en transcripción de inglés, con unos 244 millones de parámetros. Esta versión ONNX no modifica la arquitectura ni el entrenamiento: su valor está en ofrecer variantes cuantizadas listas para producción con métricas medidas de fidelidad, WER, velocidad y memoria, lo que facilita desplegar transcripción en GPU, CPU, WebGPU, WASM o NPU sin depender del stack de PyTorch.

Es relevante ahora porque las alternativas cuantizadas de Whisper suelen publicarse de forma dispersa y sin datos comparativos; aquí el autor documenta el compromiso calidad/tamaño de cada precisión sobre un conjunto real (fleurs-en) y un hardware concreto (RTX 4070 Ti e Intel i7-8700K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small.en de OpenAI) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Whisper small tiene ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | Ingles (modelo `.en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños por precisión (según la model card):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 485 MB | GPU, CPU, WebGPU, WASM | WER 6,53 % en fleurs-en | 35,0x tiempo real (GPU) | 1.625 MB |
| fp8 | 408 MB | TensorRT, CUDA | Fidelidad a float32: 0,997 | 34,4x tiempo real | 1.325 MB |
| int16 | 637 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 1,000 | No medida | No medida |
| q4f16 | 200 MB | GPU, CPU, WebGPU, WASM | WER 6,93 % en fleurs-en | 34,4x tiempo real (GPU) | 1.081 MB |
| yd-q4sf16 | 306 MB | GPU, CPU, WASM | WER 6,31 % en fleurs-en | 35,0x tiempo real (GPU) | 1.159 MB |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a `openai/whisper-small.en`: un transformer encoder-decoder entrenado por OpenAI para transcripción de voz en inglés. Esta publicación no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, porque el autor no los documenta y se remite al modelo base.

La innovación de esta redistribución es la ingeniería de cuantización y empaquetado. Se publican grafos separados por componente y precisión (`onnx/{component}_{precision}.onnx`), con pesos externos adyacentes, y se eliminaron las variantes que perdían calidad o no aportaban ganancia. La variante `yd-q4sf16` (Youni Dynamic) usa 4,5 bits de media con cómputo en float16 y logra un WER de 6,31 % en fleurs-en, ligeramente mejor que el fp16 de referencia (6,53 %) según las mediciones del autor. Las métricas se obtuvieron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K; la fidelidad se define como la similitud coseno de las salidas frente al grafo float32.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text), tarea principal del modelo.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Selección de precisión según el entorno: fp16 para GPU/CPU/WebGPU, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN, q4f16 y yd-q4sf16 para entornos con poca memoria.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción propia de Whisper.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: el grafo fp16 (485 MB) se integra con ONNX Runtime en C# o C++ y transcribe a 35x tiempo real en GPU, adecuado para procesar grabaciones largas sin depender de Python.
- Subtitulado en el navegador: la variante q4f16 (200 MB) o yd-q4sf16 (306 MB) puede ejecutarse vía WebGPU o WASM con transformers.js, permitiendo transcripción local sin enviar audio a un servidor.
- Despliegue en dispositivos con NPU: la variante int16 (637 MB, fidelidad 1,000 a float32) está pensada para NPU, CPU y WebNN, útil en portátiles o equipos embebidos con aceleradores de bajo consumo.
- Servicio de transcripción en producción con TensorRT: la variante fp8 (408 MB) ofrece 34,4x tiempo real con fidelidad 0,997 y menor huella de memoria (1.325 MB), adecuada para pipelines de alto rendimiento en CUDA.
- Procesamiento por lotes en CPU: las variantes q4f16 y yd-q4sf16 reducen el tamaño a 200-306 MB y la memoria a ~1,1 GB, lo que permite transcripción en servidores sin GPU con un consumo de RAM moderado.
- Integración en aplicaciones de accesibilidad: transcripción en tiempo real de audio del sistema o del micrófono en herramientas de escritorio, aprovechando la velocidad de 35x tiempo real en GPU para mantener baja latencia en fragmentos cortos.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos por el autor con ONNX Runtime 1.29):

| Precision | WER fleurs-en | Fidelidad a float32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 6,53 % | Referencia de calidad | 35,0x tiempo real | 1.625 MB |
| fp8 | No disponible | 0,997 | 34,4x tiempo real (TensorRT) | 1.325 MB |
| int16 | No disponible | 1,000 | No medida | No medida |
| q4f16 | 6,93 % | No disponible | 34,4x tiempo real | 1.081 MB |
| yd-q4sf16 | 6,31 % | No disponible | 35,0x tiempo real | 1.159 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM/RAM estimada según la model card: 1.081 MB (q4f16), 1.159 MB (yd-q4sf16), 1.325 MB (fp8) y 1.625 MB (fp16) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB); fp8 requiere TensorRT/CUDA; fp16 funciona en GPU, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPUs consumer (la de mayor memoria, fp16, usa ~1,6 GB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8, WebGPU/WASM/WebNN para navegador y NPU para int16.
- Latencia y throughput: 35,0x tiempo real en GPU para fp16 y yd-q4sf16; 34,4x tiempo real para fp8 y q4f16; no se publicaron cifras de CPU ni de int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-small.en-ONNX | ~244 M (base) | No disponible | WER 6,31-6,93 % en fleurs-en según precisión | Apache 2.0 | Hugging Face (ONNX) |
| openai/whisper-small.en | ~244 M | No disponible | WER de referencia del modelo base | Apache 2.0 | Hugging Face (PyTorch) |
| whisper-small (multilingüe) | ~244 M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| whisper-base.en | ~74 M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La ventaja frente a `openai/whisper-small.en` es la disponibilidad de grafos ONNX cuantizados con métricas propias y soporte para runtimes sin PyTorch; frente a `whisper-small` multilingüe, esta versión está limitada al inglés pero ofrece variantes cuantizadas listas para producción.

## Limitaciones y advertencias

- Solo soporta inglés (sufijo `.en`); no traduce ni transcribe otros idiomas.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o dominios muy alejados del entrenamiento.
- Sesgos conocidos del modelo base de OpenAI no documentados en esta publicación.
- Las métricas de velocidad y memoria provienen de un único hardware (RTX 4070 Ti e i7-8700K) y de ONNX Runtime 1.29; pueden variar en otros entornos.
- La variante fp8 depende de TensorRT/CUDA y no es portable a CPU o WebGPU.
- El repositorio pesa 3,6 GB en total al incluir todas las precisiones; en producción conviene descargar solo el grafo y los pesos de la precisión elegida.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo tiene solo 32 descargas y 0 likes, por lo que no hay validación comunitaria extensa de las variantes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-small.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small.en
