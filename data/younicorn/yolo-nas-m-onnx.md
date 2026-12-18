# Younicorn/yolo-nas-m-ONNX

## Resumen

Younicorn/yolo-nas-m-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO-NAS-M de deteccion de objetos, publicado por el usuario Younicorn en Hugging Face. El repositorio empaqueta el modelo en dos precisiones (fp32 y fp16) junto con sus pesos externos en formato `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin conversion previa.

El modelo resuelve la tarea de deteccion de objetos sobre imagenes y esta pensado para despliegue ligero en produccion, tanto en GPU como en CPU, WebGPU y WASM. La relevancia de este repositorio es practica: ofrece grafos listos para ejecutar con ONNX Runtime 1.29 o superior, con metricas de calidad, velocidad y memoria medidas por el autor, y con la precision fp16 disponible para reducir el tamano a la mitad (68 MB frente a 136 MB) manteniendo la calidad.

El repositorio tiene un tamano de 0.3 GB y, segun los datos disponibles, registra 82 descargas y 0 likes. Se distribuye bajo licencia AGPL-3.0, heredada del modelo original YOLO-NAS-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-M (detector de objetos de la familia YOLO-NAS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO-NAS de tamano medio (variante M), exportado a grafos ONNX a partir de los pesos oficiales `yolo_nas_m.pt` publicados en los assets de Ultralytics. La model card no detalla la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo etapas de ajuste fino o refuerzo; unicamente indica que los grafos ONNX se generan desde el checkpoint oficial de YOLO-NAS-M.

La innovacion tecnica del repositorio no esta en el modelo sino en el empaquetado: se publican en un mismo repositorio todas las precisiones disponibles (`onnx/{component}_{precision}.onnx`) con sus pesos externos adyacentes, y se documentan metricas medidas en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K, ONNX Runtime 1.29). Las variantes que perdian calidad o no aportaban nada fueron eliminadas, de modo que solo se listan fp32 y fp16. La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico).

## Capacidades

- Deteccion de objetos sobre imagenes con el pipeline `object-detection` de Hugging Face.
- Inferencia en dos precisiones: fp32 (pesos y computo en float32) y fp16 (pesos y computo en float16).
- Ejecucion multiplataforma via ONNX Runtime: GPU con CUDA, CPU, WebGPU y WASM.
- Uso en navegador con `onnxruntime-web` 1.30 o superior; la model card advierte que con la importacion simple `onnxruntime-web` algunos grafos fp16 dan salidas incorrectas y que es necesario importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- Compatibilidad directa con programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni multilingues.

## Casos de uso

- Deteccion de objetos en aplicaciones de escritorio: cargar el grafo ONNX con ONNX Runtime en Python o C++ y ejecutar inferencia sobre fotogramas o imagenes, aprovechando que el repositorio ya incluye pesos externos y no requiere conversion.
- Procesado en navegador con WebGPU: usar `onnxruntime-web/webgpu` (1.30+) para ejecutar el grafo fp16 en el cliente y evitar enviar imagenes a un servidor, con 68 MB de pesos y 367 MB de memoria aproximada en carga ligera.
- Pipelines de vision en servidor con GPU: desplegar el grafo fp32 o fp16 en ONNX Runtime con CUDA sobre una RTX 4070 Ti o superior, donde el autor mide 36.4 imagenes/s (fp32) y 30.3 imagenes/s (fp16).
- Analisis de imagenes en entornos con CPU: ejecutar la precision fp16 disenada para CPU con ONNX Runtime, con un consumo de memoria del proceso de 367 MB en carga ligera.
- Integracion en aplicaciones .NET o C#: consumir el grafo ONNX directamente desde ONNX Runtime para C#, sin dependencias de frameworks de deep learning completos.
- Prototipado rapido de deteccion: usar el grafo fp32 como referencia de calidad (f1 69.57 % en coco-val) para validar resultados antes de pasar a fp16, que mantiene f1 69.62 % con un 99.89 % de acuerdo respecto a fp32 en coco-val-agreement.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 136 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69.57 % | 36.4 imagenes/s (GPU) | 541 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69.62 %; detection coco-val-agreement: acuerdo 99.89 % | 30.3 imagenes/s (GPU) | 367 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales; la memoria es la que ocupa el proceso en carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamano es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: el autor reporta 541 MB de memoria de proceso en carga ligera para fp32 y 367 MB para fp16; no se especifica el reparto exacto entre VRAM y memoria del sistema.
- GPU recomendadas: el entorno de medida es una NVIDIA RTX 4070 Ti de 12 GB con CUDA; por el tamano de los grafos (136 MB y 68 MB) cabe holgadamente en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, incluida la RTX 4070 Ti usada en las mediciones y GPUs de gama inferior por el reducido tamano de los pesos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime con proveedor CUDA, ONNX Runtime Web con WebGPU (1.30+) y WASM.
- Latencia y throughput: 36.4 imagenes/s en GPU para fp32 y 30.3 imagenes/s en GPU para fp16, medidos con ONNX Runtime 1.29 en una RTX 4070 Ti. No se publican latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion disponible. El repositorio solo documenta el propio YOLO-NAS-M en dos precisiones (fp32 y fp16), sin referencias a alternativas como otras variantes de YOLO-NAS, YOLOv8 o YOLO11.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que use el modelo; para uso comercial en productos propietarios conviene revisar el cumplimiento o contactar con el titular de los derechos.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- No se detallan los datos de entrenamiento ni el dominio de las clases detectadas; la unica metrica de calidad es f1 en coco-val.
- En navegador, la importacion simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos fp16 producen salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` (1.30+) y crear la sesion con `executionProviders: ["webgpu"]`.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Las celdas de velocidad y memoria no medidas en las condiciones propias de cada precision aparecen vacias en la tabla del autor.
- El repositorio tiene 0 likes y 82 descargas, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-m-ONNX
- Pesos originales YOLO-NAS-M: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_m.pt
