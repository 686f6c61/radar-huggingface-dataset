# Younicorn/whisper-small.en-ONNX

## Resumen

`Younicorn/whisper-small.en-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `openai/whisper-small.en`, un sistema de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por OpenAI y empaquetado en formato ONNX por el usuario Younicorn. El objetivo es ofrecer múltiples precisiones numéricas (fp16, fp8, int16, q4f16 y una cuantización dinámica propia denominada yd-q4sf16) en un único repositorio, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargar los grafos directamente.

El modelo resuelve la transcripción de audio a texto en inglés con un equilibrio entre tamaño, fidelidad numérica y velocidad, y resulta relevante porque facilita el despliegue en entornos muy diversos: desde GPUs de consumo hasta navegadores web o NPUs, sin necesidad de convertir los pesos a mano. La variante más pequeña (`q4f16`) ocupa 200 MB y la más fiel (`int16`) 637 MB, con una fidelidad coseno de 1.000 respecto al grafo float32 de referencia.

El modelo base es Whisper small.en, la variante de Whisper entrenada específicamente para inglés, con aproximadamente 244 millones de parámetros. El repositorio tiene un tamaño total de 3,6 GB, ya que incluye todas las precisiones publicadas con sus pesos externos (`*.onnx_data`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) exportado a ONNX |
| Parametros totales | ~244 millones (modelo base `openai/whisper-small.en`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.500 posiciones de audio (30 segundos de audio por ventana, estándar de Whisper) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits de media, cómputo fp16), q4f16 (4 bits de pesos, cómputo fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper, un transformer encoder-decoder diseñado para ASR. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante `small.en` es la versión de ~244 M de parámetros especializada en inglés, entrenada por OpenAI sobre una mezcla de datos de audio etiquetados (incluyendo datos de Common Voice y otros corpus multilingües con foco en inglés). Los detalles exactos de composición del dataset y del proceso de entrenamiento no están disponibles en la información proporcionada.

La innovación de este repositorio no está en el entrenamiento del modelo base, sino en la exportación y cuantización a ONNX. Se publican grafos separados por componente (`onnx/{component}_{precision}.onnx`) con pesos externos, y se descartaron las variantes que perdían calidad o no aportaban ganancia. La cuantización `yd-q4sf16` ("Youni Dynamic") es una técnica propia del autor que logra 4,5 bits de media manteniendo cómputo en float16. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Múltiples precisiones para adaptarse a distintos hardware: GPU, CPU, NPU, WebGPU y WASM.
- Ejecución en navegador mediante `onnxruntime-web` (versión 1.30 o superior para WebGPU).
- Carga directa desde cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- Soporte de cuantización fp8 en TensorRT y CUDA.
- No se mencionan capacidades de tool calling, agentes, visión, audio más allá de ASR ni razonamiento multi-paso.

## Casos de uso

- Transcripción de audio en el navegador: con la variante `q4f16` (200 MB) y `onnxruntime-web` con WebGPU, se puede transcribir audio del usuario directamente en el cliente sin enviar datos a un servidor, usando el provider `["webgpu"]`.
- Subtitulado offline en aplicaciones de escritorio: la variante `fp16` (485 MB) ofrece un WER de 6,53 % en fleurs-en a 35,0x tiempo real en una RTX 4070 Ti, adecuada para generar subtítulos en tiempo real.
- Despliegue en dispositivos con NPU: la variante `int16` (637 MB, A16W8) está pensada para NPU y WebNN, con fidelidad 1.000 respecto al grafo float32, lo que la hace apta para dispositivos de bajo consumo.
- Servicios de transcripción en producción con TensorRT: la variante `fp8` (408 MB) ofrece un 34,4x tiempo real en GPU con menor huella de memoria (1.325 MB), útil para pipelines de transcripción masiva.
- Transcripción en entornos sin GPU (CPU/WASM): las variantes `q4f16` y `yd-q4sf16` están validadas para CPU y WASM, permitiendo transcripción en servidores sin acelerador o en entornos edge.
- Integración en pipelines de C# o C++: al ser grafos ONNX estándar, se pueden integrar en aplicaciones de escritorio o sistemas embebidos con ONNX Runtime sin dependencias de Python.
- Evaluación de calidad numérica: el repositorio permite comparar fidelidad y WER entre precisiones (fp16 6,53 %, yd-q4sf16 6,31 %, q4f16 6,93 %) para elegir el compromiso adecuado.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La métrica de calidad es el WER en fleurs-en o la similitud coseno frente al grafo float32.

| Precision | Tamano | Calidad | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 485 MB | WER 6,53 % (fleurs-en) | 35,0x tiempo real | 1.625 MB |
| fp8 | 408 MB | Fidelidad 0,997 | 34,4x tiempo real | 1.325 MB |
| int16 | 637 MB | Fidelidad 1,000 | no disponible | no disponible |
| yd-q4sf16 | 306 MB | WER 6,31 % (fleurs-en) | 35,0x tiempo real | 1.159 MB |
| q4f16 | 200 MB | WER 6,93 % (fleurs-en) | 34,4x tiempo real | 1.081 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~1,1 GB y ~1,6 GB según la precisión (medido como memoria del proceso en carga ligera; lotes mayores o el pool por defecto de ONNX Runtime consumen más).
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia), GPUs con CUDA para fp8/fp16; TensorRT para fp8.
- Cabe en GPU de consumo: sí, con 12 GB de VRAM se ejecutan todas las precisiones; las variantes cuantizadas (200–485 MB) caben en GPUs de gama media e incluso en iGPUs con WebGPU.
- CPU y NPU: `int16`, `yd-q4sf16`, `q4f16` y `fp16` están validadas para CPU y WASM; `int16` para NPU y WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` (WebGPU/WASM, versión 1.30+ para WebGPU), TensorRT.
- Latencia y throughput: 34,4–35,0x tiempo real en GPU (RTX 4070 Ti) para fp16, fp8, yd-q4sf16 y q4f16; sin datos para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ASR | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/whisper-small.en-ONNX (q4f16) | ~244 M | 30 s de audio | WER 6,93 % (fleurs-en) | apache-2.0 | ONNX |
| openai/whisper-small.en | ~244 M | 30 s de audio | no disponible en la info | apache-2.0 | PyTorch/safetensors |
| Whisper small (multilingüe) | ~244 M | 30 s de audio | no disponible en la info | apache-2.0 | PyTorch/safetensors |

La comparativa detallada con otros modelos ASR (por ejemplo, variantes de Wav2Vec2 o Conformer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción multilingüe.
- El WER depende del dominio y las condiciones acústicas; los valores reportados (6,31–6,93 %) corresponden a fleurs-en y pueden degradarse en audio ruidoso o con acentos.
- Riesgo de alucinación en segmentos de audio silenciosos o muy ruidosos, comportamiento conocido de Whisper.
- Las variantes cuantizadas pueden introducir pequeñas diferencias numéricas; `q4f16` tiene el WER más alto (6,93 %) frente a `yd-q4sf16` (6,31 %) y `fp16` (6,53 %).
- Para WebGPU es obligatorio `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`; el import plano usa un provider WebGPU antiguo donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Los grafos float32 de referencia no están publicados.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base `openai/whisper-small.en`.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-small.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small.en
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Paper de Whisper: no disponible en la información proporcionada.
