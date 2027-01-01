# Younicorn/timestral-5m-ONNX

## Resumen

Timestral-5m-ONNX es la conversión a formato ONNX de mistralai/Timestral-5M, un modelo fundacional de predicción de series temporales (time-series forecasting) publicado por Mistral AI. El autor de la conversión es el usuario Younicorn, que redistribuye el modelo original en grafos ONNX con pesos externos para su uso directo desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js o el navegador vía WebGPU/WASM).

El modelo resuelve el problema de forecasting zero-shot y few-shot sobre series temporales: dado un histórico de una serie, predice valores futuros sin necesidad de reentrenamiento específico por serie. Con 5 millones de parámetros, está pensado para inferencia ligera en CPU, GPU consumer o incluso en el navegador, lo que lo hace relevante para aplicaciones de forecasting en tiempo real con requisitos de recursos muy bajos.

Esta conversión publica dos precisiones (`fp32` y `bf16`) en un único repositorio, con pesos externos (`*.onnx_data`), y permite ejecutar el modelo en WebGPU o WASM mediante `onnxruntime-web` 1.30 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (time-series foundation model, base mistralai/Timestral-5M) |
| Parametros totales | 5 millones (5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | no aplica (modelo de series temporales; idiomas no disponibles) |
| Licencia | mistral-modified-mit (license: other) |
| Formato de pesos | ONNX con pesos externos (`onnx/{component}_{precision}.onnx` + `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base, mistralai/Timestral-5M, es un modelo fundacional de series temporales desarrollado por Mistral AI. La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, tokenización de series o composición del dataset de entrenamiento); únicamente se confirma que se trata de un modelo de 5 millones de parámetros orientado a forecasting. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF/DPO (habitualmente no aplicables a este tipo de modelos).

La contribución de esta ficha (Younicorn/timestral-5m-ONNX) es exclusivamente la conversión y exportación a ONNX. El repositorio contiene dos precisiones: `fp32` (pesos y cómputo en float32, grafo de referencia) y `bf16` (pesos y cómputo en bfloat16, solo CUDA). Se eliminan las variantes que perdían calidad o no aportaban ventajas, y se publica también el grafo float32 como referencia de fidelidad. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Predicción de series temporales (forecasting) de forma directa, sin reentrenamiento por serie.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU (`executionProviders: ["webgpu"]`, onnxruntime-web ≥ 1.30) y WASM.
- Dos precisiones disponibles (fp32 y bf16) con pesos externos para reducir el tamaño de carga.
- No se documentan capacidades de generación de texto, código, visión, tool calling ni agentes: el pipeline declarado es exclusivamente `time-series-forecasting`.
- No se documentan capacidades multilingües (no aplican a este tipo de modelo).

## Casos de uso

- Forecast de demanda en retail y e-commerce: usar el modelo para predecir ventas futuras a partir del histórico de cada producto o tienda, con inferencia en CPU o GPU consumer gracias a sus 5M de parámetros.
- Predicción de carga eléctrica y consumo energético: ejecutar forecasting sobre series de consumo horarias o diarias en pipelines de monitorización, aprovechando la baja latencia del modelo.
- Forecasting financiero de alta frecuencia en el navegador: desplegar el grafo ONNX con WebGPU/WASM para ofrecer predicciones locales sin enviar datos a servidor.
- Detección temprana de anomalías en series de sensores (IoT): combinar la predicción del modelo con umbrales sobre el error para señalizar desviaciones en telemetría industrial.
- Planificación de capacidad en infraestructura cloud: predecir uso de CPU, memoria o tráfico a partir de métricas históricas para escalado predictivo en pipelines de CI/CD y observabilidad.
- Predicción de afluencia y series operativas (turismo, transporte): el modelo reporta MASE sobre datasets estándar como tourism-monthly y m4-hourly, lo que permite evaluar su idoneidad antes de integrarlo en producción.
- Integración en aplicaciones de escritorio o móviles con ONNX Runtime (C++, C#): forecasting embebido sin dependencias de Python.

## Benchmarks y rendimiento

Datos de calidad y velocidad medidos por el autor de la conversión sobre un NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (MASE) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 21 MB | GPU, CPU, WebGPU, WASM | m4-hourly: 0.78 · tourism-monthly: 1.44 | referencia | 1099.9 series/s (GPU) | 213 MB |
| bf16 | 11 MB | CUDA | m4-hourly: 0.79 · tourism-monthly: 1.45 | 1.000 | 908.4 series/s | 209 MB |

Menor MASE es mejor. La fidelidad se calcula como similitud coseno frente al grafo float32 (1 = idéntico). La memoria indicada corresponde al proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Las celdas vacías de velocidad o memoria no se midieron en las condiciones de esa precisión.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de forecasting de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la memoria total del proceso medida es de 213 MB (fp32) y 209 MB (bf16), lo que sugiere requisitos muy bajos.
- GPU recomendadas: ninguna específica documentada; las mediciones se realizaron sobre una NVIDIA RTX 4070 Ti (12 GB). La precisión bf16 requiere CUDA.
- Cabe en GPU consumer: sí; el modelo ocupa decenas de MB de pesos (21 MB en fp32, 11 MB en bf16) y ~210 MB de memoria de proceso en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ con WebGPU o WASM.
- Latencia y throughput: ~1099.9 series/s en fp32 sobre GPU (RTX 4070 Ti) y ~908.4 series/s en bf16; no se reportan latencias por serie individuales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia directa es el modelo base mistralai/Timestral-5M, del que esta ficha es una conversión a ONNX.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/timestral-5m-ONNX | 5M | no disponible | mistral-modified-mit | Hugging Face (ONNX) |
| mistralai/Timestral-5M (base) | 5M | no disponible | mistral-modified-mit | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada; al ser un modelo de forecasting, depende fuertemente de la distribución de las series vistas en entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero el modelo puede producir predicciones erróneas si la serie de entrada se aleja de las distribuciones de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto (ventana de entrada) no está documentada; los idiomas no aplican.
- Restricciones de licencia: la licencia es `mistral-modified-mit` (etiquetada como `other` en el repositorio). Es necesario revisar los términos exactos antes de uso comercial, ya que se trata de una variante modificada de MIT.
- Caveat de producción: la precisión `bf16` requiere CUDA; en CPU o navegador solo está garantizada la precisión `fp32`. La memoria indicada asume carga ligera y pool de memoria por defecto; en producción con lotes grandes hay que dimensionar en consecuencia.
- En navegador, WebGPU requiere `onnxruntime-web` 1.30 o superior y crear la sesión con `executionProviders: ["webgpu"]`; WASM funciona desde cualquiera de las dos importaciones.
- El repositorio no ha recibido valoraciones (0 likes) y tiene 90 descargas; la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-5m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia: https://huggingface.co/mistralai/Timestral-5M
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
