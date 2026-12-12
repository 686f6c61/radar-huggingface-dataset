# Younicorn/nsfw_image_detector-ONNX

## Resumen

`Younicorn/nsfw_image_detector-ONNX` es una redistribución en formato ONNX de un clasificador de imágenes para detección de contenido NSFW (not safe for work), derivado del modelo base `doppeltilde/nsfw_image_detector-ONNX`. El autor, Younicorn, publica en un único repositorio varias precisiones del grafo ONNX (fp16, fp8, q4, q8f16 y una variante propia denominada "Youni Dynamic" o yd-q4mf16), de modo que cualquier programa compatible con ONNX Runtime puede cargarlas directamente desde Python, C++, C# o transformers.js.

El modelo se enmarca en la categoría de clasificación de imágenes basada en arquitectura ViT (Vision Transformer), según las etiquetas del repositorio. Su función es la moderación automática de contenido visual: dado un lote de imágenes, devuelve una predicción de si la imagen es apta o no para audiencias generales. El repositorio tiene un tamaño de 0,5 GB e incluye los pesos externos en ficheros `*.onnx_data` junto a cada grafo.

La relevancia de esta publicación es práctica: ofrece el mismo detector en múltiples compromisos de tamaño, velocidad y precisión, medidos sobre una RTX 4070 Ti con ONNX Runtime 1.29, lo que facilita desplegarlo tanto en servidor con GPU como en CPU o WebAssembly. No obstante, la información pública es escasa: no se detallan parámetros, contexto (no aplica, es visión), idiomas ni datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), según etiquetas del repositorio |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp16, fp8 (E4M3, W8A8), q4 (4 bits, cómputo float32), q8f16 (8 bits, cómputo float16), yd-q4mf16 (4,85 bits de media, cómputo float16) |
| Idiomas soportados | no disponible (modelo de clasificación visual) |
| Licencia | other, "base-model-licence", remite a la licencia de `doppeltilde/nsfw_image_detector-ONNX` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamaño del repositorio | 0,5 GB |
| Librería | onnx |
| Modelo base | doppeltilde/nsfw_image_detector-ONNX |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un Vision Transformer (ViT) empleado como clasificador binario o multiclase de contenido NSFW, pero no se detallan el número de capas, dimensión oculta, número de cabezas ni resolución de entrada. Tampoco se especifican los datos de entrenamiento: número de imágenes, composición del dataset, procedencia, ni si hubo ajuste fino con RLHF/DPO (poco habitual en clasificadores de visión).

Lo que sí documenta el autor es el proceso de exportación y cuantificación: los grafos float32 originales son la referencia a partir de la cual se generan las variantes publicadas, y las variantes que perdían calidad fueron descartadas y no listadas. La variante `yd-q4mf16` (Youni Dynamic) aplica una cuantización mixta que promedia 4,85 bits y mantiene cómputo en float16, con la particularidad de que en WebGPU requiere que ningún MatMul quede a 8 bits.

## Capacidades

- Clasificación de imágenes para moderación de contenido NSFW (etiqueta de la tarea: moderation, dataset de evaluación nsfw-coco).
- Inferencia por lotes: las métricas de velocidad se expresan en elementos por segundo (items/s).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WebAssembly, CUDA y TensorRT según la precisión.
- Variantes optimizadas para CPU, GPU y wasm, lo que permite desplegar en servidor, escritorio o navegador.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un clasificador visual.

## Casos de uso

- Moderación de contenido subido por usuarios: el modelo puede clasificar lotes de imágenes en el momento de la subida y rechazar o marcar contenido NSFW antes de publicarlo; la variante `q4` está pensada para CPU y CUDA, lo que permite ejecutarla en el mismo servidor de aplicaciones sin GPU dedicada.
- Filtrado previo en pipelines de generación de imágenes: como paso de validación de salidas antes de servirlas al usuario, usando `fp8` en CUDA o TensorRT para minimizar latencia.
- Moderación en el navegador: la variante `q8f16` está indicada para wasm y GPU, y `yd-q4mf16` para WebGPU cuando ningún MatMul está a 8 bits, lo que permite clasificar imágenes en el cliente sin enviarlas al servidor.
- Revisión de catálogos y archivos multimedia: procesamiento por lotes de bibliotecas de imágenes con la variante `fp16` (45,8 items/s en la GPU de referencia) para etiquetar y aislar contenido no apto.
- Integración en aplicaciones .NET o C++: al ser ONNX con pesos externos, se carga directamente desde ONNX Runtime en C# o C++ sin dependencias de Python, útil en sistemas empresariales.
- Servicios de confianza y seguridad: como componente de un sistema de clasificación de contenido en plataformas de mensajería o foros, eligiendo la precisión según el presupuesto de VRAM (de 2.357 MB en `fp8` a 8.025 MB en `q4`).

## Benchmarks y rendimiento

El autor publica métricas de calidad sobre el dataset nsfw-coco y medidas de velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las variantes solo CPU. La métrica de calidad es el porcentaje de aciertos ("right"), donde mayor es mejor.

| Precisión | Tamaño | Ejecuta en | Calidad (nsfw-coco) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 173 MB | GPU, WebGPU | 84,33 % | 45,8 items/s | 4.641 MB |
| fp8 | 88 MB | CUDA, TensorRT | 84,50 % | 44,5 items/s | 2.357 MB |
| q4 | 52 MB | CPU, CUDA | 84,33 % | 30,2 items/s | 8.025 MB |
| q8f16 | 94 MB | GPU, wasm | 84,67 % | 45,9 items/s | 5.178 MB |
| yd-q4mf16 | 60 MB | GPU, CPU, wasm | 83,33 % | 48,0 items/s | 4.355 MB |

No se han publicado resultados de benchmarks comparativos con otros detectores NSFW en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 2.357 MB (`fp8`) y 8.025 MB (`q4`) según la tabla del autor; `fp16` requiere 4.641 MB, `q8f16` 5.178 MB y `yd-q4mf16` 4.355 MB.
- GPU de referencia: NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.
- Cabe en GPU de consumo: sí, todas las variantes caben en una RTX 4070 Ti; las de menor VRAM (`fp8`, `yd-q4mf16`) dejarían margen en GPUs de 8 GB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#; transformers.js; WebGPU; WebAssembly; CUDA; TensorRT (para `fp8`).
- Latencia y throughput: medidos en items/s sobre la GPU de referencia (de 30,2 a 48,0 items/s); no se publican latencias por elemento ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros detectores NSFW comparables en la información proporcionada, por lo que la comparativa se limita a las variantes internas del propio repositorio:

| Variante | Tamaño | Calidad (nsfw-coco) | Velocidad | VRAM | Plataformas |
|---|---|---|---|---|---|
| fp16 | 173 MB | 84,33 % | 45,8 items/s | 4.641 MB | GPU, WebGPU |
| fp8 | 88 MB | 84,50 % | 44,5 items/s | 2.357 MB | CUDA, TensorRT |
| q4 | 52 MB | 84,33 % | 30,2 items/s | 8.025 MB | CPU, CUDA |
| q8f16 | 94 MB | 84,67 % | 45,9 items/s | 5.178 MB | GPU, wasm |
| yd-q4mf16 | 60 MB | 83,33 % | 48,0 items/s | 4.355 MB | GPU, CPU, wasm |

## Limitaciones y advertencias

- La licencia es "other" y remite a la del modelo base (`doppeltilde/nsfw_image_detector-ONNX`); debe revisarse antes de cualquier uso comercial, ya que no se detallan sus términos en esta ficha.
- El repositorio está marcado como "not-for-all-audiences", lo que condiciona su uso y difusión.
- No se documentan sesgos conocidos, pero al ser un clasificador de moderación existe riesgo de falsos positivos y negativos, especialmente en imágenes ambiguas o de contextos culturales diversos.
- La calidad medida es del 83,33 %–84,67 % de aciertos en nsfw-coco, lo que implica un margen de error relevante en producción; conviene combinarlo con revisión humana.
- No se especifican los datos de entrenamiento ni la resolución de entrada, lo que dificulta evaluar su robustez ante dominios distintos.
- No se publican los grafos float32 de referencia, solo las variantes cuantizadas.
- El modelo es exclusivamente de clasificación visual: no genera texto ni soporta tool calling, agentes o multilingüismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detector-ONNX
- Modelo base: https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
- Licencia del modelo base: https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
