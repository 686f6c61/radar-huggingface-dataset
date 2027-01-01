# Younicorn/timestral-209m-ONNX

## Resumen

Timestral-209M ONNX es una conversión a formato ONNX del modelo fundacional de series temporales mistralai/Timestral-209M, publicada por el usuario Younicorn. El repositorio agrupa grafos ONNX en varias precisiones (`fp16` y `q8f16`) con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar el modelo directamente sin dependencias del ecosistema de PyTorch.

El modelo resuelve el problema de predicción de series temporales (pipeline `time-series-forecasting`) y está pensado como modelo fundacional: se aplica a conjuntos como M4 hourly o Tourism monthly sin entrenamiento específico por tarea. Su relevancia ahora es práctica: las cuantizaciones publicadas reducen el tamaño a 223 MB (`q8f16`) y 420 MB (`fp16`) con una fidelidad de 1.000 respecto al grafo float32 de referencia, lo que permite ejecutarlo en GPU de consumo e incluso en navegador mediante WebGPU o WASM.

El repositorio ocupa 2,2 GB en total y acumula 115 descargas y 0 likes en el momento de la consulta. La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Timestral-209M) |
| Parámetros totales | 209 millones (según el identificador del modelo base) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (pesos y cómputo float16), q8f16 (pesos de 8 bits, cómputo float16) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | mistral-modified-mit (licencia de mistralai/Timestral-209M) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), nomenclatura `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de bloque, mecanismo de atención, codificación de series o tokenización temporal), ni sobre el volumen de datos, la composición del conjunto de entrenamiento o el uso de técnicas de ajuste como RLHF o DPO. La model card solo identifica el pipeline como `time-series-forecasting` y etiqueta el modelo como `foundation-model` y `time-series`.

La innovación técnica documentada en este repositorio es la conversión y cuantización a ONNX. Se publican dos precisiones: `fp16` (float16 en pesos y cómputo) y `q8f16` (pesos de 8 bits con cómputo float16). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan; los grafos float32 usados como referencia no se publican. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales, con valor 1,000 para ambas precisiones publicadas. En navegador, WebGPU requiere onnxruntime-web 1.30 o posterior: la importación simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; WASM funciona desde cualquiera de las dos importaciones.

## Capacidades

- Predicción de series temporales (forecasting) como tarea principal, con evaluación declarada en M4 hourly y Tourism monthly.
- Modelo fundacional: uso cero-shot sobre conjuntos de series temporales sin ajuste específico por tarea.
- Ejecución multiplataforma vía ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU (onnxruntime-web ≥ 1.30) y WASM.
- Procesamiento por lotes de múltiples series (el rendimiento se expresa en series por segundo).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Previsión de demanda en retail: aplicar el modelo directamente a series horarias o mensuales de ventas por tienda y producto para estimar demanda futura por lotes, aprovechando la naturaleza fundacional del modelo sin entrenamiento por serie.
- Planificación de capacidad en infraestructuras: predecir carga de servidores, consumo eléctrico o tráfico de red a partir de históricos, ejecutando el grafo `q8f16` en GPU de consumo o CPU.
- Previsión financiera y de tesorería: generar proyecciones a corto plazo de flujos o magnitudes presupuestarias mensuales, con la licencia mistral-modified-mit como marco de uso.
- Análisis en el navegador sin backend: integrar el modelo en una aplicación web con onnxruntime-web (WASM o WebGPU ≥ 1.30) para que el usuario cargue una serie y obtenga la previsión en local, sin enviar datos a un servidor.
- Sistemas embebidos o edge con ONNX Runtime C++/C#: desplegar la cuantización `q8f16` (223 MB, 463 MB de memoria en carga ligera) en dispositivos con recursos limitados para previsión en tiempo real de sensores industriales.
- Evaluación comparativa de pipelines de forecasting: usar los resultados declarados (MASE 0,67 en M4 hourly y 1,35 en Tourism monthly) como línea base contra modelos estadísticos o neuronales propios, con la fidelidad 1,000 respecto al float32 como garantía de que la cuantización no degrada la salida.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones orientadas a CPU). La fidelidad es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico); en MASE, menor es mejor.

| Precisión | Tamaño | Ejecutable en | Calidad (MASE) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 420 MB | GPU, CPU, WebGPU, WASM | M4 hourly: 0,67 · Tourism monthly: 1,35 | 1,000 | 413,4 series/s (GPU) | 695 MB |
| q8f16 | 223 MB | GPU, CPU, WebGPU, WASM | M4 hourly: 0,67 · Tourism monthly: 1,35 | 1,000 | 422,8 series/s (GPU) | 463 MB |

No se han publicado más resultados de benchmarks en la información disponible. El autor advierte que la memoria indicada corresponde a un proceso con carga ligera: lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Las celdas de velocidad o memoria vacías en la model card original no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: 463 MB de memoria de proceso con `q8f16` y 695 MB con `fp16` en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida por el autor; al ser un modelo de 209 millones de parámetros, cabe con holgura en cualquier GPU de consumo moderna (RTX 3060 en adelante o equivalente) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, con tamaños de 223 MB (`q8f16`) y 420 MB (`fp16`) entra en GPUs de 4 GB o menos en carga ligera.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o posterior para WebGPU y WASM en navegador.
- Latencia y throughput estimados: 422,8 series/s con `q8f16` y 413,4 series/s con `fp16` en GPU (RTX 4070 Ti, ONNX Runtime 1.29, CUDA).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de otros modelos de forecasting en la información proporcionada, por lo que no se puede construir una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Younicorn/timestral-209m-ONNX | 209 M (según modelo base) | no disponible | mistral-modified-mit | ONNX en Hugging Face | MASE 0,67 (M4 hourly), 1,35 (Tourism monthly), según la model card |
| mistralai/Timestral-209M | 209 M | no disponible | mistral-modified-mit | Hugging Face | no disponible en la información manejada |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los grafos float32 de referencia no se publican, de modo que la fidelidad de 1,000 solo puede comprobarse indirectamente a través de las métricas declaradas por el autor.
- Los valores de calidad y velocidad proceden de mediciones del autor en un único entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); no hay validación independiente.
- El rendimiento en CPU y en WASM no está cuantificado en la model card (celdas vacías), por lo que el throughput en estos entornos es desconocido.
- En navegador, con la importación `onnxruntime-web` sin `/webgpu`, las capas `q8f16` no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario onnxruntime-web 1.30 o posterior con el proveedor WebGPU nuevo.
- La memoria indicada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime pueden aumentar sustancialmente el consumo.
- La licencia mistral-modified-mit es distinta de MIT estándar: antes de uso comercial conviene revisar los términos en el enlace de licencia del modelo base.
- No se documentan los sesgos del modelo ni su comportamiento fuera de los conjuntos evaluados (M4 hourly, Tourism monthly); no hay datos sobre idiomas porque el modelo no opera sobre texto.
- El repositorio no detalla la arquitectura interna ni el entrenamiento, lo que limita el análisis de riesgos de generalización a dominios distintos de los evaluados.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/timestral-209m-ONNX
- Modelo base y licencia: https://huggingface.co/mistralai/Timestral-209M
