# Younicorn/nsfw_image_detector-ONNX

## Resumen

`Younicorn/nsfw_image_detector-ONNX` es un repositorio de grafos ONNX cuantizados para clasificación de imágenes en categorías NSFW (contenido no apto para todo público). Deriva del modelo base `doppeltilde/nsfw_image_detector-ONNX`, un Vision Transformer (ViT) orientado a moderación de contenido, y su autor es el usuario de Hugging Face Younicorn. El repositorio agrupa en un único lugar todas las precisiones disponibles (`fp16`, `fp8`, `yd-q4mf16` y `q4`) con el objetivo de simplificar el despliegue en distintos entornos de ejecución.

La relevancia de este modelo radica en su enfoque práctico para producción: ofrece variantes desde 173 MB hasta 52 MB, con un rendimiento medido de hasta 45,5 imágenes por segundo en GPU y 29,4 imágenes por segundo en CPU, lo que permite integrar moderación de contenido en pipelines de servidor, aplicaciones de escritorio e incluso navegador (WebGPU y WASM). La licencia es heredada del modelo base y debe consultarse en el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), yd-q4mf16 (4,85 bits de media), q4 (4 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | other / base-model-licence (heredada de doppeltilde/nsfw_image_detector-ONNX) |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer (ViT) exportado a ONNX y cuantizado en varias precisiones. El repositorio no publica detalles sobre el número de parámetros, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifica la resolución de entrada ni el número de clases de salida, aunque la tarea declarada es `image-classification` con etiqueta `not-for-all-audiences`.

La innovación técnica destacable es la variante propietaria `yd-q4mf16` ("Youni Dynamic"), que promedia 4,85 bits por peso con cómputo en float16, logrando un equilibrio entre tamaño (60 MB) y fidelidad (83,33 % de acierto en moderación NSFW sobre NSFW-COCO, frente a 84,33 % de `fp16`). Las variantes que perdían calidad o no aportaban ganancia fueron descartadas por el autor. Los grafos en float32 son la referencia de la que se derivan las demás precisiones y no se publican.

## Capacidades

- Clasificación de imágenes para detección de contenido NSFW (moderación).
- Ejecución en múltiples precisiones: `fp16`, `fp8`, `yd-q4mf16` y `q4`.
- Compatibilidad con cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecución en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Aceleración en TensorRT y CUDA para la variante `fp8`.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling.

## Casos de uso

- Moderación de contenido en plataformas UGC: el modelo clasifica imágenes subidas por usuarios y permite filtrar contenido NSFW antes de publicarlo, con un throughput medido de hasta 45,5 imágenes por segundo en GPU (RTX 4070 Ti).
- Moderación en el navegador: gracias al soporte de WebGPU y WASM, se puede ejecutar la detección en cliente sin enviar imágenes a un servidor, reduciendo latencia y costes de privacidad.
- Pipeline de servidor con CPU: la variante `q4` (52 MB, 29,4 imágenes por segundo) permite moderar contenido en servidores sin GPU, con un consumo de memoria de 187 MB.
- Filtrado previo en datasets de entrenamiento: al procesar grandes volúmenes de imágenes, la variante `fp16` o `fp8` permite descartar contenido NSFW antes de entrenar otros modelos.
- Aplicaciones de escritorio: integración mediante ONNX Runtime en aplicaciones C++ o C# para moderar contenido localmente sin dependencias de red.
- Sistemas de control parental: clasificación en tiempo real de imágenes en dispositivos domésticos, aprovechando la baja huella de memoria (187-445 MB según variante).

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la métrica de moderación NSFW sobre NSFW-COCO (porcentaje de acierto) y a mediciones de velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (NSFW-COCO, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 173 MB | GPU, CPU, WebGPU, WASM | 84,33 | 43,5 img/s (GPU) | 627 MB |
| `fp8` | 88 MB | TensorRT, CUDA | 84,50 | 42,0 img/s | 434 MB |
| `yd-q4mf16` | 60 MB | GPU, CPU, WebGPU, WASM | 83,33 | 45,5 img/s (GPU) | 445 MB |
| `q4` | 52 MB | CPU, WASM | 84,33 | 29,4 img/s | 187 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico). La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT, aplicada a la fila de `fp16`. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 187 MB y 627 MB según la precisión y la carga (medido en proceso a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con soporte CUDA o TensorRT puede ejecutar las variantes `fp16`, `fp8` y `yd-q4mf16`.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de gama media y baja; la variante `q4` está pensada para CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (para `fp8`), onnxruntime-web 1.30 o superior (WebGPU y WASM en navegador).
- Latencia y throughput estimados: hasta 45,5 imágenes por segundo en GPU (`yd-q4mf16`) y 29,4 imágenes por segundo en CPU (`q4`) según las mediciones del autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio no incluye referencias a alternativas de la misma categoría (clasificadores NSFW basados en ViT u ONNX), por lo que no es posible elaborar una comparativa con datos verificables.

## Limitaciones y advertencias

- La licencia es `other` con nombre `base-model-licence` y enlace al modelo base; las restricciones concretas para uso comercial deben consultarse en `doppeltilde/nsfw_image_detector-ONNX`.
- El modelo está etiquetado como `not-for-all-audiences`; su uso previsto es de moderación, no de generación ni exhibición de contenido.
- No se publican detalles sobre sesgos del modelo, composición del dataset de entrenamiento ni tasas de falsos positivos y falsos negativos.
- La calidad medida (83,33-84,50 % en NSFW-COCO) implica una tasa de error de aproximadamente el 15-17 %, relevante para decisiones automatizadas en producción.
- La variante `fp8` solo funciona en TensorRT y CUDA; en WebGPU, la variante `yd-q4mf16` requiere onnxruntime-web 1.30 o superior, y con el importe antiguo de onnxruntime-web algunas capas de 8 bits no cargan y ciertos grafos `fp16` producen salidas incorrectas.
- Las mediciones de velocidad y memoria corresponden a una configuración concreta (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; el rendimiento real puede variar con el lote y el pool de memoria.
- No hay información sobre el número de parámetros ni la resolución de entrada, lo que limita la estimación precisa de requisitos en otros hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detector-ONNX
- Modelo base: https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
