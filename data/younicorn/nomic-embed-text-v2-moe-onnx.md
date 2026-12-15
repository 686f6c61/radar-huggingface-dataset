# Younicorn/nomic-embed-text-v2-moe-ONNX

## Resumen

`Younicorn/nomic-embed-text-v2-moe-ONNX` es una conversión a formato ONNX del modelo de embeddings `nomic-ai/nomic-embed-text-v2-moe`, publicada por el usuario Younicorn. Se trata de una familia de grafos ONNX exportados en distintas precisiones (fp16, int16, q4, q4f16, q8 y una cuantización propia denominada yd-q4sf16) que permiten ejecutar el modelo de embeddings en cualquier runtime compatible con ONNX Runtime: Python, C++, C#, WebGPU, WASM o WebNN.

El modelo base es un transformer MoE de tipo `nomic_bert` orientado a la generación de representaciones vectoriales (embeddings) de texto, no a la generación de texto. La relevancia de esta conversión radica en que ofrece una única fuente con todas las precisiones, con métricas de fidelidad respecto al grafo float32 de referencia y datos de velocidad y memoria medidos en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K), lo que facilita la elección de la precisión adecuada según el entorno de despliegue.

El repositorio ocupa 6,7 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `nomic_bert` (MoE, según el modelo base) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4 (pesos 4 bits, cómputo fp32), q4f16 (pesos 4 bits, cómputo fp16), q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, cómputo fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `nomic-ai/nomic-embed-text-v2-moe`, un modelo de embeddings de arquitectura MoE (mixture of experts) basado en `nomic_bert`. Esta conversión no entrena ni modifica el modelo: exporta el modelo base a grafos ONNX en seis precisiones distintas y publica métricas de fidelidad (similitud coseno frente al grafo float32 de referencia) y de rendimiento medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

Las precisiones publicadas y sus métricas declaradas por el autor son:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 952 MB | GPU, CPU, WebGPU, WASM | 1,000 | 55,9 runs/s (GPU) | 1.173 MB |
| int16 | 1.055 MB | NPU, CPU, WebNN, WASM | 0,999 | No disponible | No disponible |
| q4 | 920 MB | CPU, WASM | 0,932 | 6,9 runs/s | 906 MB |
| q4f16 | 545 MB | GPU, CPU, WebGPU, WASM | 0,955 | 51,1 runs/s (GPU) | 677 MB |
| q8 | 478 MB | CPU, WASM | 0,915 | 3,1 runs/s | 302 MB |
| yd-q4sf16 | 298 MB | GPU, CPU, WASM | 0,988 | 50,6 runs/s (GPU) | 579 MB |

Un "run" se define como una llamada a todos los componentes del modelo sobre entradas grabadas. El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto (representaciones vectoriales) para tareas de recuperación, similitud semántica y búsqueda vectorial; el modelo no genera texto.
- Ejecución en múltiples runtimes mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y WebNN.
- Selección de precisión según el entorno: fp16 para GPU, int16 para NPU/WebNN, q4/q8 para CPU y WASM, q4f16 y yd-q4sf16 para GPU con menor huella de memoria.
- Cuantización dinámica propia (yd-q4sf16) con 4,5 bits de media y fidelidad declarada de 0,988 frente a fp32.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible (el modelo es exclusivamente de embeddings).

## Casos de uso

- Búsqueda semántica en aplicaciones web: el grafo q4f16 (545 MB) o yd-q4sf16 (298 MB) permite ejecutar el modelo en el navegador mediante WebGPU o WASM, habilitando búsqueda vectorial local sin servidor.
- Recuperación aumentada (RAG) en backend Python: el grafo fp16 (952 MB) se carga con ONNX Runtime y CUDA en una GPU consumer para indexar y consultar corpus documentales con alta fidelidad (1,000 respecto a fp32).
- Indexación por lotes en CPU: el grafo q8 (478 MB, 302 MB de memoria) es adecuado para entornos sin GPU donde el throughput no es crítico (3,1 runs/s medidos en i7-8700K).
- Despliegue en dispositivos con NPU: el grafo int16 (A16W8) está pensado para NPU y WebNN, útil en portátiles con aceleradores de IA integrados.
- Sistemas de recomendación o deduplicación de contenido: los embeddings permiten calcular similitud coseno entre ítems; la precisión q4 (fidelidad 0,932) puede bastar para tareas de agrupación aproximada.
- Integración en aplicaciones .NET o C++: al ser ONNX, el modelo se carga directamente desde C# o C++ mediante ONNX Runtime sin dependencias de Python.
- Evaluación comparativa de precisiones: el repositorio incluye todas las variantes en un solo lugar, lo que facilita medir el compromiso calidad/velocidad/memoria en el hardware propio del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, MTEB, etc.) en la información disponible. El autor solo publica métricas de fidelidad frente al grafo float32 y de velocidad/memoria en el hardware de prueba:

| Precision | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 1,000 | 55,9 runs/s (GPU) | 1.173 MB |
| int16 | 0,999 | No disponible | No disponible |
| q4 | 0,932 | 6,9 runs/s | 906 MB |
| q4f16 | 0,955 | 51,1 runs/s (GPU) | 677 MB |
| q8 | 0,915 | 3,1 runs/s | 302 MB |
| yd-q4sf16 | 0,988 | 50,6 runs/s (GPU) | 579 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 298 MB (yd-q4sf16) y 1.055 MB (int16) de tamaño de pesos; memoria de proceso medida entre 302 MB (q8) y 1.173 MB (fp16) en carga ligera.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti de 12 GB; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre debería poder ejecutar las variantes fp16 y q4f16.
- Cabe en GPU consumer: sí, todas las precisiones caben holgadamente en GPUs consumer de 8 GB o menos; yd-q4sf16 (298 MB) y q8 (478 MB) caben incluso en GPUs integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CUDA, WebGPU, WASM, WebNN) y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es de embeddings, no de generación).
- Latencia y throughput estimados: 55,9 runs/s en GPU con fp16, 51,1 runs/s con q4f16, 50,6 runs/s con yd-q4sf16; en CPU, 6,9 runs/s con q4, 3,1 runs/s con q8. Un run es una llamada a todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/nomic-embed-text-v2-moe-ONNX | No disponible | No disponible | ONNX (6 precisiones) | Apache-2.0 | Hugging Face, 32 descargas |
| nomic-ai/nomic-embed-text-v2-moe | No disponible | No disponible | Safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Otras conversiones ONNX de modelos de embeddings | No disponible | No disponible | ONNX | Variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de parámetros del modelo base en la información proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La fidelidad de las cuantizaciones q4 (0,932) y q8 (0,915) implica una pérdida de calidad medible frente a fp32; para tareas sensibles a la precisión conviene usar fp16 o yd-q4sf16 (0,988).
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad sin el modelo base.
- Los datos de memoria y velocidad se midieron en carga ligera y con un hardware concreto; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más recursos.
- No se especifican los idiomas soportados ni la longitud de contexto del modelo base en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de este.
- El repositorio tiene 32 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Riesgo de sesgos y de alucinación: no disponible en la información proporcionada (el modelo produce embeddings, no texto generado).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nomic-embed-text-v2-moe-ONNX
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe
