# Younicorn/timestral-28m-ONNX

## Resumen

Timestral-28M-ONNX es una conversion a formato ONNX del modelo fundacional de series temporales mistralai/Timestral-28M, publicada por el usuario Younicorn. El modelo original, desarrollado por Mistral AI, aborda el problema del pronostico (forecasting) de series temporales como tarea generativa, empleando una arquitectura transformer de 28 millones de parametros. Esta version ONNX facilita el despliegue en entornos diversos, desde servidores con GPU hasta navegadores web mediante WebGPU o WASM.

Es relevante ahora porque permite ejecutar un modelo fundacional de forecasting de forma portable con ONNX Runtime, sin depender del stack de PyTorch, y con dos precisiones verificadas (fp32 y fp16) que mantienen la fidelidad respecto al grafo de referencia. El repositorio incluye pesos externos (.onnx_data) y soporta cualquier programa compatible con ONNX Runtime en Python, C++, C# o transformers.js.

La model card reporta metricas de calidad sobre los conjuntos m4-hourly (MASE 0.70) y tourism-monthly (MASE 1.36) para ambas precisiones, lo que permite evaluar su idoneidad antes de integrarlo en un pipeline de prevision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de series temporales, base mistralai/Timestral-28M) |
| Parametros totales | 28 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y fp16 (variantes que perdian calidad o no aportaban se descartaron) |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (.onnx_data); nombres onnx/{component}_{precision}.onnx |

## Arquitectura y entrenamiento

El modelo subyacente, mistralai/Timestral-28M, es un transformer de 28 millones de parametros disenado para forecasting de series temporales, tarea que trata como prediccion generativa. Esta publicacion no aporta detalles adicionales sobre la composicion del dataset de entrenamiento, el numero de tokens de series temporales vistos ni sobre si hubo RLHF o DPO; esa informacion pertenece a la model card del modelo base y no se incluye aqui.

La innovacion concreta de esta variante es la conversion a ONNX con dos precisiones verificadas por fidelidad coseno respecto al grafo float32 (fp16 alcanza fidelidad 1.000). Se descartaron las variantes que perdian calidad o no aportaban ganancia, y se publica el grafo fp32 como referencia. En navegador, la model card advierte que la WebGPU de onnxruntime-web 1.30 o posterior es necesaria para que los grafos fp16 no produzcan salidas incorrectas.

## Capacidades

- Forecasting de series temporales: prediccion de valores futuros en series univariadas y multivariadas segun la tarea del modelo base.
- Ejecucion portable mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Inferencia en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior para WebGPU).
- Dos precisiones operativas: fp32 (112 MB, referencia) y fp16 (56 MB, fidelidad 1.000 al fp32).
- Rendimiento medido: 1016.6 series/s en fp32 (GPU) y 687.4 series/s en fp16 (GPU) sobre una RTX 4070 Ti.
- No dispone de tool calling, capacidades de agente, vision, audio ni multilingues textuales por su naturaleza de modelo de series temporales.

## Casos de uso

- Prevision de demanda minorista: usar el modelo para pronosticar ventas por SKU y tienda, desplegando el grafo ONNX en un servicio Python con ONNX Runtime; su tamano de 56-112 MB permite multiples instancias por GPU.
- Planificacion de capacidad en infraestructura: integrar el forecasting en pipelines de monitorizacion para anticipar picos de carga, aprovechando el rendimiento de mas de 680 series por segundo en fp16.
- Pronostico financiero a corta distancia: ejecutar el modelo en C# o C++ dentro de sistemas existentes sin incorporar PyTorch, reduciendo dependencias en produccion.
- Analitica en el navegador: ofrecer pronosticos locales en una aplicacion web con onnxruntime-web y WebGPU, sin enviar los datos de la serie a un servidor.
- Evaluacion comparativa de modelos de forecasting: usar los grafos fp32 y fp16 como referencia reproducible en entornos ONNX frente a implementaciones PyTorch.
- Investigacion en edge computing: desplegar en dispositivos con recursos limitados usando la variante fp16 (56 MB) y WASM para entornos sin GPU.
- Monitorizacion industrial: predecir valores futuros de sensores en procesos de fabricacion con series de alta frecuencia, aprovechando el throughput medido.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (MASE) | Fidelidad (coseno vs fp32) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp32 | 112 MB | m4-hourly 0.70; tourism-monthly 1.36 | Referencia | 1016.6 series/s | 327 MB |
| fp16 | 56 MB | m4-hourly 0.70; tourism-monthly 1.36 | 1.000 | 687.4 series/s | 255 MB |

Mediciones realizadas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) por no ser tareas aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: 327 MB en fp32 y 255 MB en fp16 con carga ligera (medido sobre RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; la model card solo reporta mediciones en RTX 4070 Ti. No se especifican A100 ni H100.
- Cabe en cualquier GPU consumer con 12 GB o menos; con 255-327 MB de memoria, tambien en GPUs de gama baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ con WebGPU, WASM en CPU.
- Latencia y throughput: 1016.6 series/s en fp32 GPU y 687.4 series/s en fp16 GPU; en CPU con i7-8700K se midieron las precisiones destinadas a CPU, pero la model card no reporta cifras de velocidad concretas para ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Calidad | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-28m-ONNX | 28M | ONNX (fp32, fp16) | mistral-modified-mit | MASE 0.70 (m4-hourly), 1.36 (tourism-monthly) | Hugging Face, 94 descargas |
| mistralai/Timestral-28M | 28M | pesos originales (no disponible el detalle) | mistral-modified-mit | Referencia del modelo base | Hugging Face (modelo base) |

No se dispone de datos sobre otros modelos fundacionales de forecasting comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de series temporales: no procesa texto ni soporta razonamiento linguistico, tool calling ni agentes.
- No se dispone de informacion sobre sesgos de entrenamiento ni sobre el dataset utilizado.
- Riesgo de alucinacion aplicado a series: las predicciones fuera de la distribucion de entrenamiento pueden ser poco fiables; deben validarse frente a datos historicos.
- Longitud de contexto y composicion de series soportadas: no disponibles.
- En navegador, los grafos fp16 pueden generar salidas incorrectas si se usa la WebGPU de onnxruntime-web anterior a 1.30; es necesaria la importacion especifica onnxruntime-web/webgpu.
- Licencia mistral-modified-mit: conviene revisar los terminos del modelo base para uso comercial antes de desplegar en produccion.
- Solo se publican dos precisiones; si se necesita int8 o cuantizaciones menores, no estan disponibles en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/timestral-28m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
