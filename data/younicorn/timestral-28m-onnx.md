# Younicorn/timestral-28m-ONNX

## Resumen

Younicorn/timestral-28m-ONNX es una exportación a formato ONNX del modelo fundacional de series temporales mistralai/Timestral-28M, desarrollado por Mistral AI. El modelo original está diseñado para predicción de series temporales (forecasting) y este repositorio proporciona los grafos ONNX listos para ejecución en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, navegador con WebGPU o WASM).

El modelo tiene 28 millones de parámetros y se distribuye en dos precisiones (fp32 y fp16), con tamaños de 112 MB y 56 MB respectivamente. La relevancia de esta exportación radica en que facilita el despliegue multiplataforma del modelo sin necesidad de dependencias de PyTorch, incluyendo ejecución directa en navegador mediante WebGPU o WASM con onnxruntime-web 1.30 o superior.

La licencia es mistral-modified-mit, heredada del modelo base, y el repositorio ocupa 0.4 GB en total. El pipeline declarado es time-series-forecasting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 28 millones (28M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (con pesos externos en ficheros .onnx_data) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de entrenamiento (RLHF, DPO, etc.) en la informacion proporcionada. El modelo base es mistralai/Timestral-28M, un modelo fundacional de series temporales de 28 millones de parametros. Esta exportacion ONNX mantiene la fidelidad funcional del modelo original: los grafos fp32 y fp16 presentan la misma calidad (MASE 0.70 en m4-hourly y MASE 1.36 en tourism-monthly) que la referencia en float32.

La innovacion tecnica destacable de esta exportacion es la disponibilidad de grafos ONNX con pesos externos, compatibles con cualquier programa que use ONNX Runtime, incluyendo ejecucion en navegador mediante WebGPU (con onnxruntime-web 1.30 o posterior) y WASM.

## Capacidades

- Prediccion de series temporales (forecasting) univariadas y multivariadas.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM.
- Inferencia en GPU (CUDA) y CPU.
- Dos precisiones disponibles: fp32 (mayor fidelidad) y fp16 (menor huella de memoria).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes, al tratarse de un modelo especifico de series temporales.

## Casos de uso

- Prediccion de demanda y ventas: el modelo puede generar pronosticos de series temporales mensuales u horarias (como los benchmarks m4-hourly y tourism-monthly) para planificacion de inventario y logistica, con 1016.6 series/s en GPU en fp32.
- Analisis de series financieras: uso en entornos de investigacion para pronosticar indicadores economicos o financieros con un modelo fundacional ligero de 28M de parametros que cabe en cualquier GPU consumer.
- Despliegue en navegador: integracion en aplicaciones web que necesiten pronosticos en cliente sin backend, usando WebGPU (onnxruntime-web 1.30+) o WASM, con grafos fp16 de 56 MB.
- Pronostico de consumo energetico: prediccion de series horarias de demanda electrica en sistemas de gestion energetica, aprovechando la velocidad de inferencia en GPU (687.4 series/s en fp16).
- Monitorizacion de infraestructura: prediccion de metricas de sistemas (latencia, trafico, uso de CPU) para deteccion temprana de anomalias y capacity planning.
- Investigacion en series temporales: uso como baseline o modelo fundacional preentrenado para experimentos de forecasting en entornos academicos, con la ventaja de disponer de grafos ONNX portables.
- Integracion en pipelines C++ o C#: aplicaciones de escritorio o sistemas embebidos que no usan Python pueden cargar los grafos ONNX directamente con ONNX Runtime.

## Benchmarks y rendimiento

Los datos disponibles en la model card son de calidad (MASE) y rendimiento de inferencia, no de benchmarks estandar como MMLU o HumanEval (no aplicables a un modelo de series temporales).

| Precision | Tamano | Calidad (MASE) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 112 MB | m4-hourly: 0.70; tourism-monthly: 1.36 | 1016.6 series/s (GPU) | 327 MB |
| fp16 | 56 MB | m4-hourly: 0.70; tourism-monthly: 1.36 | 687.4 series/s (GPU) | 255 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se mide como similitud coseno respecto al grafo float32 (1 = identico). La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: 327 MB en fp32 y 255 MB en fp16 en carga ligera (medido en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con CUDA; el modelo cabe holgadamente en GPUs consumer como RTX 4070 Ti (12 GB), y por su tamano (112 MB / 56 MB) cabe en practicamente cualquier GPU consumer.
- Cabe en consumer GPU: si, en cualquier GPU moderna; incluso en CPU (Intel i7-8700K medido).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web con WebGPU (1.30+) o WASM para navegador.
- Latencia y throughput: 1016.6 series/s en GPU con fp32; 687.4 series/s en GPU con fp16. No se proporcionan datos de latencia por serie ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MASE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/timestral-28m-ONNX | 28M | no disponible | m4-hourly 0.70; tourism-monthly 1.36 | mistral-modified-mit | ONNX (fp32, fp16) |
| mistralai/Timestral-28M | 28M | no disponible | no disponible en la informacion proporcionada | mistral-modified-mit | Pesos originales (formato no especificado) |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base mistralai/Timestral-28M, del que esta exportacion deriva y cuya licencia hereda. No se dispone de informacion sobre modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de series temporales: no soporta generacion de texto, codigo, vision ni otras tareas de lenguaje.
- La calidad (MASE) se ha medido solo en dos datasets (m4-hourly y tourism-monthly); el rendimiento en otros dominios no esta documentado.
- Los grafos fp16 en navegador con el import plano de onnxruntime-web (proveedor WebGPU antiguo) pueden dar salidas incorrectas; se requiere onnxruntime-web 1.30 o superior con `onnxruntime-web/webgpu`.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia mistral-modified-mit: es necesario revisar los terminos completos en el enlace de la licencia del modelo base antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada (no aplicables en el sentido linguistico habitual).
- El repositorio tiene 87 descargas y 0 likes; es una exportacion reciente (creada el 2026-12-12) con validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-28m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Licencia (referenciada en el modelo base): https://huggingface.co/mistralai/Timestral-28M
