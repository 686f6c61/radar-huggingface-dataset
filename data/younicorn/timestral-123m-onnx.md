# Younicorn/timestral-123m-ONNX

## Resumen

Timestral-123M-ONNX es la exportación a formato ONNX del modelo fundacional de series temporales mistralai/Timestral-123M, publicada por el usuario Younicorn. El paquete incluye gráficos ONNX en varias precisiones (`fp16`, `q8f16` y `yd-q8mbf16`) con pesos externos, pensados para cargarse directamente desde cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) y, en el navegador, mediante onnxruntime-web con WebGPU o WASM.

El modelo base resuelve el problema de forecasting de series temporales con un enfoque de modelo fundacional: predice valores futuros a partir de series históricas sin entrenamiento específico por serie. Su interés actual radica en que combina una arquitectura de 123 millones de parámetros con cuantización de 8 bits que reduce el tamaño a 131-137 MB, permitiendo inferencia en CPU, GPU consumer y navegador con velocidades de 369 a 509 series por segundo en una RTX 4070 Ti.

La relevancia práctica de esta versión es la portabilidad: al ofrecer tres precisiones con calidad medida frente al gráfico float32 de referencia (similitud coseno y MASE en los conjuntos m4-hourly y tourism-monthly), permite desplegar el mismo modelo en entornos donde no es viable un stack de PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales (gráficos ONNX derivados de mistralai/Timestral-123M) |
| Parámetros totales | 123 M (según el nombre y el modelo base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `fp16`, `q8f16` (pesos 8 bits, cómputo float16), `yd-q8mbf16` (Youni Dynamic, 8,4 bits de media, cómputo bfloat16) |
| Idiomas soportados | No disponible (tarea numérica de forecasting, no lingüística) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), rutas `onnx/{component}_{precision}.onnx` |

Tabla de precisiones publicadas (medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precisión | Tamaño | Ejecución | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 246 MB | GPU, CPU, WebGPU, WASM | m4-hourly MASE 0,66 · tourism-monthly MASE 1,33 | 389,4 series/s (GPU) | 625 MB |
| `yd-q8mbf16` | 137 MB | CUDA | m4-hourly MASE 0,67 · tourism-monthly MASE 1,33 | 509,4 series/s | 443 MB |
| `q8f16` | 131 MB | GPU, CPU, WASM | m4-hourly MASE 0,66 · tourism-monthly MASE 1,33 | 369,6 series/s (GPU) | 439 MB |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo base mistralai/Timestral-123M; el repositorio solo documenta la capa de exportación ONNX. El modelo base pertenece a la familia de modelos fundacionales de series temporales de Mistral AI, con 123 millones de parámetros, y se distribuye como gráficos ONNX con pesos externos en rutas del tipo `onnx/{component}_{precision}.onnx`, lo que incluye decodificadores fusionados o pares divididos según el componente.

La información de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la documentación proporcionada. La innovación técnica destacable de esta versión es la cuantización Youni Dynamic (`yd-q8mbf16`), que promedia 8,4 bits con cómputo en bfloat16 y alcanza 509,4 series/s, frente a los 369,6 series/s de `q8f16` y los 389,4 series/s de `fp16`. Las variantes que perdían calidad o no aportaban mejoras fueron eliminadas; los gráficos float32 son la referencia de la que se derivan las demás precisiones y no se publican.

## Capacidades

- Forecasting de series temporales: predicción de valores futuros a partir de series históricas, con pipeline `time-series-forecasting`.
- Evaluación en conjuntos de referencia de series temporales: m4-hourly y tourism-monthly, con métrica MASE.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior: WebGPU (`executionProviders: ["webgpu"]`) y WASM.
- Inferencia en CPU y GPU con el mismo paquete de pesos según la precisión elegida.
- Soporte de procesamiento por lotes (el autor advierte de que lotes mayores incrementan la memoria).
- Tool calling, agentes, razonamiento textual, visión, audio y capacidades multilingües: no disponibles en esta información (modelo numérico de forecasting).

## Casos de uso

- Previsión de demanda en comercio electrónico: usar `q8f16` en CPU para generar predicciones por lotes de ventas horarias o diarias a partir del histórico, aprovechando los 369,6 series/s medidos en GPU y la huella de 439 MB.
- Planificación de capacidad en infraestructuras: ejecutar `yd-q8mbf16` sobre GPU CUDA para estimar carga futura (CPU, red, almacenamiento) con 509,4 series/s, útil cuando hay miles de series que reentrenar por separado resultaría inviable.
- Previsión turística y estacionalidad: el modelo reporta MASE 1,33 en tourism-monthly, lo que lo hace adecuado para series mensuales con estacionalidad marcada en planificación de aforo y reservas.
- Analítica embebida en navegador: cargar `fp16` o `q8f16` con onnxruntime-web 1.30 y WebGPU para ofrecer gráficos de previsión interactivos sin enviar datos de la serie al servidor; WASM queda como alternativa en clientes sin WebGPU.
- Integración en aplicaciones .NET o C++: consumir los gráficos ONNX directamente desde el runtime nativo, sin dependencia de Python, en sistemas de monitorización industrial o SCADA.
- Monitorización de métricas de producto: predecir la evolución de KPIs (usuarios activos, latencia, errores) a partir de series históricas y detectar desviaciones frente a la previsión, con despliegue en contenedores ligeros de 131-137 MB.
- Procesamiento por lotes en servidores sin GPU: usar la precisión `q8f16` en CPU dentro de pipelines programados (cron) para regenerar previsiones periódicamente con bajo consumo de memoria.

## Benchmarks y rendimiento

| Precisión | m4-hourly (MASE) | tourism-monthly (MASE) | Fidelidad frente a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 0,66 | 1,33 | No disponible numéricamente | 389,4 series/s (GPU) | 625 MB |
| `yd-q8mbf16` | 0,67 | 1,33 | No disponible numéricamente | 509,4 series/s (CUDA) | 443 MB |
| `q8f16` | 0,66 | 1,33 | No disponible numéricamente | 369,6 series/s (GPU) | 439 MB |

Notas del autor: la fidelidad se mide como similitud coseno de las salidas frente al gráfico float32 sobre entradas reales (1 = idéntico), pero no se publican los valores numéricos por precisión. En MASE, menor es mejor. Las celdas vacías de velocidad o memoria corresponden a precisiones no medidas en sus propias condiciones. No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos fundacionales de series temporales) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada en carga ligera: 625 MB con `fp16`, 443 MB con `yd-q8mbf16` y 439 MB con `q8f16`; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); `yd-q8mbf16` requiere CUDA, mientras que `fp16` y `q8f16` funcionan en GPU, CPU y WASM.
- GPU consumer: sí cabe en cualquier GPU consumer con más de 1 GB de memoria libre, dado el tamaño de 131-246 MB de pesos.
- CPU: `fp16` y `q8f16` están soportados en CPU (medido sobre Intel i7-8700K).
- Navegador: WebGPU requiere onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`; WASM funciona desde cualquiera de las dos importaciones.
- Opciones de despliegue: ONNX Runtime nativo (Python, C++, C#), transformers.js y onnxruntime-web. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 389,4 series/s (`fp16`, GPU), 509,4 series/s (`yd-q8mbf16`, CUDA) y 369,6 series/s (`q8f16`, GPU). No se publican latencias por serie ni mediciones en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos fundacionales de series temporales comparables en la información proporcionada. La única comparación interna disponible es entre las propias precisiones del repositorio:

| Modelo | Parámetros | Tamaño | MASE m4-hourly | MASE tourism-monthly | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| timestral-123m-ONNX `fp16` | 123 M | 246 MB | 0,66 | 1,33 | mistral-modified-mit | ONNX (HF) |
| timestral-123m-ONNX `q8f16` | 123 M | 131 MB | 0,66 | 1,33 | mistral-modified-mit | ONNX (HF) |
| timestral-123m-ONNX `yd-q8mbf16` | 123 M | 137 MB | 0,67 | 1,33 | mistral-modified-mit | ONNX (HF, CUDA) |
| mistralai/Timestral-123M | 123 M | No disponible | No disponible | No disponible | mistral-modified-mit | Modelo base en HF |

## Limitaciones y advertencias

- Licencia `mistral-modified-mit`: es una licencia modificada de MIT; conviene revisar los términos exactos antes de uso comercial en producción.
- WebGPU: la importación `onnxruntime-web` sin sufijo mantiene el proveedor WebGPU antiguo y algunos gráficos `fp16` producen salidas incorrectas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- `yd-q8mbf16` solo está disponible en CUDA; no funciona en CPU ni en navegador.
- Los gráficos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad coseno de forma directa.
- No se documentan sesgos, comportamiento fuera de distribución ni límites de longitud de serie; al ser un modelo numérico de forecasting, no hay evaluación de idiomas.
- Riesgo de alucinación en sentido literal no aplica, pero sí el riesgo de previsiones poco fiables en series con regímenes distintos a los de entrenamiento; los datos de entrenamiento no están disponibles.
- La memoria medida corresponde a carga ligera; con lotes grandes o configuración por defecto del pool de ONNX Runtime el consumo crece.
- El repositorio tiene 96 descargas y 0 likes, por lo que la validación comunitaria de esta exportación es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-123m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Licencia (enlace indicado por el autor): https://huggingface.co/mistralai/Timestral-123M
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
