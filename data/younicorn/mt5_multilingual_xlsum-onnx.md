# Younicorn/mT5_multilingual_XLSum-ONNX

## Resumen

`Younicorn/mT5_multilingual_XLSum-ONNX` es una conversión a formato ONNX del modelo de resumen extractivo y abstractivo multilingüe `csebuetnlp/mT5_multilingual_XLSum`, desarrollado originalmente por el equipo CSEBUET NLP de la Universidad de Ingeniería y Tecnología de Bangladesh (BUET). El repositorio, publicado por el usuario Younicorn, empaqueta grafos ONNX en seis precisiones distintas (fp16, fp8, int16, mxfp4, q4f16 y yd-q4sf16) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT) pueda cargarlos directamente sin depender de PyTorch.

El modelo base es un mT5 (transformer encoder-decoder) afinado para la tarea de generación de resúmenes sobre el corpus XLSum, que cubre 45 idiomas. Esta versión cuantizada reduce el peso de los grafos desde los 1.701 MB del fp16 hasta los 874 MB del yd-q4sf16, manteniendo una fidelidad muy alta respecto al grafo float32 de referencia (cosine similarity de 0,998 en fp8 y 1,000 en int16). Es relevante para despliegues en producción donde el coste de memoria y la portabilidad entre runtimes son críticos, especialmente en entornos sin GPU dedicada o con WebGPU/WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | no disponible (el repo pesa 13,8 GB en total; el grafo fp16 mide 1.701 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponibles en la ficha; el modelo base XLSum cubre 45 idiomas |
| Licencia | other (`base-model-licence`, heredada de `csebuetnlp/mT5_multilingual_XLSum`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mT5_multilingual_XLSum` es un mT5 (variante multilingüe de T5) con arquitectura transformer encoder-decoder, afinado sobre el dataset XLSum para la tarea de generación de resúmenes de noticias en 45 idiomas. La model card del repositorio ONNX no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la model card del modelo base.

La innovación técnica de este repositorio no está en el entrenamiento, sino en la conversión y cuantización a ONNX. Se publican seis precisiones distintas, cada una orientada a un hardware y runtime diferentes: fp16 para GPU/CPU/WebGPU/WASM, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM, mxfp4 para TensorRT/CPU, q4f16 para GPU/CPU/WebGPU/WASM y yd-q4sf16 (Youni Dynamic, 4,5 bits de media) para GPU/CPU/WASM. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican, pero se usan para medir la fidelidad de las demás precisiones mediante cosine similarity.

## Capacidades

- Generación de resúmenes de noticias en 45 idiomas (tarea principal del modelo base XLSum).
- Resumen abstractivo y extractivo de documentos largos.
- Procesamiento multilingüe (cobertura heredada del modelo base).
- Ejecución portable en múltiples runtimes ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo especializado en summarization.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No dispone de visión ni audio.

## Casos de uso

- Resumen automático de noticias en múltiples idiomas: el modelo puede condensar artículos periodísticos en 45 idiomas, con calidad medida en rougeL de 21,07 % sobre cnn-dailymail y 17,21 % sobre orangesum en fp16, y 21,58 % / 17,74 % en yd-q4sf16.
- Despliegue en navegador con WebGPU/WASM: las precisiones fp16, q4f16 y yd-q4sf16 corren en WebGPU y WASM, lo que permite ofrecer resumen de textos directamente en el cliente sin servidor.
- Inferencia en CPU sin GPU: las precisiones int16, mxfp4, q4f16 y yd-q4sf16 están diseñadas para CPU, con un consumo de memoria de 1.213 MB (yd-q4sf16) a 2.993 MB (int16).
- Servicio de resumen en producción con TensorRT: las precisiones fp8 y mxfp4 están optimizadas para TensorRT y CUDA, adecuadas para pipelines de alto rendimiento en GPU.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, cualquier programa ONNX Runtime en C# o C++ puede cargarlos directamente sin dependencia de PyTorch.
- Resumen de documentos en entornos con NPU: la precisión int16 está pensada para NPU y WebNN, útil en dispositivos con aceleradores de bajo consumo.
- Prototipado rápido en Python con transformers.js: la librería `onnx` y el formato estándar permiten integrar el modelo en pipelines existentes de Hugging Face sin reentrenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio ONNX (calidad medida como rougeL sobre dos datasets de resumen; velocidad y memoria medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (rougeL cnn-dailymail / orangesum) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 1.701 MB | 21,07 % / 17,21 % | 0,62 articles/s | 2.087 MB |
| fp8 | 1.277 MB | fidelidad a float32: 0,998 | no disponible | no disponible |
| int16 | 2.993 MB | fidelidad a float32: 1,000 | no disponible | no disponible |
| mxfp4 | 977 MB | 19,78 % / 17,40 % | no disponible | no disponible |
| q4f16 | 993 MB | 21,09 % / 18,22 % | 0,71 articles/s | 1.317 MB |
| yd-q4sf16 | 874 MB | 21,58 % / 17,74 % | 0,72 articles/s | 1.213 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos de resumen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.213 MB (yd-q4sf16) y 2.087 MB (fp16) en carga ligera según la model card; el consumo real depende del batch y del pool de memoria de ONNX Runtime.
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB); fp8 y mxfp4 requieren TensorRT/CUDA; fp16, q4f16 y yd-q4sf16 funcionan en GPU, CPU, WebGPU y WASM.
- Cabe en GPU consumer: sí, con menos de 2,1 GB de memoria en carga ligera, por lo que cabe en cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4070 Ti, etc.).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (fp8, mxfp4), WebGPU y WASM (fp16, q4f16, yd-q4sf16), WebNN y NPU (int16).
- Latencia y throughput estimados: 0,62 articles/s en GPU con fp16, 0,71 articles/s con q4f16 y 0,72 articles/s con yd-q4sf16 (RTX 4070 Ti, ONNX Runtime 1.29); no se reportan latencias para las demás precisiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mT5_multilingual_XLSum-ONNX | no disponible (grafo fp16 de 1.701 MB) | no disponible | rougeL 21,07 % cnn-dailymail (fp16) | other (base-model-licence) | ONNX, 6 precisiones |
| csebuetnlp/mT5_multilingual_XLSum (base) | no disponible | no disponible | no disponible en esta ficha | other | PyTorch/safetensors en Hugging Face |
| Otros modelos de resumen multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al heredar el modelo base XLSum, los sesgos del corpus de noticias original pueden persistir.
- Riesgo de alucinación: como todo modelo generativo de resumen, puede producir contenido no presente en el texto fuente; la model card no reporta tasas de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en esta ficha; la cobertura de idiomas se hereda del modelo base (45 idiomas) pero no se detalla en el repositorio ONNX.
- Restricciones de licencia: la licencia es `other` con nombre `base-model-licence` y enlace a la model card de `csebuetnlp/mT5_multilingual_XLSum`; es obligatorio revisar los términos del modelo base antes de uso comercial.
- Caveats para producción: los grafos float32 de referencia no se publican; las precisiones fp8 y mxfp4 solo corren en TensorRT/CUDA (fp8) o TensorRT/CPU (mxfp4); la memoria reportada corresponde a carga ligera y puede aumentar con batches grandes o con el pool de memoria por defecto de ONNX Runtime; las variantes que perdían calidad fueron eliminadas, por lo que no hay una precisión fp32 publicada para comparar directamente.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX
- Modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Licencia del modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum (sección de licencia)
