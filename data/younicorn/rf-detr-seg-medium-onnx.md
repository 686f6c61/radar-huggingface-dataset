# Younicorn/rf-detr-seg-medium-ONNX

## Resumen

RF-DETR-Seg-Medium-ONNX es la conversión a formato ONNX del modelo Roboflow/rf-detr-seg-medium, un detector y segmentador de objetos desarrollado por Roboflow. El repositorio, publicado por el usuario Younicorn, empaqueta en un único espacio hasta once variantes de precisión del mismo grafo, desde float16 hasta cuantizaciones dinámicas de 4 bits, todas generadas a partir de un grafo float32 de referencia que no se publica. El objetivo es facilitar el despliegue del modelo en entornos heterogéneos —GPU, CPU, NPU, WebGPU y wasm— sin necesidad de reconvertir ni recuantizar por cuenta propia.

La relevancia de esta ficha es doble: por un lado, demuestra un patrón de publicación de modelos ONNX multietapa que reduce la fricción de integración en producción; por otro, expone con transparencia métricas de fidelidad respecto al float32, lo que permite elegir la precisión adecuada en función del compromiso entre tamaño, calidad y plataforma de destino. El repositorio ocupa 0,4 GB y no incluye información sobre el pipeline de la librería ni sobre los idiomas soportados.

Cabe señalar que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: todas las capacidades de detección y segmentación provienen del modelo base de Roboflow, y esta conversión solo altera el formato y la precisión numérica de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector y segmentador basado en transformer, según el modelo base Roboflow/rf-detr-seg-medium) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Roboflow/rf-detr-seg-medium, es un detector-segmentador de objetos de la familia RF-DETR, que combina un backbone de extracción de características con un decoder transformer para la predicción de cajas y máscaras de segmentación. Esta ficha no dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (no procede en un modelo de visión).

La innovación técnica de este repositorio no reside en el entrenamiento, sino en el proceso de conversión y cuantización. Se publican once grafos ONNX derivados de un float32 de referencia no distribuido, con métricas de fidelidad medidas como similitud coseno entre las salidas de cada variante y las del float32 sobre entradas reales. Las variantes que perdían calidad fueron descartadas y no se listan. Las cuantizaciones "yd-*" (Youni Dynamic) aplican precisión mixta con un promedio de bits por peso que oscila entre 4,5 y 9,0 bits, manteniendo el cómputo en float16.

## Capacidades

- Detección de objetos: localización de instancias mediante cajas delimitadoras sobre imágenes.
- Segmentación de instancias: generación de máscaras por objeto, según el modelo base de segmentación.
- Despliegue multiplataforma: los grafos ONNX se cargan directamente en Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Ejecución en CPU, GPU y NPU según la variante de precisión elegida.
- Sin soporte de tool calling ni function calling (no es un modelo de lenguaje).
- Sin capacidades de agentes ni razonamiento multi-paso.
- Sin capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión multimodal ni audio: es un modelo puramente visual de detección y segmentación.

## Casos de uso

- Despliegue en navegador con WebGPU: las variantes `fp16`, `q4f16` y `q8f16` permiten ejecutar la segmentación en el cliente sin servidor, útil para aplicaciones de edición de imagen o inspección visual en el navegador.
- Inferencia en CPU de bajo coste: las variantes `q8` y `yd-q8mf16` están pensadas para CPU, lo que habilita procesamiento por lotes en servidores sin GPU.
- Aceleración en NPU: `int16` e `int8` están orientadas a NPU, adecuadas para dispositivos de borde con aceleradores dedicados.
- Integración en pipelines C++ o C#: el formato ONNX con pesos externos se carga directamente en aplicaciones nativas de escritorio o sistemas embebidos.
- Prototipado rápido con transformers.js: permite incorporar detección y segmentación en aplicaciones JavaScript sin infraestructura adicional.
- Selección de precisión según restricciones de memoria: con variantes desde 22 MB hasta 66 MB, se puede ajustar el modelo a presupuestos de VRAM o almacenamiento muy ajustados manteniendo una fidelidad conocida respecto al float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de detección o segmentación (mAP, IoU u otras métricas de la tarea) en la información disponible. La model card solo aporta métricas de fidelidad respecto al float32 y tamaños de grafo:

| Precision | Tamano | Plataformas | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 66 MB | GPU, WebGPU | 0,957 |
| int16 | 41 MB | NPU | 1,000 |
| int8 | 41 MB | NPU, TensorRT, CPU | 0,926 |
| q4f16 | 23 MB | GPU, WebGPU | 0,917 |
| q8 | 35 MB | CPU | 0,985 |
| q8f16 | 38 MB | GPU, wasm | 0,983 |
| yd-q4mf16 | 24 MB | GPU, CPU, wasm | 0,917 |
| yd-q4sf16 | 22 MB | GPU, CPU, wasm | 0,919 |
| yd-q4xf16 | 25 MB | GPU, CPU, wasm | 0,944 |
| yd-q8mf16 | 38 MB | GPU, CPU, wasm | 0,990 |
| yd-q8xf16 | 40 MB | GPU, CPU, wasm | 0,973 |

Las columnas de velocidad y VRAM aparecen vacías en la model card, por lo que no se dispone de datos de latencia ni de consumo de memoria. Las mediciones de fidelidad se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las variantes exclusivas de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tamaños de grafo van de 22 MB a 66 MB, por lo que el consumo de memoria será muy reducido en cualquier plataforma.
- GPU recomendadas: la model card cita una RTX 4070 Ti (12 GB) como banco de pruebas; cualquier GPU con soporte CUDA y ONNX Runtime debería ejecutar las variantes GPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de los grafos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para `int8`, WebGPU para `fp16`, `q4f16` y `q8f16`, wasm para `q8f16` y las variantes `yd-*`, y NPU para `int16` e `int8`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-medium-ONNX | no disponible | no aplica | ONNX (11 precisiones) | apache-2.0 | Hugging Face |
| Roboflow/rf-detr-seg-medium | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |
| Otras variantes ONNX de RF-DETR | no disponible | no aplica | ONNX | según modelo base | no disponible |

No se dispone de información sobre modelos comparables de otros autores ni de sus métricas de rendimiento, por lo que la comparativa se limita al modelo base y a las variantes del mismo repositorio.

## Limitaciones y advertencias

- Es un artefacto de conversión: no se ha reentrenado ni validado la calidad de detección o segmentación sobre datasets propios; la única métrica publicada es la fidelidad respecto al float32.
- Las variantes de menor precisión (`q4f16`, `yd-q4mf16`, `yd-q4sf16`) presentan fidelidades en torno a 0,917-0,919, lo que puede traducirse en degradación perceptible en tareas exigentes.
- No se publica el grafo float32 de referencia, lo que impide reproducir las métricas de fidelidad de forma independiente.
- No hay información sobre sesgos, dominios de entrenamiento ni cobertura de clases del modelo base; el riesgo de falsos negativos o positivos en dominios no representados no está cuantificado.
- Licencia apache-2.0 heredada del modelo base, que permite uso comercial, pero conviene verificar las condiciones del modelo original de Roboflow antes de desplegar en producción.
- No se dispone de datos de latencia, throughput ni consumo de VRAM, por lo que la planificación de capacidad debe hacerse mediante pruebas propias.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
