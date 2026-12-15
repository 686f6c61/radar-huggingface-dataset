# Younicorn/Qwen3-ASR-0.6B-ONNX

## Resumen

Qwen3-ASR-0.6B-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) Qwen/Qwen3-ASR-0.6B-hf, publicada por el usuario Younicorn. El repositorio agrupa en un único espacio todas las precisiones disponibles (fp16, int16, int8, q8f16 y yd-q8mf16), con grafos ONNX y pesos externos (`*.onnx_data`) que pueden cargarse directamente desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js).

El modelo base tiene 0,6 mil millones de parámetros y está orientado a transcripción de audio, con una licencia Apache 2.0 heredada del modelo original de Qwen. Su relevancia radica en que ofrece una alternativa lista para desplegar en entornos sin PyTorch, con múltiples niveles de cuantización medidos y documentados por el autor, incluyendo opciones para GPU, CPU, NPU, WebGPU, WASM y TensorRT.

El repositorio ocupa 8,5 GB en total y fue creado en diciembre de 2026. No se dispone de información sobre el pipeline, los idiomas soportados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3-ASR, orientado a reconocimiento automático de voz) |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8f16, yd-q8mf16 (Youni Dynamic, 8,4 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen/Qwen3-ASR-0.6B-hf en la información proporcionada. Por el nombre y la naturaleza del modelo, se trata de un sistema de reconocimiento automático de voz de la familia Qwen3-ASR con 0,6 B de parámetros, pero no se documentan en la model card el tipo de transformer, los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de este repositorio es la conversión a ONNX y la cuantización en varias precisiones. El autor indica que los grafos en float32 son la referencia a partir de la cual se construyen las demás variantes, pero no se publican. También señala que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas. Las mediciones de fidelidad se realizaron comparando la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto), según la naturaleza del modelo base.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Cuantización seleccionable según el compromiso entre calidad, tamaño y velocidad: fp16 (fidelidad 0,999), int16 (0,999), int8 (0,944), q8f16 (0,999) y yd-q8mf16 (0,998).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio adicional ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio o servidor sin dependencia de PyTorch: los grafos ONNX se cargan directamente con ONNX Runtime en Python o C++, lo que simplifica el despliegue en entornos con restricciones de dependencias.
- Inferencia en navegador mediante transformers.js o WebGPU: la variante fp16 (1.877 MB) o q8f16 (1.312 MB) permite ejecutar la transcripción en cliente sin backend dedicado, con fidelidad 0,999 respecto al grafo float32.
- Despliegue en dispositivos con NPU o aceleradores TensorRT: las variantes int16 e int8 están pensadas para NPU, WebNN y TensorRT, con 824 MB de tamaño cada una; int8 ofrece 0,944 de fidelidad y 2,9 runs/s medidos.
- Procesamiento en CPU de bajo consumo: las variantes int16, int8 y yd-q8mf16 están orientadas a CPU, WebNN y WASM, adecuadas para servidores sin GPU o entornos embebidos.
- Integración en pipelines de C# o C++: al ser ONNX con pesos externos, cualquier programa ONNX Runtime puede cargar los grafos sin conversiones adicionales, lo que facilita su inclusión en aplicaciones nativas.
- Evaluación y prototipado de ASR con control de calidad: el repositorio publica métricas de fidelidad coseno frente a float32 y de velocidad/memoria medidas en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, lo que permite elegir la precisión adecuada antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, WER, etc.) en la información disponible. El autor sí publica métricas de fidelidad y rendimiento de las variantes cuantizadas:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.877 MB | GPU, CPU, WebGPU, WASM | 0,999 | 18,7 runs/s (GPU) | 2.551 MB |
| int16 | 824 MB | NPU, CPU, WebNN, WASM | 0,999 | no medida | no medida |
| int8 | 824 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,944 | 2,9 runs/s | 3.663 MB |
| q8f16 | 1.312 MB | GPU, CPU, WASM | 0,999 | 18,8 runs/s (GPU) | 2.153 MB |
| yd-q8mf16 | 1.024 MB | GPU, CPU, WASM | 0,998 | 19,0 runs/s (GPU) | 2.185 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Un «run» es una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2.153 MB (q8f16) y 3.663 MB (int8) de memoria de proceso en carga ligera, según las mediciones del autor en RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA y al menos 4 GB de VRAM debería ser suficiente para las variantes fp16, q8f16 y yd-q8mf16.
- Cabe en GPU de consumo: sí, las variantes fp16, q8f16 y yd-q8mf16 están pensadas para GPU, CPU, WebGPU y WASM; int16 e int8 para NPU, TensorRT, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput estimados: 18,7 runs/s (fp16), 18,8 runs/s (q8f16), 19,0 runs/s (yd-q8mf16) en GPU; 2,9 runs/s (int8). No se midieron velocidad ni memoria para int16.
- Nota: no hay `decoder_model_merged` en int16 ni en int8 (usar el de fp16); no hay `embed_tokens` en yd-q8mf16 (usar el de fp16).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ASR de 0,6 B) ni datos de rendimiento de otros sistemas.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos, idiomas soportados ni dominio de aplicación del modelo base.
- Riesgo de alucinación en transcripción: no se han publicado métricas de WER ni evaluaciones de calidad sobre audio real en la información disponible.
- La variante int8 presenta una fidelidad de 0,944 frente a float32, inferior al resto (0,998-0,999), por lo que puede degradar la calidad de transcripción.
- Las variantes int16 e int8 no incluyen `decoder_model_merged`; es necesario usar el de fp16. La variante yd-q8mf16 no incluye `embed_tokens`; es necesario usar el de fp16.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio ocupa 8,5 GB en total, lo que puede ser relevante para entornos con almacenamiento limitado.
- No se documentan restricciones de contexto, idioma ni caveats adicionales para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
