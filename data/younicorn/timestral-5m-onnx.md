# Younicorn/timestral-5m-ONNX

## Resumen

Timestral-5M-ONNX es la exportación a formato ONNX del modelo base mistralai/Timestral-5M, publicada por el usuario Younicorn. Se trata de un modelo de 5 millones de parámetros orientado a la predicción de series temporales (forecasting), no a la generación de texto: las métricas de la model card (MASE sobre los datasets m4-hourly y tourism-monthly) confirman que su tarea principal es el pronóstico numérico.

El repositorio agrupa en un único lugar todos los grafos ONNX del modelo en distintas precisiones (`onnx/{componente}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente. Se publican dos precisiones: bf16 (11 MB) y fp32 (21 MB), además del grafo de referencia float32.

Es relevante ahora porque permite desplegar un modelo de forecasting muy pequeño en entornos con recursos limitados (GPU consumer, CPU, WebGPU o WASM) con latencias del orden de miles de series por segundo, algo útil para pipelines de predicción a gran escala donde el coste de inferencia es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting de series temporales; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 5 millones (según el nombre del modelo base, Timestral-5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp32 (ONNX) |
| Idiomas soportados | no disponible (tarea numérica de series temporales) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base mistralai/Timestral-5M más allá de que es un modelo de 5 millones de parámetros dedicado a forecasting. El repositorio ONNX contiene los grafos exportados por componente y precisión, con pesos externos adyacentes, y toma como referencia el grafo float32 a partir del cual se construyen las demás variantes.

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información disponible. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan en el repositorio.

## Capacidades

- Predicción de series temporales (forecasting) en dominios como datos horarios (m4-hourly) y mensuales (tourism-monthly).
- Inferencia en múltiples precisiones (bf16 y fp32) con grafos ONNX listos para ONNX Runtime.
- Ejecución en GPU con CUDA, en CPU, en WebGPU y en WASM según la precisión y el runtime.
- Carga directa desde Python, C++, C# y transformers.js.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo está orientado exclusivamente a forecasting numérico.

## Casos de uso

- Pronóstico de demanda horaria: el modelo puede generar predicciones sobre series con frecuencia horaria (como las del dataset m4-hourly, con MASE 0.78 en fp32) para planificación de capacidad en servicios con picos diarios.
- Previsión de series mensuales de negocio: adecuado para datos con estacionalidad mensual (tourism-monthly, MASE 1.44 en fp32), como previsión de ingresos o visitantes.
- Procesamiento masivo de series en batch: con rendimientos de 908,4 series/s en bf16 y 1099,9 series/s en fp32 sobre GPU, permite predecir miles de series en pipelines analíticos sin cuello de botella.
- Despliegue en el borde (edge) o en navegador: los grafos fp32 (21 MB) pueden ejecutarse en WebGPU y WASM, lo que habilita forecasting en aplicaciones web o dispositivos sin servidor dedicado.
- Integración en aplicaciones .NET o C++: al ser ONNX, se carga directamente desde C# o C++ en sistemas embebidos o de escritorio para predicción local de métricas.
- Monitorización de infraestructura: predicción de métricas de carga o tráfico a partir de series históricas en entornos con CPU únicamente, gracias a la baja huella de memoria (213 MB en fp32 con carga ligera).
- Prototipado rápido en Python: al publicarse el grafo float32 de referencia junto a las variantes bf16, se puede validar fidelidad (similitud coseno frente a float32) antes de elegir la precisión de producción.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|---|
| bf16 | 11 MB | CUDA | m4-hourly: 0.79 · tourism-monthly: 1.45 | 908,4 series/s | 209 MB |
| fp32 | 21 MB | GPU, CPU, WebGPU, WASM | m4-hourly: 0.78 · tourism-monthly: 1.44 | 1099,9 series/s (GPU) | 213 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones destinadas a ella. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria corresponde al proceso con carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Las celdas vacías de velocidad o memoria no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: 209 MB en bf16 y 213 MB en fp32 con carga ligera (según mediciones del autor en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor midió en una RTX 4070 Ti (12 GB), pero el modelo cabe holgadamente en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU (Intel i7-8700K usado en las mediciones) y en WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; ejecución con CUDA en GPU o en CPU/WebGPU/WASM según la precisión.
- Latencia y throughput: 908,4 series/s en bf16 (CUDA) y 1099,9 series/s en fp32 (GPU) según las mediciones proporcionadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base mistralai/Timestral-5M sería la referencia directa, pero no se incluyen sus especificaciones completas ni resultados de terceros para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La información sobre arquitectura, datos de entrenamiento e idiomas es muy escasa; no se puede evaluar el comportamiento fuera de los dominios de forecasting medidos (m4-hourly, tourism-monthly).
- Las métricas de calidad se limitan a dos datasets; el rendimiento en otras series temporales puede diferir.
- El modelo está orientado a forecasting numérico y no debe usarse para generación de texto ni tareas de lenguaje.
- La licencia es mistral-modified-mit, heredada del modelo base; conviene revisar sus términos antes de uso comercial, ya que no es una MIT estándar.
- Las mediciones de memoria y velocidad corresponden a condiciones de carga ligera y a un hardware concreto; en producción con batches mayores o pools de memoria por defecto el consumo será superior.
- El repositorio tiene un tamaño declarado de 0.0 GB y solo 49 descargas, lo que sugiere un proyecto reciente y poco validado por la comunidad; no hay evidencia de uso en producción.
- No se documentan sesgos ni riesgos de alucinación, pero al ser un modelo numérico de forecasting, los errores se manifestarán como predicciones inexactas (reflejados en los valores de MASE).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-5m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia (enlace del modelo base): https://huggingface.co/mistralai/Timestral-5M
