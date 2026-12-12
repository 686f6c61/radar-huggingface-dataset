# Younicorn/timestral-209m-ONNX

## Resumen

Timestral-209M-ONNX es una distribucion en formato ONNX del modelo mistralai/Timestral-209M, publicada por el usuario Younicorn. Se trata de una conversion del modelo base a grafos ONNX con pesos externos, ofreciendo varias precisiones (fp16, q8bf16 y q8f16) en un unico repositorio. El objetivo es permitir la carga directa del modelo en cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin depender del ecosistema de transformers para su ejecucion.

El modelo base, Timestral-209M, es un modelo de 209 millones de parametros desarrollado por Mistral AI. Segun las metricas incluidas en la model card, el modelo esta orientado a tareas de prevision de series temporales (forecasting), evaluado sobre los conjuntos de datos m4-hourly y tourism-monthly mediante las metricas MASE. Los grafos ONNX publicados conservan esa funcionalidad y anaden opciones de cuantizacion para reducir el consumo de VRAM y el tamano en disco.

La relevancia de esta publicacion radica en su portabilidad: al estar en ONNX, el modelo puede desplegarse en entornos heterogeneos (GPU, WebGPU, wasm, CPU) con un consumo de VRAM muy bajo (entre 533 MB y 855 MB segun la precision), lo que lo hace apto para dispositivos con recursos limitados. El repositorio ocupa 0,9 GB e incluye los pesos externos junto a los grafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Timestral-209M) |
| Parametros totales | 209 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8bf16, q8f16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (grafos con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mistralai/Timestral-209M en la informacion proporcionada. El nombre y el tamano (209M) indican un modelo de 209 millones de parametros; las metricas de evaluacion de la model card (MASE sobre m4-hourly y tourism-monthly) apuntan a un uso especializado en prevision de series temporales. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

En cuanto a la conversion, el repositorio contiene grafos ONNX organizados como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes. Los grafos float32 son la referencia a partir de la cual se generan las demas precisiones, pero no se publican. Las precisiones disponibles son fp16 (pesos y computo en float16), q8bf16 (pesos de 8 bits con computo en bfloat16) y q8f16 (pesos de 8 bits con computo en float16). Las variantes que perdian calidad fueron descartadas y no se listan.

## Capacidades

- Prevision de series temporales: el modelo se evalua sobre m4-hourly y tourism-monthly con la metrica MASE, lo que indica su uso principal en forecasting.
- Ejecucion multiplataforma via ONNX Runtime: los grafos pueden cargarse desde Python, C++, C#, transformers.js y otros entornos compatibles.
- Soporte de aceleracion por GPU (CUDA) y WebGPU en la precision fp16.
- Soporte de ejecucion en wasm para la precision q8f16.
- Soporte de computo en bfloat16 para la precision q8bf16 en CUDA.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues en la informacion disponible.

## Casos de uso

- Prevision de demanda horaria: el modelo puede generar predicciones sobre series con resolucion horaria (evaluado en m4-hourly con MASE 0,68-0,71), util para planificacion de capacidad en infraestructuras.
- Prevision de demanda turistica mensual: aplicable a series mensuales del sector turistico (evaluado en tourism-monthly con MASE 1,35-1,36) para planificacion estacional.
- Despliegue en navegador: la precision fp16 con soporte WebGPU permite ejecutar el modelo en el cliente sin backend dedicado, adecuado para aplicaciones web de analitica predictiva.
- Inferencia en dispositivos de borde: con 533-855 MB de VRAM, el modelo cabe en GPUs de consumo y en entornos con memoria limitada, permitiendo forecasting local sin enviar datos a la nube.
- Integracion en pipelines C++ o C#: al ser ONNX puro, puede embeberse en aplicaciones de escritorio o servicios nativos sin dependencias de Python.
- Procesamiento por lotes de alta velocidad: la precision fp16 alcanza 553,0 items/s en una RTX 4070 Ti, adecuada para reprocesar grandes volumenes de series en lotes.
- Ejecucion en entornos wasm: la precision q8f16 (510,8 items/s) permite forecasting dentro de runtimes wasm para aplicaciones portables.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precision sea solo CPU. La calidad se expresa como MASE (menor es mejor).

| Precision | Tamano | Ejecuta en | Calidad (MASE) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 420 MB | GPU, WebGPU | m4-hourly: 0,71 · tourism-monthly: 1,36 | 553,0 items/s | 855 MB |
| q8bf16 | 223 MB | CUDA | m4-hourly: 0,68 · tourism-monthly: 1,35 | 382,3 items/s | 582 MB |
| q8f16 | 224 MB | GPU, wasm | m4-hourly: 0,71 · tourism-monthly: 1,36 | 510,8 items/s | 533 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 855 MB (fp16), 582 MB (q8bf16) y 533 MB (q8f16), medidos en una RTX 4070 Ti.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con al menos 1 GB de VRAM libre deberia poder alojar las precisiones publicadas.
- Cabe en GPU de consumo: si, todas las precisiones caben en GPUs de consumo con 4 GB o mas de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backends CUDA, WebGPU y wasm segun la precision.
- Latencia y throughput: 553,0 items/s (fp16), 382,3 items/s (q8bf16) y 510,8 items/s (q8f16), medidos sobre los conjuntos de evaluacion.
- No se publican cifras de velocidad ni VRAM para mxfp4, fp8 ni int16.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada. El modelo base mistralai/Timestral-209M es el unico punto de referencia documentado, y no se ofrecen metricas de terceros para contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timestral-209m-ONNX | 209M | no disponible | MASE 0,68-0,71 (m4-hourly) | mistral-modified-mit | ONNX en HF |
| mistralai/Timestral-209M | 209M | no disponible | no disponible | mistral-modified-mit | HF (modelo base) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base; debe evaluarse su comportamiento sobre los dominios concretos de uso.
- Riesgo de alucinacion: no documentado para este modelo; al ser un modelo de forecasting, el riesgo se traslada a predicciones inexactas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia mistral-modified-mit puede imponer condiciones adicionales al uso comercial; debe revisarse el enlace de licencia del modelo base antes de desplegarlo en produccion.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las conversiones a partir del repositorio.
- Las metricas de velocidad y VRAM se midieron en un unico hardware (RTX 4070 Ti) y con una version concreta de ONNX Runtime (1.29); el rendimiento en otros entornos puede diferir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-12, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/timestral-209m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia: https://huggingface.co/mistralai/Timestral-209M
