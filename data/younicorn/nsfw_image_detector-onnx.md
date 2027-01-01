# Younicorn/nsfw_image_detector-ONNX

## Resumen

Younicorn/nsfw_image_detector-ONNX es un paquete de grafos ONNX cuantizados del clasificador de imagenes NSFW `doppeltilde/nsfw_image_detector-ONNX`, publicado por el usuario Younicorn. Su proposito es ofrecer el mismo modelo de vision (ViT, segun las etiquetas del repositorio) en varias precisiones empaquetadas en un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar directamente la variante adecuada sin reexportar el modelo.

La relevancia del proyecto esta en la gestion de la precision: incluye variantes fp16 (173 MB), fp8 E4M3 (88 MB), una cuantizacion dinamica propia llamada yd-q4mf16 (~4,85 bits de media, 60 MB) y q4 (52 MB), con metricas de fidelidad frente al grafo float32 de referencia y de calidad sobre moderacion nsfw-coco. Esto permite desplegar el detector tanto en GPU con TensorRT/CUDA como en CPU o en navegador via WebGPU/WASM con una perdida de fidelidad muy baja.

El repositorio ocupa 0,6 GB, tiene 110 descargas y 0 likes en el momento de la consulta, y se publico el 12 de diciembre de 2026 con actualizacion el 31 de diciembre de 2026. La licencia es "other" bajo el nombre base-model-licence, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) en formato ONNX; familia segun etiquetas del repo, detalle exacto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | fp16, fp8 E4M3 (W8A8), yd-q4mf16 (dinamica, 4,85 bits de media, computo fp16), q4 (4-bit pesos, computo fp32) |
| Idiomas soportados | no disponible |
| Licencia | other (base-model-licence, heredada de doppeltilde/nsfw_image_detector-ONNX) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX de un clasificador de imagenes basado en Vision Transformer, segun las etiquetas `vit` e `image-classification` del repositorio. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, resolucion de entrada ni el dataset de entrenamiento original; tampoco si hubo ajuste con RLHF/DPO (no aplica de forma habitual a clasificadores de vision).

La aportacion tecnica del repositorio es el proceso de cuantizacion y empaquetado: cada componente se distribuye como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes (`*.onnx_data`), y los grafos float32 de referencia no se publican. Se reporta fidelidad (similitud coseno de las salidas frente al grafo float32 sobre entradas reales): 1,000 para fp16 y fp8, 0,998 para yd-q4mf16 y 0,997 para q4. La variante `yd-q4mf16` ("Youni Dynamic") usa 4,85 bits de media con computo float16, mientras que `q4` emplea pesos de 4 bits con computo float32. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Clasificacion de imagenes orientada a deteccion de contenido NSFW (pipeline `image-classification`).
- Ejecucion en multiples entornos mediante ONNX Runtime: Python, C++, C# y transformers.js.
- Soporte en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior para el proveedor WebGPU actual).
- Compatibilidad con aceleracion en GPU via CUDA y TensorRT (la variante fp8 esta pensada para TensorRT/CUDA).
- Empaquetado multi-precision en un solo repositorio para seleccionar la variante segun el hardware.
- No se reportan capacidades de generacion de texto, tool calling, agentes, vision generativa ni audio; es un modelo puramente discriminativo de imagenes.

## Casos de uso

- Moderacion de contenido en plataformas UGC: integracion del grafo q4 o yd-q4mf16 en un servicio backend que clasifica imagenes subidas por usuarios antes de publicarlas, aprovechando el bajo consumo de memoria (187 MB en q4) para escalar en CPU.
- Filtrado en el navegador: uso de yd-q4mf16 o fp16 con onnxruntime-web y WebGPU para prefiltrar imagenes en el cliente antes de enviarlas al servidor, reduciendo coste de red y cumplimiento de privacidad al no subir contenido potencialmente sensible.
- Pipeline de moderacion en GPU de produccion: despliegue de fp8 en TensorRT/CUDA con ~42 imagenes/s y 434 MB de memoria en una RTX 4070 Ti, adecuado para throughput alto en servidores con GPU.
- Aplicaciones de escritorio multiplataforma: carga directa del grafo ONNX desde C# o C++ en herramientas de moderacion local para clientes de mensajeria o galerias.
- Auditoria y curacion de datasets: clasificacion masiva de imagenes en pipelines de investigacion para etiquetar o excluir contenido NSFW antes del entrenamiento de otros modelos.
- Servicios edge o embebidos: ejecucion en CPU con la variante q4 (29,4 imagenes/s en i7-8700K segun el autor) en dispositivos sin GPU dedicada.
- Control parental o filtros en aplicaciones educativas: clasificacion previa de contenido visual en entornos restringidos con requisitos de baja huella de memoria.

## Benchmarks y rendimiento

Metricas publicadas por el autor para cada precision. La calidad se mide sobre moderacion nsfw-coco (porcentaje de acierto) y la fidelidad es la similitud coseno frente al grafo float32. Velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29; fp8 se estima como ganancia sobre fp16 en TensorRT.

| Precision | Tamano | Ejecucion | Calidad (nsfw-coco, %) | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 173 MB | GPU, CPU, WebGPU, WASM | 84,33 | 1,000 | 43,5 img/s (GPU) | 627 MB |
| fp8 | 88 MB | TensorRT, CUDA | 84,50 | 1,000 | 42,0 img/s | 434 MB |
| yd-q4mf16 | 60 MB | GPU, CPU, WebGPU, WASM | 83,33 | 0,998 | 45,5 img/s (GPU) | 445 MB |
| q4 | 52 MB | CPU, WASM | 84,33 | 0,997 | 29,4 img/s | 187 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, metricas de precision/recall por clase o comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 187 MB (q4 en CPU) y 627 MB (fp16 en GPU) segun la tabla del autor; los valores corresponden al proceso en carga ligera y pueden crecer con batches mayores o el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); fp8 requiere TensorRT o CUDA. Cualquier GPU compatible con CUDA/ONNX Runtime deberia poder ejecutar fp16 o fp8; no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, con amplio margen incluso en GPU de gama media, dado que las variantes ocupan menos de 700 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; onnxruntime-web 1.30+ para WebGPU/WASM en navegador; TensorRT para fp8.
- Latencia y throughput: 42-45,5 imagenes/s en GPU (fp8, fp16, yd-q4mf16) y 29,4 imagenes/s en CPU con q4, medidos en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/nsfw_image_detector-ONNX | no disponible (repo 0,6 GB, variantes 52-173 MB) | no aplica | 83,3-84,5 % en nsfw-coco; 29,4-45,5 img/s | other (base-model-licence) | ONNX; 110 descargas |
| doppeltilde/nsfw_image_detector-ONNX (base) | no disponible | no aplica | no disponible | other (base-model-licence) | ONNX en Hugging Face |
| Otros detectores NSFW basados en ViT | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como detector de contenido de OpenNSFW o clasificadores ViT similares; se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Riesgo de falsos positivos y negativos: la calidad reportada sobre nsfw-coco es 83,3-84,5 %, lo que deja un margen de error significativo; no se publican por clase ni matrices de confusion.
- Sesgos: no se documenta la composicion del dataset de entrenamiento ni sesgos demograficos o culturales; el clasificador puede comportarse peor en contenido fuera de distribucion.
- Restricciones de licencia: la licencia es "other" bajo base-model-licence, heredada del modelo base; no se detallan los terminos para uso comercial en el repositorio y debe consultarse el enlace de la licencia del modelo base antes de un despliegue en produccion.
- Precisasiones: el grafo float32 de referencia no se publica, por lo que no es posible reproducir las metricas de fidelidad sin acceso al original; fp8 solo es utilizable en TensorRT/CUDA, y q4 esta limitado a CPU/WASM.
- Navegador: con la importacion simple de onnxruntime-web (proveedor WebGPU antiguo) las capas de 8 bits (yd-q4mf16) no cargan y algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`.
- Contenido sensible: el modelo esta marcado como "not-for-all-audiences"; su uso debe ir acompanado de politicas de moderacion y revision humana en aplicaciones donde las consecuencias de un error sean relevantes.
- Uso de memoria variable: las cifras de memoria corresponden a carga ligera; batches grandes o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nsfw_image_detector-ONNX
- Modelo base: https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
- Licencia (enlace indicado en la model card): https://huggingface.co/doppeltilde/nsfw_image_detector-ONNX
- ONNX Runtime: no disponible en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
