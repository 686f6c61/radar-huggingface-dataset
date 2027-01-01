# Younicorn/rtdetr-x-ONNX

## Resumen
`rtdetr-x-ONNX` es un repositorio de grafos ONNX derivados de RT-DETR-X, un modelo transformer de detección de objetos en tiempo real publicado originalmente por Ultralytics/Baidu. El repositorio, creado por el usuario Younicorn, empaqueta varias precisiones (fp16 e int16) en una única estructura de directorios `onnx/{componente}_{precision}.onnx` con pesos externos, de modo que cualquier runtime compatible con ONNX Runtime puede cargarlos directamente.

El modelo resuelve la tarea de detección de objetos (bboxes y clases) sin necesidad de post-procesado tipo NMS, ya que RT-DETR emplea un decodificador DETR con consultas aprendidas. La relevancia práctica está en la portabilidad: los grafos están cuantizados y verificados frente al grafo float32 de referencia, lo que permite ejecutarlos en CPU, GPU, NPU, WebGPU y WASM con pérdidas de fidelidad medidas (coseno 0,993).

El repositorio pesa 0,6 GB en total y está bajo licencia AGPL-3.0, heredada del modelo original `rtdetr-x.pt` de Ultralytics. No incluye los grafos float32, que se usan solo como referencia interna.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (transformer de detección de objetos en tiempo real, sin NMS) |
| Parametros totales | no disponible (no se declara el recuento en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | fp16 (pesos y cómputo float16); int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase dependen del dataset COCO) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un grafo por componente y precisión |
| Tamano del repositorio | 0,6 GB |
| Tarea (pipeline) | object-detection |
| Libreria | onnx |

## Arquitectura y entrenamiento
RT-DETR es un detector basado en transformer que elimina el NMS clásico de los detectores de una etapa mediante un decodificador con consultas de objeto (object queries). El repositorio no aporta detalles propios de entrenamiento: se limita a exportar el checkpoint `rtdetr-x.pt` de Ultralytics a ONNX en dos precisiones.

Las precisiones publicadas son `fp16` (pesos y cómputo float16, 133 MB por programa) e `int16` (activaciones int16 y pesos int8, A16W8, 236 MB por programa). Según la model card, las variantes que perdían calidad o no aportaban ganancia se eliminaron y no se listan; los grafos float32 son la referencia y no se publican. La fidelidad reportada frente a float32 es de 0,993 (similitud coseno) en ambas precisiones, evaluada sobre entradas reales.

## Capacidades
- Detección de objetos en imágenes: salida de cajas delimitadoras y clases en formato COCO.
- Inferencia sin NMS: el decodificador DETR produce directamente el conjunto de detecciones.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Soporte en navegador: WebGPU con `onnxruntime-web/webgpu` 1.30 o superior; WASM desde cualquiera de las dos importaciones.
- Ejecución en NPU y WebNN con la variante `int16`.
- No incluye capacidades de generación de texto, tool calling, agentes ni multimodalidad conversacional.

## Casos de uso
- Detección en el navegador sin backend: cargando el grafo `fp16` con `onnxruntime-web/webgpu` (1.30+) se pueden procesar imágenes en cliente para etiquetado, privacidad por diseño o aplicaciones de cámara web.
- Procesado en CPU de servidor: la variante `int16` (A16W8) está pensada para CPU y NPU, útil en despliegues sin GPU donde el coste por inferencia importa más que la latencia.
- Integración en pipelines de C++ o C#: al ser ONNX estándar, se puede enlazar directamente desde aplicaciones de escritorio o servicios .NET sin dependencias de Python.
- Automatización de control de calidad industrial: detección de piezas o defectos en imágenes fijas con un modelo RT-DETR-X de alta precisión, ejecutado en GPU local (se midieron 31,1 imágenes/s en una RTX 4070 Ti en fp16).
- Análisis de imágenes en dispositivos con NPU: la precisión `int16` está marcada como compatible con NPU y WebNN, adecuada para SoCs con acelerador de IA.
- Prototipado rápido con transformers.js: carga directa en aplicaciones JavaScript/TypeScript para demos de detección sin infraestructura de servidor.

## Benchmarks y rendimiento
Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (COCO-val) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 133 MB | GPU, CPU, WebGPU, WASM | f1 66,85 % · acuerdo 99,37 % | 0,993 | 31,1 imágenes/s (GPU) | 491 MB |
| `int16` | 236 MB | NPU, CPU, WebNN, WASM | f1 67,05 % · acuerdo 98,48 % | 0,993 | no medido | no medido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware
- VRAM: en `fp16` el proceso consume 491 MB con carga ligera según la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU NVIDIA con CUDA y soporte de float16 debería ejecutar `fp16`. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con 491 MB de memoria en `fp16` cabe en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C API), `onnxruntime-web` (WebGPU 1.30+ o WASM), WebNN y ejecución en NPU para `int16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Throughput: 31,1 imágenes/s en GPU con `fp16`. Para `int16` no se publicaron datos de velocidad ni memoria.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rtdetr-x-ONNX` | no disponible | imagen (resolución no declarada) | f1 66,85 % COCO-val (`fp16`), 67,05 % (`int16`) | AGPL-3.0 | ONNX en HF |
| RT-DETR-X original (Ultralytics, `rtdetr-x.pt`) | no disponible | imagen | referencia float32 (fidelidad 0,993 de las variantes) | AGPL-3.0 | PyTorch `.pt` |
| Otros detectores ONNX de la misma familia | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone en la información proporcionada de datos comparativos frente a YOLO, DETR u otros detectores.

## Limitaciones y advertencias
- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial cerrado puede requerir licencia alternativa de Ultralytics.
- Solo se publican dos precisiones (`fp16` e `int16`); no hay versión float32 disponible en el repositorio.
- La variante `int16` no tiene mediciones publicadas de velocidad ni memoria, por lo que su rendimiento en producción debe validarse.
- En navegador, la model card advierte de que la importación `onnxruntime-web` simple (no `/webgpu`) usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Las métricas de velocidad y memoria se midieron con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- El modelo depende de las etiquetas de clase del dataset de entrenamiento (COCO en las métricas); no se documentan clases personalizadas ni fine-tuning incluido.
- Riesgo de sesgos y alucinaciones: no se documenta análisis de sesgos ni robustez fuera del dominio COCO; las métricas son únicamente sobre COCO-val.
- No se declaran idiomas ni capacidades de texto; cualquier aplicación multilingüe debe resolverse fuera del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/Younicorn/rtdetr-x-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-x.pt
