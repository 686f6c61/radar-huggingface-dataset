# Younicorn/rf-detr-seg-xlarge-ONNX

## Resumen

`Younicorn/rf-detr-seg-xlarge-ONNX` es una conversión a ONNX del modelo de segmentación de instancias `Roboflow/rf-detr-seg-xlarge`, publicada por el usuario Younicorn. El repositorio agrupa en un único espacio hasta cinco precisiones numéricas distintas (fp32, fp16, int16, int8 y q8) del mismo grafo, con los pesos externos almacenados en ficheros `*.onnx_data`. El objetivo es facilitar el despliegue del modelo en entornos muy diversos: GPU con CUDA o WebGPU, CPU con WASM, NPU o aceleradores TensorRT y WebNN.

El modelo original pertenece a la familia RF-DETR de Roboflow, un detector y segmentador basado en la arquitectura DETR (transformer con matching bipartito) que añade una rama de máscaras para segmentación de instancias. La conversión a ONNX mantiene la fidelidad semántica del modelo base con respecto a la versión float32: 0.986 para fp16, 0.977 para int16, 0.964 para q8 y 0.855 para int8 (medido como similitud coseno de las salidas).

Es relevante ahora porque ofrece un abanico de precisiones optimizadas con tamaños que van desde los 139 MB en fp32 hasta los 39 MB en q8, lo que permite ejecutar el segmentador en navegador (con `onnxruntime-web` 1.30 o superior) o en hardware sin GPU dedicada, manteniendo curvas de velocidad y memoria documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DETR (RF-DETR) con cabeza de segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32, fp16, int16 (W8A16), int8 (W8A8 estático), q8 (int8 dinámico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Librería | onnx (ONNX Runtime) |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | image-segmentation (instance-segmentation) |
| Modelo base | Roboflow/rf-detr-seg-xlarge |
| Precisión de referencia | fp32 (139 MB) |
| Precisión más pequeña | q8 (39 MB) |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-xlarge` es un DETR con backbone CNN-vision-transformer híbrido y un decodificador transformer que realiza detección conjunta de cajas y máscaras de instancia. La variante "seg" extiende la cabeza de detección con una rama de segmentación similar a Mask2Former, capaz de producir máscaras por instancia a partir de los embeddings del decodificador. Al ser un modelo de la familia RF-DETR, su entrenamiento combina grandes volúmenes de datos anotados con aumento de datos y supervisión densa, pero la model card no proporciona el detalle del conjunto de entrenamiento ni el número de tokens o imágenes utilizados.

La conversión a ONNX no modifica la arquitectura ni reentrena pesos: produce un grafo equivalente exportado desde la versión float32 de referencia y, a partir de él, versiones cuantizadas. Las precisiones generadas y su fidelidad respecto a fp32 son las siguientes: fp16 (similitud coseno 0,986), int16 (0,977), q8 (0,964) e int8 (0,855). La cuantización int16 usa activaciones int16 y pesos int8 (A16W8), la int8 es estática W8A8 y q8 es int8 dinámico. Variantes que perdieron calidad o no aportaron nada se eliminaron antes de publicar el repositorio.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto con sus cajas delimitadoras correspondientes.
- Detección de objetos: hereda la cabeza de detección del DETR original (clases y cajas).
- Ejecución multiplataforma: los grafos ONNX se pueden cargar desde Python, C++, C#, `onnxruntime-web` y otros runtimes compatibles.
- Ejecución en navegador: soporta WebGPU (con `onnxruntime-web` ≥ 1.30 y el import `onnxruntime-web/webgpu`) y WASM.
- Aceleración en hardware especializado: variantes int8 compatibles con TensorRT, WebNN y NPU.
- Modo CPU: las variantes q8 e int8 están pensadas para ejecución en CPU sin GPU.
- No es un modelo de texto: no ofrece generación de lenguaje, tool calling ni razonamiento multilingüe.

## Casos de uso

- Segmentación de objetos en imágenes aéreas o de satélite: el modelo produce máscaras por instancia que se pueden integrar en pipelines de teledetección para inventariar edificios, vehículos o superficies agrícolas.
- Control de calidad industrial en línea: usar la variante fp16 en GPU para segmentar piezas en cintas transportadoras y detectar defectos con umbrales por máscara.
- Análisis de imágenes médicas o de laboratorio: las máscaras por instancia permiten contar y medir células u objetos en placas, siempre que el dominio esté dentro de la distribución de entrenamiento del modelo base.
- Aplicaciones web en el navegador: emplear la variante q8 o int8 con `onnxruntime-web` y WebGPU/WASM para segmentar imágenes en cliente sin enviar datos al servidor; útil en herramientas de edición fotográfica o anotación.
- Sistemas de visión en dispositivos sin GPU dedicada: desplegar int8 o q8 sobre CPU o NPU (por ejemplo, en equipos industriales o de vigilancia) para reducir el consumo de memoria (352 MB para int8, 407 MB para q8) y el coste energético.
- Automatización de anotación de datasets: usar la variante fp32 como modelo docente que propone máscaras iniciales para que un revisor humano las valide, acelerando la creación de datasets de segmentación.
- Segmentación interactiva en herramientas de robótica: combinar las máscaras con detecciones para guiar la pinza o el brazo en tareas de pick-and-place en tiempo real (36,7 ejecuciones/s en fp32 y 47,8 ejecuciones/s en fp16 con RTX 4070 Ti).
- Análisis de escenas urbanas o de tráfico: detección y segmentación conjunta de peatones, vehículos y mobiliario urbano en pipelines de videovigilancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, IoU, etc.) sobre datasets estándar en la información disponible. La model card sí ofrece medidas de fidelidad respecto al grafo float32 y de rendimiento en hardware concreto:

| Precisión | Tamaño | Plataformas | Fidelidad (coseno a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 139 MB | GPU, CPU, WebGPU, WASM | referencia | 36,7 ejecuciones/s (GPU) | 1.191 MB |
| fp16 | 70 MB | GPU, CPU, WebGPU, WASM | 0,986 | 47,8 ejecuciones/s (GPU) | 691 MB |
| int16 | 45 MB | NPU, CPU, WebNN, WASM | 0,977 | no disponible | no disponible |
| int8 | 45 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,855 | 0,96 ejecuciones/s (CPU) | 352 MB |
| q8 | 39 MB | CPU, WASM | 0,964 | 0,72 ejecuciones/s (CPU) | 407 MB |

Las medidas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: la GPU con CUDA y la CPU para las precisiones destinadas a ella. Una "ejecución" corresponde a una llamada de todos los componentes del pipeline sobre entradas grabadas. La memoria es la del proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.

## Requisitos de hardware

- Memoria del proceso en inferencia: 1.191 MB en fp32, 691 MB en fp16, 352 MB en int8, 407 MB en q8.
- Tamaño del modelo en disco: entre 139 MB (fp32) y 39 MB (q8).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA puede ejecutar fp32, fp16, int8 o q8; las pruebas del autor se hicieron con una RTX 4070 Ti de 12 GB. No se documentan requisitos mínimos de VRAM, pero con 1,2 GB de memoria de proceso las variantes caben en GPUs de consumo (RTX 20/30/40 y equivalentes) y en GPUs integradas modernas.
- Ejecución en CPU: viable con int8 (0,96 ejecuciones/s) y q8 (0,72 ejecuciones/s) en un Intel i7-8700K; no está pensada para uso en tiempo real en CPU.
- Aceleradores especializados: int8 es compatible con TensorRT, NPU y WebNN; int16 está orientada a NPU, CPU, WebNN y WASM.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; con el import `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]` se usa el proveedor WebGPU moderno. Algunos grafos fp16 dan resultados incorrectos con el import más antiguo `onnxruntime-web`.
- Frameworks de despliegue: ONNX Runtime (Python, C++, C#, JS/WASM), TensorRT para int8, WebNN y NPU.
- Latencia y throughput documentados: 36,7 ejecuciones/s en fp32 con GPU; 47,8 ejecuciones/s en fp16 con GPU; 0,96 ejecuciones/s en int8 y 0,72 en q8 con CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xlarge-ONNX | Segmentación de instancias (ONNX) | no disponible | imagen (resolución no disponible) | Apache 2.0 | Hugging Face (0,9 GB, 5 precisiones) | 47,8 ejec/s en fp16 en RTX 4070 Ti |
| Roboflow/rf-detr-seg-xlarge | Segmentación de instancias (modelo original) | no disponible | imagen | Apache 2.0 | Hugging Face | no disponible en la información dada |
| Otros DETR con rama de máscara (por ejemplo Mask2Former) | Segmentación de instancias | no disponible en la información dada | imagen | no disponible en la información dada | no disponible en la información dada | no disponible |

El único modelo comparable documentado aquí es el original `Roboflow/rf-detr-seg-xlarge`, del que esta conversión hereda arquitectura y licencia. La diferencia clave está en los formatos de despliegue (ONNX multiplataforma frente a PyTorch) y en la disponibilidad de cuantizaciones. No se han podido comparar métricas de calidad con alternativas de otras familias porque la información proporcionada no incluye resultados de benchmarks.

## Limitaciones y advertencias

- El modelo solo procesa imágenes: no es válido para tareas de texto, audio ni vídeo directo (habría que procesar fotogramas uno a uno).
- La cuantización int8 reduce la fidelidad a 0,855 respecto a fp32: en aplicaciones donde la precisión de máscara sea crítica conviene usar fp16 (0,986) o fp32.
- No se han publicado métricas de calidad (mAP, IoU) sobre datasets de referencia, por lo que no se puede cuantificar la pérdida real de precisión respecto al modelo original.
- La fidelidad se midió como similitud coseno de salidas sobre entradas reales; una similitud cercana a 1 no garantiza que la máscara segmentada sea visualmente idéntica.
- La variante fp16 presenta fallos en el import antiguo `onnxruntime-web`: si se despliega en navegador hay que usar `onnxruntime-web/webgpu` 1.30 o posterior.
- El modelo hereda los sesgos y limitaciones de dominio del dataset de entrenamiento de `Roboflow/rf-detr-seg-xlarge`, que la model card no describe.
- En CPU el rendimiento es de menos de una ejecución por segundo (0,72–0,96 ej/s), insuficiente para tiempo real en vídeo.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribución originales.
- Las memorias indicadas corresponden a carga ligera; con batch mayor o el pool por defecto de ONNX Runtime el consumo crece significativamente.
- Idiomas soportados y parámetros totales no están disponibles en la información pública del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xlarge
- Documentación de `onnxruntime-web` (WebGPU y WASM, versión 1.30 o superior): no disponible en la información proporcionada
- Paper de RF-DETR / DETR: no disponible en la información proporcionada
- Repositorio de código del modelo base: no disponible en la información proporcionada
