# Younicorn/timestral-123m-ONNX

## Resumen

`Younicorn/timestral-123m-ONNX` es una conversión a ONNX del modelo base `mistralai/Timestral-123M`, publicada por el usuario Younicorn. Se trata de una familia de grafos ONNX cuantizados en varias precisiones (fp16 y una cuantización dinámica propia denominada Youni Dynamic) orientados a la inferencia de modelos de series temporales, no a generación de texto. El repositorio agrupa todas las precisiones en un único lugar con pesos externos adyacentes (`*.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo base tiene 123 millones de parámetros y está especializado en predicción de series temporales, como evidencian las métricas publicadas (MASE sobre los conjuntos m4-hourly y tourism-monthly). La relevancia de esta conversión radica en que ofrece alternativas ligeras y portables para desplegar el modelo en GPU, CPU, WebGPU y WASM con un coste de memoria y tamaño reducido: 246 MB en fp16 y 137 MB en la cuantización yd-q8mbf16.

La ficha se redacta a partir de la información disponible en Hugging Face y la model card; los datos no presentes se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de series temporales; arquitectura interna no detallada en la información proporcionada) |
| Parámetros totales | 123 millones (según el nombre del modelo base) |
| Parámetros activos | no aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (float16) y yd-q8mbf16 (Youni Dynamic, 8,4 bits de media con cómputo en bfloat16) |
| Idiomas soportados | no disponible (modelo orientado a series temporales, no a texto) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `mistralai/Timestral-123M` ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de conversión y cuantización realizado por Younicorn: se generan grafos ONNX por componente y precisión (`onnx/{component}_{precision}.onnx`) con pesos externos, y se publican únicamente las variantes que mantienen la calidad o aportan ventajas. Los grafos en float32 son la referencia a partir de la cual se construyen las demás precisiones, pero no se publican.

La cuantización `yd-q8mbf16` (Youni Dynamic) emplea 8,4 bits de media con cómputo en bfloat16 y está orientada a CUDA. La variante `fp16` usa pesos y cómputo en float16 y es portable a GPU, CPU, WebGPU y WASM. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Predicción de series temporales (forecasting), evaluada con la métrica MASE sobre los conjuntos m4-hourly y tourism-monthly.
- Ejecución en múltiples entornos mediante ONNX Runtime: GPU con CUDA, CPU, WebGPU y WASM.
- Carga directa desde Python, C++, C# y transformers.js.
- Dos precisiones publicadas con compromisos distintos de tamaño, velocidad y memoria.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo está orientado a series temporales.
- Capacidades multilingües: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Predicción de demanda horaria: usar la variante `fp16` o `yd-q8mbf16` para generar pronósticos sobre series horarias (como las del conjunto m4-hourly), con un MASE de 0,66-0,67 y un rendimiento de 439-571 series por segundo en una RTX 4070 Ti.
- Pronóstico de flujos turísticos mensuales: aplicar el modelo a series mensuales (tourism-monthly, MASE 1,33) para planificación de capacidad y recursos.
- Despliegue en navegador: emplear la variante `fp16` vía WebGPU o WASM para inferencia de series temporales en cliente sin backend dedicado.
- Integración en aplicaciones .NET o C++: cargar los grafos ONNX directamente desde C# o C++ en pipelines de análisis de series existentes.
- Procesamiento por lotes en CPU: usar `fp16` en CPU para escenarios sin GPU donde el tamaño reducido (246 MB) y la memoria contenida (561 MB) son críticos.
- Servicio de forecasting de alta concurrencia en GPU: desplegar `yd-q8mbf16` en CUDA para maximizar el número de series procesadas por segundo con menor huella de memoria (387 MB).
- Prototipado con transformers.js: integrar el modelo en aplicaciones JavaScript/TypeScript para experimentación rápida con series temporales.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas de forecasting y rendimiento medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 246 MB | GPU, CPU, WebGPU, WASM | m4-hourly: 0,66 · tourism-monthly: 1,33 | 571,2 series/s (GPU) | 561 MB |
| yd-q8mbf16 | 137 MB | CUDA | m4-hourly: 0,67 · tourism-monthly: 1,33 | 439,6 series/s | 387 MB |

La fidelidad frente al grafo float32 se mide como similitud coseno (1 = idéntico), pero no se publican valores numéricos concretos de esa métrica. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 561 MB de memoria de proceso en fp16 y 387 MB en yd-q8mbf16 en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la medición de referencia se realizó en una NVIDIA RTX 4070 Ti (12 GB); yd-q8mbf16 requiere CUDA.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido consumo de memoria (inferior a 1 GB).
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; la variante fp16 es compatible con GPU, CPU, WebGPU y WASM.
- Latencia y throughput: 571,2 series/s en GPU para fp16 y 439,6 series/s para yd-q8mbf16 (medidos en RTX 4070 Ti).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La única comparación interna disponible es entre las dos precisiones publicadas:

| Precisión | Tamaño | Velocidad (GPU) | Memoria | MASE m4-hourly |
|---|---|---|---|---|
| fp16 | 246 MB | 571,2 series/s | 561 MB | 0,66 |
| yd-q8mbf16 | 137 MB | 439,6 series/s | 387 MB | 0,67 |

## Limitaciones y advertencias

- El modelo está orientado a series temporales; no debe esperarse capacidad de generación de texto ni de razonamiento lingüístico.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al no ser un modelo de lenguaje, el riesgo de alucinación textual no aplica, pero la calidad del pronóstico depende de la distribución de las series de entrada.
- La variante yd-q8mbf16 está restringida a CUDA; para CPU, WebGPU o WASM debe usarse fp16.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad coseno directamente.
- La licencia mistral-modified-mit es la del modelo base; deben revisarse sus términos para uso comercial.
- Las métricas de rendimiento se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); otros entornos pueden variar.
- El repositorio tiene un uso muy bajo (44 descargas, 0 likes) y no se ha publicado pipeline ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/timestral-123m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Licencia (referencia del modelo base): https://huggingface.co/mistralai/Timestral-123M
