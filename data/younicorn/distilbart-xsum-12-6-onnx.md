# Younicorn/distilbart-xsum-12-6-ONNX

## Resumen

`Younicorn/distilbart-xsum-12-6-ONNX` es una conversión a ONNX del modelo de resumen de texto `sshleifer/distilbart-xsum-12-6`, un BART destilado de 12 capas en el codificador y 6 en el decodificador, especializado en resumen abstractivo de noticias en inglés. El repositorio agrupa en un único lugar varias precisiones cuantizadas del grafo (fp16, fp8, int16, q8 y q4f16), cada una con sus pesos externos adyacentes, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, ONNX Runtime Web) pueda cargarlas directamente.

Lo relevante ahora es su orientación a despliegue: incluye métricas propias de fidelidad frente al grafo en float32, tamaño en disco, velocidad y memoria medida en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29, y soporte explícito de WebGPU y WASM en navegador con `onnxruntime-web` 1.30 o superior. No es una variante genérica: las precisiones que perdían calidad o no aportaban nada fueron eliminadas, y el repositorio publica exclusivamente los grafos cuantizados, no el float32 de referencia.

El modelo resuelve la tarea de resumen abstractivo en inglés (estilo XSum, resúmenes de una frase) y está pensado para integrarse en servicios que necesitan resumir artículos o documentos sin depender de un servidor GPU de gran tamaño. El repo ocupa 7,4 GB en total por acumular todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (transformer encoder-decoder, 12 capas encoder / 6 capas decoder) |
| Parametros totales | no disponible en la model card (modelo base: distilbart-xsum-12-6) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), patron `onnx/{component}_{precision}.onnx` |

Tamanos por precision (un solo programa cargado, decoder fusionado o su par separado, no ambos):

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 715 MB | GPU, CPU, WebGPU, WASM | rougeL 22.14 % en cnn-dailymail | 1.000 | 5.4 articulos/s (GPU) | 1.179 MB |
| fp8 | 513 MB | TensorRT, CUDA | no disponible | 0.996 | 5.4 articulos/s | 842 MB |
| int16 | 513 MB | NPU, CPU, WebNN, WASM | no disponible | 0.998 | no disponible | no disponible |
| q8 | 386 MB | CPU, WASM | rougeL 22.35 % en cnn-dailymail | 0.994 | 0.42 articulos/s | 957 MB |
| q4f16 | 305 MB | GPU, CPU, WebGPU, WASM | rougeL 23.49 % en cnn-dailymail | 0.977 | 5.7 articulos/s (GPU) | 789 MB |

## Arquitectura y entrenamiento

El modelo subyacente es un BART destilado (`distilbart-xsum-12-6`): un transformer encoder-decoder con 12 capas en el codificador y 6 en el decodificador, obtenido por destilación del BART-Large-XSum original. El repositorio no documenta el proceso de entrenamiento, el número de tokens usados ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo base `sshleifer/distilbart-xsum-12-6`, no reproducida en esta model card.

La contribución técnica de este repositorio es la conversión y cuantización del grafo a ONNX: pesos externos separados (`*.onnx_data`), decoder en versión fusionada y también en par separado, y cinco precisiones seleccionadas tras descartar las que perdían calidad o no aportaban ganancia. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico), con valores entre 0,977 (q4f16) y 1,000 (fp16). Las gráficas float32 de referencia no se publican. En `fp8` la velocidad y la memoria indicadas son la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`.

## Capacidades

- Generación de texto y resumen abstractivo (pipeline `summarization`), en estilo XSum de resúmenes concisos de una frase.
- Resumen de artículos de noticias en inglés (evaluado con rougeL sobre cnn-dailymail).
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, NPU, WebNN y navegador.
- Soporte de WebGPU en navegador mediante `onnxruntime-web/webgpu` (versión 1.30 o superior); WASM funciona desde cualquiera de los dos imports.
- Ejecución en CPU, GPU CUDA, TensorRT y aceleradores NPU según la precisión elegida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Resumen de noticias en un lector RSS: el modelo condensa cada artículo en una frase gracias a su especialización en el estilo XSum, usando la variante q4f16 en un servicio web pequeño con acceso a GPU.
- Resumen en el navegador sin backend: con `fp16` o `q4f16` y `onnxruntime-web/webgpu`, el texto del usuario se resume en cliente, sin enviar el documento íntegro a un servidor.
- Procesado por lotes en CPU: la variante `q8` (386 MB, 0.42 artículos/s) permite resumir archivos masivos de noticias para indexación o boletines en un servidor sin GPU.
- Despliegue en NPU/Edge: `int16` (513 MB, fidelidad 0.998) está pensada para aceleradores NPU y WebNN, útil en dispositivos de baja potencia que requieren resúmenes locales.
- Inferencia con TensorRT en producción: `fp8` ofrece el mismo rendimiento que `fp16` (5.4 artículos/s) con 842 MB de memoria, adecuado para pipelines de contenido en GPU NVIDIA con cuotas de VRAM limitadas.
- Servicio de resúmenes interno para medios: un endpoint con ONNX Runtime en C++ o C# que sirve variantes `fp16` y entrega una frase por artículo en menos de un segundo por elemento a ~5.4 artículos/s por GPU.

## Benchmarks y rendimiento

Calidad medida por el autor sobre cnn-dailymail (rougeL):

| Precision | rougeL (cnn-dailymail) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 22.14 % | 1.000 | 5.4 articulos/s (GPU) | 1.179 MB |
| q8 | 22.35 % | 0.994 | 0.42 articulos/s | 957 MB |
| q4f16 | 23.49 % | 0.977 | 5.7 articulos/s (GPU) | 789 MB |
| fp8 | no disponible | 0.996 | 5.4 articulos/s | 842 MB |
| int16 | no disponible | 0.998 | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones destinadas a ella. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 789 MB (q4f16, GPU) y 1.179 MB (fp16, GPU) en carga ligera; `fp8` 842 MB, `q8` 957 MB. Un mayor tamaño de lote o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midió con una RTX 4070 Ti (12 GB) y CUDA; `fp8` requiere TensorRT o CUDA, y `int16` está destinada a NPU, CPU, WebNN y WASM.
- Cabe en GPU de consumo: sí, todas las variantes GPU caben en tarjetas de 12 GB y presumiblemente en tarjetas de 8 GB, dado el pico de memoria por debajo de 1,2 GB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, TensorRT (fp8), WebNN/NPU (int16), y ONNX Runtime Web con WebGPU o WASM. No hay indicación de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~5,4 artículos/s en GPU con fp16 y fp8; ~5,7 artículos/s con q4f16; 0,42 artículos/s con q8 en CPU. No hay datos de latencia por artículo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-ONNX | no disponible | no disponible | rougeL 22.14-23.49 % (cnn-dailymail) | apache-2.0 | ONNX (fp16, fp8, int16, q8, q4f16) | 134 descargas, 5 precisiones |
| sshleifer/distilbart-xsum-12-6 (base) | no disponible | no disponible | no disponible | apache-2.0 | PyTorch / safetensors no disponible | Modelo original del que deriva |
| BART destilados similares (p. ej. distilbart-cnn-12-6) | no disponible | no disponible | no disponible | apache-2.0 | según repositorio | No consultado en esta ficha |

Los datos de parámetros, contexto y rendimiento de los comparables no están disponibles en la información proporcionada; la única referencia directa es el modelo base `sshleifer/distilbart-xsum-12-6`, con la misma licencia apache-2.0.

## Limitaciones y advertencias

- Idiomas: solo inglés; no se documenta soporte multilingüe.
- Tarea: especializado en resumen abstractivo estilo XSum (una frase); no está orientado a generación abierta, código o razonamiento.
- Alucinación: los resúmenes abstractivos pueden introducir contenido no presente en el original; en producción conviene validar la fidelidad al documento fuente.
- Sesgos: no se documentan sesgos conocidos en la model card; el modelo hereda los del corpus de entrenamiento del base.
- Licencia apache-2.0: permite uso comercial, pero el repositorio no incluye avisos adicionales sobre atribución ni sobre el modelo base.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la comparación de fidelidad sin generar uno propio.
- En WebGPU, el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos `fp16` dan salidas incorrectas; debe usarse `onnxruntime-web/webgpu` 1.30 o superior.
- La velocidad y memoria de `fp8` son la ganancia sobre `fp16` medida en TensorRT aplicada a la fila de `fp16`, no medidas en condiciones propias de `fp8`.
- El repo pesa 7,4 GB por incluir todas las variantes; hay que descargar solo la precisión y los `*.onnx_data` necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
