# Younicorn/yolo26x-cls-ONNX

## Resumen

yolo26x-cls-ONNX es una exportación a formato ONNX del modelo de clasificación de imágenes `yolo26x-cls.pt` de Ultralytics, publicada por el usuario Younicorn. El repositorio agrupa en un único paquete las distintas precisiones del grafo (`fp16` y `fp32`), con los pesos externos almacenados junto a cada fichero `.onnx` como `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargarlas directamente sin necesidad de conversión.

El modelo resuelve tareas de clasificación de imagen (no detección ni segmentación, pese al prefijo `yolo`) y está pensado para despliegues ligeros: la variante `fp16` ocupa 59 MB y la `fp32` 119 MB, con un rendimiento medido de 104,8 y 97,2 imágenes por segundo respectivamente sobre una NVIDIA RTX 4070 Ti. Su relevancia radica en que ofrece grafos ya optimizados y verificados por fidelidad numérica frente al original en float32, lo que simplifica la integración en pipelines de inferencia en producción.

La licencia es AGPL-3.0, heredada del modelo original de Ultralytics, lo que condiciona su uso en productos comerciales cerrados. No se dispone de información sobre el dataset de entrenamiento, idiomas ni parámetros del modelo en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes (familia YOLO, variante `-cls`; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de clase no especificadas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados desde el checkpoint `yolo26x-cls.pt` de Ultralytics. La arquitectura subyacente corresponde a la variante de clasificación de la familia YOLO26 en su tamaño `x` (extra large), aunque la model card no detalla capas, número de parámetros ni resolución de entrada. Los grafos se publican en dos precisiones: `fp16` (pesos y cómputo en float16) y `fp32` (referencia en float32), cada uno acompañado de sus ficheros de pesos externos.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo ajuste fino posterior. La model card sí documenta una validación de fidelidad numérica: la salida del grafo `fp16` presenta una similitud coseno del 100,00 % frente al grafo `fp32` sobre entradas reales del conjunto coco-cls, lo que indica que la cuantización a media precisión no degrada la calidad de forma apreciable. Las variantes que perdían calidad o no aportaban ventaja fueron eliminadas del repositorio.

## Capacidades

- Clasificación de imágenes: asigna una clase a cada imagen de entrada.
- Inferencia en múltiples precisiones: `fp16` para máximo rendimiento y `fp32` como referencia de fidelidad.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Aceleración por GPU (CUDA) y ejecución en CPU.
- Procesamiento por lotes (el consumo de memoria crece con el tamaño de batch).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificación de imágenes en servidores de producción: el grafo `fp16` de 59 MB se integra en un servicio ONNX Runtime con CUDA y procesa del orden de 100 imágenes por segundo en una RTX 4070 Ti, adecuado para triaje visual de alto volumen.
- Clasificación en el navegador: la variante `fp16` puede ejecutarse con transformers.js sobre WebGPU o WASM, permitiendo clasificar imágenes en cliente sin enviar datos a un servidor.
- Aplicaciones de escritorio en C++ o C#: cualquier programa con ONNX Runtime carga el grafo directamente, útil para herramientas de organización de fotos o control de calidad en línea de producción.
- Preprocesado en pipelines de visión: usar la clasificación como etapa previa para filtrar o etiquetar imágenes antes de alimentar modelos de detección o segmentación.
- Sistemas embebidos con CPU: la variante `fp32` (119 MB) y la `fp16` pueden ejecutarse en CPU (medido sobre un Intel i7-8700K), útil en dispositivos sin GPU dedicada.
- Validación y benchmarking de despliegues: el repositorio incluye el grafo `fp32` de referencia, lo que permite comparar fidelidad y latencia de otras implementaciones o cuantizaciones frente a una base conocida.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 59 MB | fidelidad 100,00 % (coco-cls) | 104,8 img/s (GPU) | 385 MB |
| fp32 | 119 MB | referencia float32 | 97,2 img/s (GPU) | 569 MB |

No se han publicado resultados de benchmarks comparativos (top-1, top-5, mAP) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 385 MB de memoria de proceso con `fp16` y 569 MB con `fp32` en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor midió sobre RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con margen amplio en cualquier GPU moderna (la huella es inferior a 1 GB).
- También ejecutable en CPU (medido sobre Intel i7-8700K) y en WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Throughput medido: 104,8 img/s (`fp16`) y 97,2 img/s (`fp32`) en GPU. Latencia no reportada de forma explícita.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-cls-ONNX | ONNX | fp16, fp32 | 59 MB / 119 MB | AGPL-3.0 | Hugging Face (Younicorn) |
| yolo26x-cls.pt (Ultralytics) | PyTorch | fp32 | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Otras exportaciones ONNX de YOLO-cls | ONNX | variable | no disponible | AGPL-3.0 | no disponible |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el código fuente de las aplicaciones que distribuyan el modelo o deriven de él, lo que puede impedir su uso en productos comerciales cerrados sin licencia adicional de Ultralytics.
- Modelo de clasificación, no de detección: no localiza objetos ni devuelve cajas; solo asigna una clase global a la imagen.
- No se documentan sesgos, dataset de entrenamiento ni clases soportadas, por lo que no es posible evaluar su comportamiento fuera del dominio de entrenamiento.
- Riesgo de clasificación errónea en imágenes fuera de distribución o con clases no vistas; no hay umbral de confianza documentado.
- La fidelidad del 100,00 % se midió sobre coco-cls; no hay garantía fuera de ese conjunto.
- El repositorio tiene 42 descargas y 0 likes, sin validación externa de la comunidad.
- El autor es un usuario individual (Younicorn), no el equipo oficial de Ultralytics; conviene verificar la integridad de los grafos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-cls.pt
