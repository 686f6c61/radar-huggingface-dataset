# Younicorn/whisper-base.en-ONNX

## Resumen

Younicorn/whisper-base.en-ONNX es una redistribución en formato ONNX de openai/whisper-base.en, el modelo de reconocimiento automático del habla (ASR) de OpenAI de la gama "base" orientado exclusivamente al inglés. El autor, Younicorn, publica en un único repositorio los grafos ONNX de todos los componentes del modelo (encoder y decoder) en cuatro precisiones: fp16, q8f16, fp8 e int16, junto con los pesos externos en ficheros `.onnx_data`. El objetivo es facilitar la inferencia fuera del ecosistema PyTorch, directamente con ONNX Runtime en Python, C++, C#, WebGPU o WASM.

El interés principal reside en la cuantización: la variante q8f16 ocupa 105 MB frente a los 146 MB de fp16, mantiene la misma tasa de error de palabra (WER de 8,97 % en fleurs-en según el autor) y una fidelidad de 1,000 respecto al grafo float32, con 57,1 veces tiempo real en una RTX 4070 Ti. Esto lo hace adecuado para despliegues en navegador, aplicaciones de escritorio y entornos con memoria limitada.

El repositorio tiene 123 descargas y 0 likes, está creado en diciembre de 2026 y licenciado bajo Apache 2.0, heredando la licencia del modelo base de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, openai/whisper-base.en) exportado a ONNX |
| Parámetros totales | no disponible (el modelo base Whisper base tiene ~74 M parámetros, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s; dato no explícito en la información) |
| Tipos de cuantización | fp16, q8f16 (pesos 8 bits, cómputo fp16), fp8 E4M3 W8A8, int16 A16W8 |
| Idiomas soportados | inglés (`en`, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `.onnx` + pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder que convierte espectrogramas log-Mel de audio en tokens de texto, entrenado originalmente por OpenAI sobre datos de audio-transcripción en inglés. Este repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) más allá de la referencia a openai/whisper-base.en; esa información debe consultarse en la model card del modelo original.

La aportación técnica del repositorio es la exportación a ONNX y la cuantización en varias precisiones, verificadas frente al grafo float32 de referencia:
- `fp16`: pesos y cómputo en float16.
- `q8f16`: pesos en 8 bits, cómputo en float16.
- `fp8`: pesos y activaciones en FP8 E4M3 (W8A8), para TensorRT y CUDA.
- `int16`: activaciones int16, pesos int8 (A16W8), para NPU, CPU, WebNN y WASM.

El autor indica que las variantes que perdían calidad o no aportaban mejora fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, mediante la pipeline `automatic-speech-recognition`.
- Inferencia mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o posterior vía WebGPU y WASM.
- Soporte de precisión reducida (fp16, q8f16, fp8, int16) con distintas plataformas objetivo (GPU, CPU, NPU, WebGPU, WebNN, WASM).
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes ni multimodalidad.

## Casos de uso

- Transcripción en navegador: la variante WASM o WebGPU permite transcribir audio sin enviar datos a un servidor, útil en aplicaciones de notas de voz o dictado con privacidad.
- Despliegue en aplicaciones de escritorio: los grafos ONNX se cargan desde C# o C++ para transcripción local sin dependencia de PyTorch.
- Subtitulado de audio en tiempo casi real: a 57,1 veces tiempo real en RTX 4070 Ti con q8f16, permite procesar audio en lote o en streaming moderado.
- Sistemas embebidos y edge: `int16` está pensado para NPU y CPU/WASM, lo que lo hace adecuado para dispositivos con recursos muy limitados y sin GPU.
- Integración en pipelines con ONNX Runtime: el formato estándar permite incrustar el modelo en servidores de inferencia existentes o en microservicios que ya usan ONNX Runtime en lugar de un entorno PyTorch.
- Pruebas de conformidad y comparación de cuantizaciones: al ofrecer varias precisiones en un repositorio, sirve como banco de pruebas para medir el impacto de la cuantización en WER y fidelidad.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precisión | Tamaño | Plataformas | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 146 MB | GPU, CPU, WebGPU, WASM | WER 8,97 % (fleurs-en) | 1,000 | 50,3x tiempo real (GPU) | 745 MB |
| `q8f16` | 105 MB | GPU, CPU, WebGPU, WASM | WER 8,97 % (fleurs-en) | 1,000 | 57,1x tiempo real (GPU) | 711 MB |
| `fp8` | 127 MB | TensorRT, CUDA | no medido | 0,969 | 52,6x tiempo real | 632 MB |
| `int16` | 131 MB | NPU, CPU, WebNN, WASM | no medido | 0,999 | no medido | no medido |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. No se han publicado resultados de MMLU, HumanEval ni GSM8K (no aplican a este tipo de modelo); el único dato de calidad es el WER en fleurs-en.

## Requisitos de hardware

- VRAM estimada: entorno a 700-750 MB de memoria de proceso en carga ligera con `fp16` y `q8f16`, según las medidas del autor.
- GPU recomendadas: RTX 4070 Ti (medida por el autor); se espera un rendimiento inferior en GPUs CUDA más modestas, sin datos concretos.
- Cabe en GPU de consumo: sí, con una huella inferior a 1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior (WebGPU/WASM), TensorRT para `fp8`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,3x tiempo real (`fp16`) y 57,1x tiempo real (`q8f16`) en GPU, según el autor. Para `int16` no se publican cifras.
- Aviso de compatibilidad: en WebGPU, la capa `q8f16` requiere onnxruntime-web 1.30 o posterior; la importación antigua de WebGPU no carga esas capas y algunos grafos `fp16` dan salidas incorrectas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-base.en-ONNX | no disponible en la ficha (~74 M en el base) | no disponible | WER 8,97 % en fleurs-en | Apache 2.0 | Hugging Face (123 descargas) |
| openai/whisper-base.en | ~74 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, modelo de referencia |
| openai/whisper-small.en | ~244 M (aprox., no confirmado) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Whisper tiny.en | ~39 M (aprox., no confirmado) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

Las cifras de parámetros de los modelos alternativos no se han verificado en la información proporcionada. La ventaja de esta variante frente al modelo original es la disponibilidad de formatos ONNX cuantizados y ejecutables en navegador; la desventaja es que solo cubre inglés y no hay datos publicados de rendimiento de las demás variantes.

## Limitaciones y advertencias

- Solo inglés: no reconoce ni traduce otros idiomas.
- Riesgo de alucinación habitual en Whisper: puede generar transcripciones que no corresponden al audio, especialmente con silencio o ruido.
- Sesgos heredados del modelo base de OpenAI (acentos, ruido de fondo, dominios especializados), no documentados en esta ficha.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución; debe consultarse la licencia del modelo base openai/whisper-base.en.
- Solo se documenta una evaluación de calidad en `fp16` y `q8f16`; las variantes `fp8` e `int16` no tienen WER publicado.
- Los grafos float32 de referencia no están publicados, por lo que no se puede recalcular directamente la fidelidad.
- Compatibilidad de WebGPU sensible a la versión de onnxruntime-web; versiones antiguas producen resultados incorrectos en `fp16` y no cargan `q8f16`.
- La memoria declarada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Repositorio con muy poca tracción (123 descargas, 0 likes), sin evidencia de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/whisper-base.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base.en
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
