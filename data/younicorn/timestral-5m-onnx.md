# Younicorn/timestral-5m-ONNX

## Resumen

Timestral-5M-ONNX es la exportación a formato ONNX del modelo fundacional de series temporales mistralai/Timestral-5M, publicada por el usuario Younicorn. Se trata de un modelo especializado en forecasting (predicción de series temporales) con 5 millones de parámetros, distribuido en dos precisiones (fp32 y bf16) dentro de un mismo repositorio, con pesos externos en ficheros `*.onnx_data`.

La relevancia de esta conversión radica en que permite ejecutar el modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) y, en particular, en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o superior. Al ser un modelo de solo 5M de parámetros con grafos de 11-21 MB, es adecuado para entornos con recursos muy limitados, incluyendo inferencia en cliente.

El modelo base es mistralai/Timestral-5M y hereda su licencia mistral-modified-mit. La model card reporta métricas de calidad (MASE) y rendimiento (series/s) medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 5 millones (segun el nombre del modelo base, Timestral-5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit (licencia de mistralai/Timestral-5M) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mistralai/Timestral-5M. Se sabe que es un modelo fundacional de series temporales con 5 millones de parametros, orientado a forecasting, y que la exportacion ONNX mantiene dos precisiones: fp32 (float32 weights and compute) y bf16 (bfloat16 weights and compute). El grafo fp32 se publica como referencia a partir del cual se construyen las demas variantes.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta exportacion no los incluye y no se ha proporcionado la del modelo base. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Prediccion de series temporales (time-series forecasting), tarea principal del pipeline `time-series-forecasting`.
- Ejecucion en multiples runtimes via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante WebGPU (importando `onnxruntime-web/webgpu` 1.30 o superior y creando la sesion con `executionProviders: ["webgpu"]`) y WASM.
- Inferencia en GPU con CUDA y en CPU para las precisiones disenadas para ello.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes, al tratarse de un modelo de series temporales.

## Casos de uso

- Prediccion de demanda horaria: el modelo puede generar forecasts sobre series con frecuencia horaria; la model card reporta MASE 0.78 (fp32) y 0.79 (bf16) en m4-hourly, lo que lo hace adecuado para planificacion de capacidad y aprovisionamiento.
- Prediccion de series mensuales de turismo: con MASE 1.44 (fp32) y 1.45 (bf16) en tourism-monthly, puede integrarse en cuadros de mando de demanda turistica o estacional.
- Inferencia en navegador sin servidor: al soportar WebGPU y WASM con onnxruntime-web 1.30+, permite ejecutar forecasting en cliente para aplicaciones web que no quieran enviar datos sensibles a un backend.
- Despliegue en dispositivos de borde: con grafos de 11-21 MB y un consumo de memoria de proceso de ~209-213 MB en carga ligera, es viable en equipos con poca RAM o en entornos embebidos con ONNX Runtime.
- Procesamiento por lotes de muchas series: el rendimiento medido de 1099.9 series/s en GPU (fp32) y 908.4 series/s (bf16) en una RTX 4070 Ti lo hace apto para pipelines que deben predecir miles de series en poco tiempo.
- Integracion en aplicaciones .NET o C++: al ser ONNX, puede cargarse directamente desde C# o C++ sin dependencias de Python, facilitando su inclusion en sistemas empresariales existentes.
- Prototipado rapido en Python: cualquier programa de ONNX Runtime en Python puede cargar los grafos directamente, lo que simplifica la evaluacion y la comparacion con otros modelos de forecasting.

## Benchmarks y rendimiento

Datos reportados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 21 MB | GPU, CPU, WebGPU, WASM | m4-hourly: 0.78; tourism-monthly: 1.44 | 1099.9 series/s (GPU) | 213 MB |
| bf16 | 11 MB | CUDA | m4-hourly: 0.79; tourism-monthly: 1.45 | 908.4 series/s | 209 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Para MASE, menor es mejor. La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta VRAM especifica; la memoria de proceso medida es de 213 MB (fp32) y 209 MB (bf16) en carga ligera.
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano de 11-21 MB y ~210 MB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ con WebGPU o WASM para navegador, y ejecucion en CPU para las precisiones disenadas para ello.
- Latencia y throughput estimados: 1099.9 series/s en GPU para fp32 y 908.4 series/s para bf16 (RTX 4070 Ti, ONNX Runtime 1.29).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La unica referencia directa es el modelo base mistralai/Timestral-5M, del que esta exportacion es una conversion a ONNX:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-5m-ONNX | 5M | no disponible | MASE 0.78-0.79 (m4-hourly), 1.44-1.45 (tourism-monthly) | mistral-modified-mit | ONNX (fp32, bf16) |
| mistralai/Timestral-5M | 5M | no disponible | no disponible en la informacion proporcionada | mistral-modified-mit | formato original (no especificado) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero los forecasts pueden ser inexactos fuera de la distribucion de entrenamiento; la model card no detalla dominios de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas; al ser un modelo de series temporales, el concepto de idioma no aplica.
- Restricciones de licencia: la licencia es mistral-modified-mit, heredada de mistralai/Timestral-5M; deben revisarse sus terminos concretos antes de uso comercial, ya que es una licencia modificada y no MIT estandar.
- La precision bf16 solo se ha validado en CUDA segun la tabla de la model card; para CPU, WebGPU o WASM debe usarse fp32.
- En navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior.
- Las variantes que perdian calidad o no aportaban se eliminaron; no hay cuantizaciones mas agresivas (int8, int4) disponibles.
- El repositorio indica un tamano de 0.0 GB en los metadatos de Hugging Face, lo que puede no reflejar el tamano real de los ficheros de pesos externos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-5m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia (enlace indicado en la model card): https://huggingface.co/mistralai/Timestral-5M
