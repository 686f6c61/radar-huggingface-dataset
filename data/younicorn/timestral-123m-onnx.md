# Younicorn/timestral-123m-ONNX

## Resumen

Younicorn/timestral-123m-ONNX es una conversion a ONNX del modelo de series temporales mistralai/Timestral-123M, un modelo fundacional de 123 millones de parametros desarrollado por Mistral AI para prediccion de series temporales (forecasting). El repositorio empaqueta los grafos ONNX en tres precisiones distintas (fp16, yd-q8mbf16 y q8f16) junto con sus pesos externos, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

El valor principal de esta publicacion es la portabilidad y el peso reducido: la precision q8f16 ocupa 131 MB frente a los 246 MB de fp16, con una fidelidad de 1.000 respecto al grafo float32 de referencia y metricas MASE identicas o casi identicas (0,66-0,67 en m4-hourly, 1,33 en tourism-monthly). Ademas, permite ejecucion en navegador mediante WebGPU (con onnxruntime-web 1.30 o superior) y WASM, lo que abre la puerta a forecasting en cliente.

La relevancia actual radica en que Mistral AI entra en el dominio de series temporales con un modelo basado en arquitectura tipo transformer, y esta version ONNX cuantizada facilita su despliegue en entornos de produccion ligeros, edge computing y aplicaciones web sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: mistralai/Timestral-123M) |
| Parametros totales | 123 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mbf16 (Youni Dynamic, 8,4 bits de media), q8f16 (pesos 8-bit, computo float16) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (.onnx_data); repo de 1,1 GB |

Tabla de precisiones publicada por el autor:

| Precision | Tamano | Ejecucion | Calidad (MASE) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 246 MB | GPU, CPU, WebGPU, WASM | m4-hourly 0,66 · tourism-monthly 1,33 | 1,000 | 389,4 series/s (GPU) | 625 MB |
| yd-q8mbf16 | 137 MB | CUDA | m4-hourly 0,67 · tourism-monthly 1,33 | 1,000 | 509,4 series/s | 443 MB |
| q8f16 | 131 MB | GPU, CPU, WASM | m4-hourly 0,66 · tourism-monthly 1,33 | 1,000 | 369,6 series/s (GPU) | 439 MB |

## Arquitectura y entrenamiento

El modelo subyacente, mistralai/Timestral-123M, es un modelo fundacional para series temporales con 123 millones de parametros, segun se desprende del identificador y del pipeline declarado (`time-series-forecasting`). La model card de esta conversion ONNX no detalla la arquitectura interna ni la composicion del dataset de entrenamiento; unicamente indica que los grafos derivan del checkpoints de Mistral AI y que el grafo float32 original actuo como referencia para construir las precisiones publicadas.

La innovacion tecnica de esta publicacion reside en la cuantizacion: la variante `yd-q8mbf16` (Youni Dynamic) emplea 8,4 bits de media con computo en bfloat16 y alcanza 509,4 series/s en GPU, la mas rapida de las tres, mientras que `q8f16` mantiene el MASE de fp16 con un 47 % menos de tamano. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, RLHF/DPO ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de series temporales (forecasting) univariadas y multivariadas segun el pipeline declarado.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30+) y WASM.
- Cuantizacion dinamica de 8 bits con fidelidad total respecto al modelo float32 de referencia.
- Soporte de precaucion: la model card advierte que la importacion simple `onnxruntime-web` emplea un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu`.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes, al tratarse de un modelo de series temporales.

## Casos de uso

- Prediccion de demanda en retail y logistica: cargar el grafo q8f16 (131 MB) en una CPU o GPU modesta para generar pronosticos horarios o mensuales con MASE de 0,66 en m4-hourly; adecuado por su bajo coste de memoria (439 MB).
- Forecasting en aplicaciones web en cliente: integrar onnxruntime-web con WebGPU para predecir series dentro del navegador sin enviar datos a un servidor, usando fp16 o q8f16 segun el soporte del dispositivo.
- Analisis de series financieras o de consumo energetico en batch: la variante yd-q8mbf16 alcanza 509,4 series/s en una RTX 4070 Ti, lo que permite procesar miles de series en minutos.
- Sistemas embebidos o edge con WASM: q8f16 y fp16 se ejecutan en CPU via WASM, habilitando forecasting local en dispositivos sin GPU.
- Backends en C# o C++ dentro de pipelines empresariales (por ejemplo, previsiones de inventario en un ERP) sin dependencia de Python ni PyTorch.
- Evaluacion comparativa de estrategias de cuantizacion en produccion: el repositorio incluye tres precisiones con metricas de fidelidad, velocidad y memoria medidos en el mismo hardware (RTX 4070 Ti + i7-8700K, ONNX Runtime 1.29), util para decidir el compromiso tamano/velocidad.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, ONNX Runtime 1.29:

| Precision | m4-hourly (MASE) | tourism-monthly (MASE) | Fidelidad a float32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp16 | 0,66 | 1,33 | 1,000 | 389,4 series/s | 625 MB |
| yd-q8mbf16 | 0,67 | 1,33 | 1,000 | 509,4 series/s | 443 MB |
| q8f16 | 0,66 | 1,33 | 1,000 | 369,6 series/s | 439 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo de series temporales.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 439 MB (q8f16), 443 MB (yd-q8mbf16), 625 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para yd-q8mbf16; GPU con soporte fp16 para fp16 y q8f16. El autor midio en una RTX 4070 Ti (12 GB).
- Cabe en cualquier GPU consumer: el consumo inferior a 650 MB permite ejecucion en GPU de gama baja, iGPU y CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en servidor, escritorio y navegador (WebGPU en onnxruntime-web 1.30+, WASM). No aplican vLLM, llama.cpp ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 369,6 series/s (q8f16, GPU), 389,4 series/s (fp16, GPU) y 509,4 series/s (yd-q8mbf16, CUDA) segun mediciones del autor; no se reportan cifras de CPU ni de navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MASE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-123m-ONNX (q8f16) | 123 M | no disponible | m4-hourly 0,66 · tourism 1,33 | mistral-modified-mit | ONNX (este repo) |
| mistralai/Timestral-123M (original) | 123 M | no disponible | no disponible | mistral-modified-mit | Checkpoint de Mistral AI |
| Younicorn/timestral-123m-ONNX (yd-q8mbf16) | 123 M | no disponible | m4-hourly 0,67 · tourism 1,33 | mistral-modified-mit | ONNX, solo CUDA |

No hay en la informacion disponible otros modelos comparables de la misma categoria; las tres variantes del propio repositorio constituyen la comparativa directa entre precisiones.

## Limitaciones y advertencias

- Sesgos: no disponible (la model card no describe sesgos del modelo de series temporales).
- Riesgo de alucinacion: en el sentido de predicciones fuera de rango; no hay evaluacion publicada al respecto en la model card.
- Limitaciones de idioma: no aplica, pero no se documentan capacidades multilingues ni de texto.
- Restriccion de licencia: mistral-modified-mit; verificar los terminos del modelo base mistralai/Timestral-123M antes de uso comercial.
- WebGPU: usar obligatoriamente `onnxruntime-web/webgpu` 1.30 o superior; la importacion estandar puede dar salidas incorrectas con grafos fp16.
- No se publica el grafo float32 de referencia; solo las variantes cuantizadas fp16, yd-q8mbf16 y q8f16.
- El modelo original no documenta longitud de contexto, datos de entrenamiento ni benchmarks en esta informacion.
- yd-q8mbf16 requiere CUDA; en CPU o navegador usar fp16 o q8f16.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/timestral-123m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Licencia (enlace del modelo base): https://huggingface.co/mistralai/Timestral-123M
