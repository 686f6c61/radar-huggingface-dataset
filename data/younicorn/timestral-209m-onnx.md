# Younicorn/timestral-209m-ONNX

## Resumen

Timestral-209M-ONNX es la exportación a formato ONNX de Timestral-209M, un modelo fundacional de series temporales desarrollado por Mistral AI y distribuido en este repositorio por el usuario Younicorn. El modelo base está orientado a la predicción (forecasting) de series temporales y se publica aquí en dos precisiones (fp16 y q8f16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente, incluso en navegador mediante WebGPU o WASM.

El repositorio incluye variantes que el autor midió y conservó solo si mantenían la fidelidad respecto al grafo float32 de referencia: fp16 (420 MB) y q8f16 (223 MB, pesos de 8 bits con cómputo en float16). Según la model card, ambas precisiones obtienen el mismo MASE en los conjuntos evaluados (0,67 en m4-hourly y 1,35 en tourism-monthly), con un rendimiento de en torno a 413-423 series por segundo en una RTX 4070 Ti.

Su relevancia radica en ofrecer una vía de despliegue ligera y portable de un modelo fundacional de forecasting de 209 millones de parámetros, con licencia mistral-modified-mit y sin necesidad de infraestructura GPU dedicada para las variantes compatibles con CPU y navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; arquitectura interna no detallada en la información proporcionada) |
| Parámetros totales | 209 millones (según el nombre del modelo base, Timestral-209M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (float16 pesos y cómputo) y q8f16 (pesos de 8 bits, cómputo float16) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit (licencia "other" en metadatos de HF) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Timestral-209M (tipo de transformer, mecanismo de atención, tokenización de series, etc.). Se trata de un modelo fundacional de forecasting de 209 millones de parámetros, según el identificador del modelo base. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

En cuanto a la exportación ONNX, el repositorio contiene grafos por componente y precisión con pesos externos adyacentes. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. Para navegador, se recomienda onnxruntime-web 1.30 o superior con el proveedor WebGPU (`onnxruntime-web/webgpu`, `executionProviders: ["webgpu"]`); la importación estándar de onnxruntime-web mantiene un proveedor WebGPU antiguo en el que las capas de 8 bits (q8f16) no cargan y algunos grafos fp16 producen salidas incorrectas. WASM funciona desde cualquiera de las dos importaciones.

## Capacidades

- Predicción (forecasting) de series temporales, tarea principal del pipeline `time-series-forecasting`.
- Ejecución en múltiples precisiones (fp16 y q8f16) con fidelidad medida por similitud coseno frente al grafo float32 de referencia.
- Despliegue portable vía ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU (onnxruntime-web 1.30+) y WASM.
- Ejecución en GPU con CUDA y en CPU.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Predicción de demanda horaria: el modelo puede generar pronósticos sobre series con frecuencia horaria (como las del conjunto m4-hourly) con un MASE de 0,67, adecuado para planificación de capacidad y stock.
- Forecasting turístico mensual: aplicable a series mensuales de flujos turísticos (conjunto tourism-monthly, MASE 1,35) para presupuestos y planificación estacional.
- Inferencia en navegador sin backend: gracias a WebGPU y WASM, puede integrarse en aplicaciones web que pronostiquen series localmente sin enviar datos a un servidor, usando onnxruntime-web 1.30+.
- Despliegue en CPU en entornos sin GPU: las variantes fp16 y q8f16 están pensadas para ejecutarse también en CPU, con un consumo de memoria de proceso de 463-695 MB en carga ligera, lo que permite ejecutarlas en servidores modestos.
- Integración en pipelines C++/C#: al ser grafos ONNX, pueden cargarse directamente en aplicaciones de escritorio o servicios backend en C++ y C# sin dependencias de Python.
- Procesamiento por lotes de múltiples series: con un throughput de 413-423 series por segundo en una RTX 4070 Ti, es viable para trabajos batch de pronóstico sobre carteras amplias de series.
- Prototipado de aplicaciones de forecasting en el edge: el tamaño reducido de q8f16 (223 MB) facilita su inclusión en dispositivos con memoria limitada.

## Benchmarks y rendimiento

| Precisión | Tamaño | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 420 MB | m4-hourly: 0,67 · tourism-monthly: 1,35 | 413,4 series/s (GPU) | 695 MB |
| q8f16 | 223 MB | m4-hourly: 0,67 · tourism-monthly: 1,35 | 422,8 series/s (GPU) | 463 MB |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella). La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño indicado es el de un programa cargado (decoder fusionado o su par dividido, no ambos). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida es de 695 MB (fp16) y 463 MB (q8f16) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) verificada por el autor con CUDA; no se especifican otras.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en GPUs de consumo como la RTX 4070 Ti, dado el tamaño de 420 MB (fp16) y 223 MB (q8f16).
- CPU: ejecutable en CPU (medido en Intel i7-8700K); WASM también disponible.
- Navegador: WebGPU con onnxruntime-web 1.30+ o WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web.
- Latencia y throughput: 413,4 series/s (fp16) y 422,8 series/s (q8f16) en GPU; latencia no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio modelo base mistralai/Timestral-209M es el punto de comparación natural, pero no se incluyen sus métricas en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-209m-ONNX | 209M | no disponible | MASE 0,67 (m4-hourly), 1,35 (tourism-monthly) | mistral-modified-mit | ONNX, fp16/q8f16 |
| mistralai/Timestral-209M | 209M | no disponible | no disponible | mistral-modified-mit | pesos originales |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual al ser un modelo de forecasting, pero no se documenta el comportamiento ante entradas fuera de distribución.
- Limitaciones de contexto o idioma: no se especifican; el modelo no es de lenguaje, por lo que el concepto de idioma no aplica.
- Restricciones de licencia: licencia mistral-modified-mit; es necesario revisar sus términos para uso comercial antes de desplegar en producción.
- En navegador, la importación estándar de onnxruntime-web no carga las capas de 8 bits (q8f16) y algunos grafos fp16 dan salidas incorrectas; debe usarse onnxruntime-web 1.30+ con el proveedor WebGPU correcto.
- Los grafos float32 de referencia no se publican, por lo que la verificación de fidelidad depende de las mediciones del autor.
- Las métricas de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de ajuste, lo que limita la evaluación de sesgos y robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-209m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia (enlace indicado en la model card): https://huggingface.co/mistralai/Timestral-209M
