# Younicorn/timestral-28m-ONNX

## Resumen

`Younicorn/timestral-28m-ONNX` es una conversión a formato ONNX del modelo base `mistralai/Timestral-28M`, publicada por el usuario Younicorn. Se trata de un modelo de 28 millones de parámetros orientado a series temporales (forecasting), no a generación de texto conversacional, tal como evidencian las métricas MASE reportadas para los conjuntos m4-hourly y tourism-monthly. El repositorio empaqueta grafos ONNX en dos precisiones (fp16 y fp32) con pesos externos, listos para cargarse desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js).

El interés de esta publicación reside en la portabilidad: al estar en ONNX, el modelo puede ejecutarse en GPU, CPU, WebGPU y WASM sin depender del stack de PyTorch. El tamaño del repositorio es de 0,3 GB y la conversión fue creada en diciembre de 2026. Es una pieza de infraestructura más que un modelo nuevo: no añade entrenamiento ni capacidades respecto al original de Mistral AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Mistral AI para series temporales; no se detalla en la información proporcionada) |
| Parámetros totales | 28 millones (según el nombre del modelo) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp32 (grafos ONNX con pesos externos `*.onnx_data`) |
| Idiomas soportados | no disponible (el modelo base está orientado a series temporales, no a texto) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` + `*.onnx_data`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base `mistralai/Timestral-28M` en la documentación disponible. El nombre y las métricas reportadas (MASE en m4-hourly y tourism-monthly) indican que se trata de un modelo especializado en predicción de series temporales, no en generación de lenguaje. El repositorio de Younicorn no incluye detalles de entrenamiento, composición del dataset ni técnicas de ajuste (RLHF, DPO, etc.), ya que es una conversión de formato, no un modelo entrenado desde cero.

La conversión mantiene dos precisiones: `fp16` (56 MB, pesos y cómputo en float16) y `fp32` (112 MB, pesos y cómputo en float32). El grafo fp32 actúa como referencia de fidelidad; según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. El grafo se distribuye como decoder fusionado o como par dividido, no ambos simultáneamente.

## Capacidades

- Predicción de series temporales (forecasting) en conjuntos como m4-hourly y tourism-monthly, con métricas MASE reportadas.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de precisión fp16 y fp32 según el hardware disponible.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el modelo base está orientado a series temporales.

## Casos de uso

- Predicción de demanda horaria: el modelo puede cargarse en ONNX Runtime y aplicarse a series con frecuencia horaria (como m4-hourly) para estimar valores futuros, integrándose en pipelines de planificación de capacidad.
- Forecasting turístico mensual: adecuado para series mensuales de afluencia (como tourism-monthly), útil en planificación de recursos en sectores estacionales.
- Inferencia en el navegador: gracias al soporte WebGPU y WASM, puede ejecutarse en cliente para previsiones ligeras sin backend, por ejemplo en paneles de visualización de series.
- Despliegue en CPU sin GPU: la precisión fp16 y fp32 con ONNX Runtime permite ejecutar el modelo en servidores sin acelerador, con un consumo de memoria medido de 255 MB (fp16) y 327 MB (fp32) en carga ligera.
- Integración en aplicaciones .NET o C++: el formato ONNX permite incrustar el modelo en aplicaciones de escritorio o servicios nativos mediante ONNX Runtime sin dependencias de Python.
- Prototipado rápido de forecasting: el reducido tamaño (56-112 MB por grafo) facilita experimentar con distintas series y comparar precisiones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 56 MB | m4-hourly: 0.70 · tourism-monthly: 1.36 | 656,7 series/s (GPU) | 255 MB |
| fp32 | 112 MB | m4-hourly: 0.70 · tourism-monthly: 1.36 | 845,0 series/s (GPU) | 327 MB |

La fidelidad se mide como similitud coseno frente al grafo fp32 sobre entradas reales (1 = idéntico). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida en carga ligera es de 255 MB (fp16) y 327 MB (fp32), muy por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- Cabe en cualquier GPU consumer, e incluso en CPU (medido en Intel i7-8700K) y en navegador vía WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Throughput estimado: 656,7 series/s en fp16 y 845,0 series/s en fp32 sobre GPU (RTX 4070 Ti). La latencia individual no se reporta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-28m-ONNX | 28 M | no disponible | mistral-modified-mit | ONNX (fp16, fp32) | Hugging Face (40 descargas, 0 likes) |
| mistralai/Timestral-28M | 28 M | no disponible | mistral-modified-mit | no disponible | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables de forecasting en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está orientado a series temporales; no debe usarse para generación de texto, razonamiento ni tareas conversacionales.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, pero al no ser un modelo de lenguaje estas categorías no aplican directamente.
- La licencia `mistral-modified-mit` es una licencia modificada de MIT; conviene revisar los términos exactos en el enlace de licencia antes de uso comercial.
- La model card advierte de que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas; no existen otras precisiones (por ejemplo, int8) en el repositorio.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- El repositorio tiene muy baja adopción (40 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- No se proporcionan datos sobre longitud de contexto, idiomas ni arquitectura interna del modelo base.

## Enlaces

- Hugging Face (repositorio ONNX): https://huggingface.co/Younicorn/timestral-28m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Licencia: https://huggingface.co/mistralai/Timestral-28M
