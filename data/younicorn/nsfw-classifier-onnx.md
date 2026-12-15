# Younicorn/nsfw-classifier-ONNX

## Resumen

`Younicorn/nsfw-classifier-ONNX` es un repositorio de grafos ONNX derivados de `onnx-community/nsfw-classifier-ONNX`, un clasificador de contenidos NSFW basado en arquitectura ViT (Vision Transformer). Lo publica el usuario Younicorn y su funcion es ofrecer el mismo clasificador en multiples precisiones (fp16, int16, q8 y q8f16) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlo directamente.

El aporte principal no es un modelo nuevo, sino un empaquetado de cuantizaciones con metricas de fidelidad y rendimiento medidas sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). Es relevante para desarrolladores que necesitan moderacion de imagenes en produccion con requisitos de latencia y memoria acotados, ya que permite elegir entre ~172 MB en fp16 a 135 imagenes/s en GPU o ~87 MB en q8 a 13,9 imagenes/s en CPU.

El repositorio ocupa 0,4 GB y tiene un uso muy bajo en el momento de la consulta (31 descargas, 0 likes). La licencia es "other" (base-model-licence), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer), segun el tag `vit` del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no generativo) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8 (int8 dinamico), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | no disponibles (clasificador de imagenes, sin componente textual) |
| Licencia | other (base-model-licence, heredada de onnx-community/nsfw-classifier-ONNX) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas y sus metricas declaradas por el autor:

| Precision | Tamano | Ejecuta en | Calidad (nsfw-coco, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 172 MB | GPU, CPU, WebGPU, WASM | 72,50 | 135,2 imagenes/s (GPU) | 453 MB |
| int16 | 89 MB | NPU, CPU, WebNN, WASM | 72,67 | no disponible | no disponible |
| q8 | 87 MB | CPU, WASM | 73,50 | 13,9 imagenes/s | 114 MB |
| q8f16 | 92 MB | GPU, CPU, WASM | 72,50 | 129,5 imagenes/s (GPU) | 361 MB |

## Arquitectura y entrenamiento

El modelo base es un clasificador de imagenes de tipo Vision Transformer (ViT), segun los tags del repositorio (`vit`, `nsfw-classifier`). El repositorio de Younicorn no entrena un modelo nuevo: exporta y cuantiza el modelo base `onnx-community/nsfw-classifier-ONNX` a cuatro precisiones, cada una en un grafo ONNX independiente con pesos externos (`onnx/{component}_{precision}.onnx` y ficheros `*.onnx_data`).

Las precisiones disponibles son: `fp16` (pesos y computo en float16), `int16` (activaciones int16 con pesos int8, A16W8), `q8` (int8 dinamico en pesos y activaciones) y `q8f16` (pesos de 8 bits con computo float16). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, etc.) en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes para deteccion de contenido NSFW (etiqueta de moderacion).
- Inferencia en multiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en GPU (CUDA), CPU, NPU y WebNN segun la precision elegida.
- No es un modelo generativo: no genera texto, codigo ni razonamiento.
- No hay informacion sobre tool calling, agentes, capacidades multilingues ni modos de pensamiento.
- Capacidad de procesamiento por lotes (batch) implicita en el runtime, aunque el autor advierte que un batch mayor consume mas memoria.

## Casos de uso

- Moderacion de imagenes subidas por usuarios: el clasificador devuelve una puntuacion de contenido NSFW que se puede usar como filtro previo en pipelines de subida de contenido, con la ventaja de que la precision q8 cabe en 114 MB de memoria y corre en CPU.
- Filtrado en el navegador con transformers.js o WebGPU: la precision fp16 (172 MB) o q8f16 (92 MB) permiten ejecutar la moderacion en cliente sin enviar imagenes al servidor, reduciendo coste de ancho de banda y mejorando la privacidad.
- Moderacion en dispositivos con NPU: la precision int16 (89 MB) esta pensada para NPU, CPU, WebNN y WASM, adecuada para portatiles o dispositivos de borde.
- Procesamiento por lotes de catalogos de imagenes: con 135,2 imagenes/s en GPU (fp16) se pueden revisar conjuntos de miles de imagenes en minutos en una sola RTX 4070 Ti.
- Integracion en servicios C# o C++: al ser grafos ONNX estandar, se cargan directamente desde aplicaciones de escritorio o servicios backend sin dependencias de Python.
- Pipeline de moderacion en tiempo real en CPU: con q8 a 13,9 imagenes/s y 114 MB de memoria, es viable en un servidor sin GPU para volumenes moderados.
- Control de calidad de datasets: uso para detectar y retirar imagenes NSFW de conjuntos de datos antes de entrenar otros modelos.

## Benchmarks y rendimiento

El autor publica metricas de calidad (moderacion nsfw-coco, porcentaje de acierto) y de rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Calidad (nsfw-coco, %) | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 72,50 | 135,2 imagenes/s (GPU) | 453 MB |
| int16 | 72,67 | no disponible | no disponible |
| q8 | 73,50 | 13,9 imagenes/s (CPU) | 114 MB |
| q8f16 | 72,50 | 129,5 imagenes/s (GPU) | 361 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador de imagenes y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM/memoria estimada: 453 MB en fp16, 361 MB en q8f16, 114 MB en q8 (segun medicion del autor a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas).
- GPU: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); las precisiones fp16 y q8f16 usan CUDA. No se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: si, con margen amplio en cualquier GPU con al menos ~500 MB de memoria libre para fp16.
- CPU: q8 corre en CPU a 13,9 imagenes/s (medido en Intel i7-8700K); int16 esta orientado a NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN.
- Latencia y throughput: 135,2 imagenes/s en fp16 (GPU), 129,5 imagenes/s en q8f16 (GPU), 13,9 imagenes/s en q8 (CPU). No hay datos de latencia por imagen.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia directo es el modelo base `onnx-community/nsfw-classifier-ONNX`, del que este repositorio es una reexportacion cuantizada; no se han facilitado metricas de otros clasificadores NSFW para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo esta marcado con `not-for-all-audiences`; su uso previsto es la moderacion, pero el propio contenido que procesa es sensible.
- Calidad de moderacion limitada: los porcentajes declarados (72,50-73,50 % en nsfw-coco) implican una tasa de error significativa; no es adecuado como unico filtro en produccion sin revision humana o umbrales conservadores.
- Licencia "other" (base-model-licence): las condiciones de uso comercial dependen de la licencia del modelo base `onnx-community/nsfw-classifier-ONNX`; hay que revisarla antes de desplegar en produccion.
- No se publican los grafos float32 de referencia, por lo que no se puede verificar la fidelidad de las cuantizaciones de forma independiente.
- Las metricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no son extrapolables a otros entornos.
- No hay informacion sobre sesgos del clasificador, idiomas ni datos de entrenamiento.
- El repositorio tiene un uso muy bajo (31 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/nsfw-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
- Enlace de licencia indicado en la model card: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
