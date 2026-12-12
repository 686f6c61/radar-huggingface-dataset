# Younicorn/timestral-28m-ONNX

## Resumen

timestral-28m-ONNX es una conversión a formato ONNX del modelo mistralai/Timestral-28M, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución de grafos ONNX con los pesos del modelo base en varias precisiones (fp16, int16, q4 y q8f16), pensada para que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, transformers.js o entornos web.

La relevancia de esta publicación es eminentemente práctica: empaqueta todas las precisiones en un único repositorio con una nomenclatura uniforme (`onnx/{component}_{precision}.onnx` con pesos externos en ficheros `.onnx_data`) y ofrece mediciones de velocidad, VRAM y calidad sobre una NVIDIA RTX 4070 Ti con ONNX Runtime 1.29. Esto facilita el despliegue en CPU, GPU, WebGPU y NPU sin necesidad de convertir el modelo uno mismo.

El modelo base, Timestral-28M, es un modelo de 28 millones de parámetros de Mistral AI. Según las métricas incluidas en la model card, las tareas evaluadas son de previsión de series temporales (MASE sobre m4-hourly y tourism-monthly), lo que sugiere que el modelo base está orientado a forecasting más que a generación de texto general. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni idiomas en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Timestral-28M) |
| Parametros totales | 28M (según nombre del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4 (4-bit weights, float32 compute), q8f16 (8-bit weights, float16 compute) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el nombre y las métricas de evaluación (MASE sobre m4-hourly y tourism-monthly) cabe inferir un uso orientado a previsión de series temporales, pero no se detalla si emplea transformer, SSM u otra familia. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de este repositorio es la conversión y cuantización a ONNX. Se publican cuatro precisiones que mantienen la calidad del float32 de referencia (MASE 0.70 en m4-hourly y 1.36 en tourism-monthly, idénticos en las cuatro variantes), con tamaños que van de 15 MB (q4) a 56 MB (fp16). Los grafos float32 de referencia no se publican. Las variantes que perdían calidad fueron descartadas, según indica el autor.

## Capacidades

- Previsión de series temporales: las métricas publicadas (MASE en m4-hourly y tourism-monthly) apuntan a forecasting como tarea principal.
- Inferencia multiplataforma: los grafos ONNX se cargan desde Python, C++, C#, transformers.js y entornos WebGPU/wasm.
- Despliegue en CPU, GPU, WebGPU y NPU según la precisión elegida (q4 en CPU/CUDA, fp16 en GPU/WebGPU, int16 en NPU, q8f16 en GPU/wasm).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Previsión de demanda horaria: usar la variante q4 o fp16 para generar pronósticos sobre series tipo m4-hourly con MASE 0.70, integrándola en un servicio de planificación.
- Previsión de series turísticas mensuales: aplicar el modelo sobre datos tipo tourism-monthly (MASE 1.36) para estimar ocupación o flujos estacionales.
- Despliegue en navegador: cargar la variante fp16 o q8f16 vía WebGPU/transformers.js para ofrecer previsiones en cliente sin backend.
- Inferencia en NPU: emplear la variante int16 (A16W8) en dispositivos con acelerador neuronal para bajo consumo.
- Servicios de bajo coste en CPU: usar q4 (15 MB) en contenedores sin GPU para predicción por lotes a unos 900 items/s.
- Integración en pipelines C++/C#: cargar los grafos directamente con ONNX Runtime en aplicaciones de escritorio o sistemas embebidos.
- Prototipado rápido: al publicarse todas las precisiones en un solo repositorio, permite comparar latencia y VRAM sin reconvertir el modelo.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (CUDA salvo precisiones solo-CPU):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 56 MB | GPU, WebGPU | m4-hourly MASE 0.70 · tourism-monthly MASE 1.36 | 918,2 items/s | 393 MB |
| int16 | 29 MB | NPU | m4-hourly MASE 0.70 · tourism-monthly MASE 1.36 | 968,1 items/s | 393 MB |
| q4 | 15 MB | CPU, CUDA | m4-hourly MASE 0.70 · tourism-monthly MASE 1.36 | 906,2 items/s | 393 MB |
| q8f16 | 30 MB | GPU, wasm | m4-hourly MASE 0.70 · tourism-monthly MASE 1.36 | 939,1 items/s | 393 MB |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 393 MB en las cuatro precisiones según las mediciones del autor (RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, q4 y q8f16; WebGPU para fp16; NPU para int16.
- Cabe holgadamente en GPU de consumo: el modelo completo ocupa entre 15 MB y 56 MB en disco.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y NPU.
- Throughput medido: entre 906,2 y 968,1 items/s según precisión; la variante int16 es la más rápida en las pruebas del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (forecasting de 28M de parámetros en ONNX) con datos de parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni comportamiento fuera de las tareas de forecasting evaluadas.
- No se especifican idiomas soportados ni longitud de contexto; no debe asumirse capacidad multilingüe ni conversacional.
- La licencia mistral-modified-mit puede imponer restricciones adicionales al uso comercial; debe revisarse el enlace de licencia del modelo base antes de desplegar en producción.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad directamente desde el repositorio.
- Las mediciones de velocidad y VRAM proceden de un único hardware (RTX 4070 Ti) y una única versión de ONNX Runtime (1.29); el rendimiento en otros entornos puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Es una conversión de terceros, no una publicación oficial de Mistral AI; la calidad del empaquetado ONNX no está avalada por el autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-28m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Licencia (referenciada en la model card): https://huggingface.co/mistralai/Timestral-28M
