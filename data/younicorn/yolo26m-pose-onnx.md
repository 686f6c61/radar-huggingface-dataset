# Younicorn/yolo26m-pose-ONNX

## Resumen

Younicorn/yolo26m-pose-ONNX es un repositorio de grafos ONNX del modelo Ultralytics YOLO26m-pose, un detector de puntos clave (pose estimation) de la familia YOLO26 en su variante media. El autor, Younicorn, publica el modelo convertido a formato ONNX en dos precisiones (fp16 y fp32) con pesos externos, de forma que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.) pueda cargarlo directamente sin depender del framework original de Ultralytics.

El modelo resuelve la tarea de estimacion de pose: detectar personas y localizar sus puntos clave corporales (keypoints) sobre imagenes. La relevancia de esta publicacion radica en que ofrece una alternativa portable y cuantizada del modelo original, con metricas de fidelidad y rendimiento medidas sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K), lo que facilita la evaluacion rapida en despliegues de inferencia en produccion. El repositorio ocupa aproximadamente 0,2 GB e incluye tanto los grafos ONNX como los ficheros de pesos externos (`*.onnx_data`).

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni la longitud de contexto en la model card publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para estimacion de pose, familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 |
| Idiomas soportados | no disponible (modelo de vision, no aplica idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles de la arquitectura interna del modelo base YOLO26m-pose. Se trata de un modelo de vision por computador orientado a la estimacion de pose, derivado del fichero `yolo26m-pose.pt` publicado en los assets de Ultralytics. El repositorio contiene los grafos ONNX exportados en dos precisiones: `fp16` (pesos y computo en float16, 44 MB) y `fp32` (pesos y computo en float32, 87 MB, que actua como referencia).

No se indica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la exportacion a ONNX y la cuantizacion a fp16, que conserva una fidelidad del 100,00 % respecto al grafo float32 segun la medicion del autor. Las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan.

## Capacidades

- Estimacion de pose: deteccion de personas y localizacion de puntos clave corporales sobre imagenes.
- Inferencia en ONNX Runtime desde multiples lenguajes y entornos: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en GPU (CUDA) y en CPU.
- Dos precisiones disponibles para equilibrar tamano y fidelidad: fp16 (44 MB) y fp32 (87 MB).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al tratarse de un modelo de vision.

## Casos de uso

- Analisis de video para monitorizacion de personas: el modelo puede procesar fotogramas de video para detectar y rastrear poses en tiempo real, aprovechando su rendimiento de 40,7 imagenes/s en GPU (fp16) y 45,0 imagenes/s en GPU (fp32).
- Aplicaciones de fitness y rehabilitacion: estimacion de posturas corporales para corregir ejercicios o valorar rangos de movimiento, cargando el grafo ONNX directamente en aplicaciones de escritorio o web.
- Animacion y captura de movimiento: extraccion de keypoints de personas en imagenes para alimentar pipelines de animacion o avatares, con la precision fp16 que mantiene fidelidad del 100 %.
- Sistemas de vigilancia y seguridad: deteccion de caidas o comportamientos anomalos mediante el analisis de pose, desplegando el modelo en entornos con ONNX Runtime y memoria limitada (389 MB en fp16).
- Deportes y analisis de rendimiento: seguimiento de la postura de atletas en imagenes o video, con la opcion de ejecutar en CPU (i7-8700K) cuando no hay GPU disponible.
- Aplicaciones web en el navegador: uso de la precision fp16 con WebGPU o WASM para ejecutar la estimacion de pose en cliente sin backend, gracias a la portabilidad del formato ONNX.
- Investigacion en vision por computador: uso del grafo fp32 como referencia reproducible para comparar tecnicas de cuantizacion o de exportacion a ONNX.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identico). El tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). La memoria es la que ocupa el proceso con carga ligera.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 44 MB | GPU, CPU, WebGPU, WASM | vision coco-pose: fidelidad 100,00 % | 40,7 imagenes/s (GPU) | 389 MB |
| fp32 | 87 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 45,0 imagenes/s (GPU) | 561 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la memoria del proceso medida es de 389 MB en fp16 y 561 MB en fp32 con carga ligera (un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la GPU usada para las mediciones; no se especifican otras GPU recomendadas.
- Cabe en GPU consumer: si, con un consumo de memoria inferior a 600 MB en las condiciones medidas, por lo que cabe en practicamente cualquier GPU consumer.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM; ejecucion tanto en GPU (CUDA) como en CPU.
- Latencia y throughput estimados: 40,7 imagenes/s en GPU con fp16 y 45,0 imagenes/s en GPU con fp32, segun las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de estimacion de pose en la informacion proporcionada. La model card solo compara las dos precisiones del propio modelo (fp16 y fp32) entre si, sin referenciar alternativas externas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26m-pose-ONNX (fp16) | no disponible | no aplica | 40,7 imagenes/s (GPU), fidelidad 100,00 % | AGPL-3.0 | Hugging Face |
| Younicorn/yolo26m-pose-ONNX (fp32) | no disponible | no aplica | 45,0 imagenes/s (GPU), referencia | AGPL-3.0 | Hugging Face |
| Alternativas de estimacion de pose | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo de vision entrenado sobre datos de pose, puede heredar sesgos del dataset de entrenamiento original de Ultralytics, no detallado aqui.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la estimacion de keypoints puede producir detecciones erroneas en imagenes con oclusiones, condiciones de iluminacion adversas o personas parcialmente visibles; no se proporcionan metricas de precision/recall mas alla de la fidelidad respecto al grafo float32.
- Limitaciones de contexto o idioma: no aplica idioma; no se especifican limitaciones de resolucion de imagen ni de tamano de batch.
- Restricciones de licencia: AGPL-3.0, la misma licencia del modelo original de Ultralytics. Esta licencia copyleft implica obligaciones de distribucion del codigo fuente en caso de uso en red, lo que debe evaluarse antes de un despliegue comercial.
- Caveats para produccion: las mediciones de velocidad y memoria se realizaron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; los valores pueden variar en otros entornos. La memoria indicada corresponde a carga ligera y aumentara con batches mayores o con el pool de memoria por defecto. No se documentan parametros totales ni arquitectura interna, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-pose-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-pose.pt
