# Younicorn/yolo26s-ONNX

## Resumen

yolo26s-ONNX es un repositorio de grafos ONNX derivados del modelo de detección de objetos yolo26s, publicado por el usuario Younicorn en Hugging Face. El modelo original forma parte de la familia YOLO mantenida por Ultralytics y se distribuye a través de sus releases de assets en GitHub. Este repositorio no entrena un modelo nuevo: convierte los pesos originales a formato ONNX para permitir su ejecución en cualquier runtime compatible con ONNX Runtime, incluyendo Python, C++, C# o transformers.js.

La relevancia del repositorio radica en la portabilidad: al publicar el grafo en formato ONNX con pesos externos, el modelo puede desplegarse en entornos donde no se dispone de PyTorch ni de las dependencias de Ultralytics. La model card documenta únicamente una precisión publicada, fp16, con métricas medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y backend CUDA.

El tamaño del repositorio indicado en Hugging Face es de 0.0 GB y las descargas e interacciones registradas son cero, lo que sugiere un artefacto recién creado y con escasa validación comunitaria. No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas, ya que se trata de un modelo de visión por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de objetos de la familia YOLO; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (unica precision publicada); el autor indica que las variantes que perdian calidad fueron eliminadas |
| Idiomas soportados | no disponible (no aplica a un modelo de deteccion visual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original yolo26s ni su proceso de entrenamiento. Se trata de un modelo de detección de objetos de la familia YOLO distribuido por Ultralytics, cuyo checkpoint de referencia se publica como `yolo26s.pt` en los assets de GitHub de la organización. El repositorio de Younicorn se limita a exportar ese checkpoint a grafos ONNX, organizados como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes.

No se especifican en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino con RLHF o DPO (lo cual, por otra parte, no resulta habitual en modelos de detección). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El único detalle técnico aportado es que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones, y que esos grafos float32 no se publican.

## Capacidades

- Detección de objetos sobre imágenes, evaluada sobre el conjunto coco-val según la model card.
- Ejecución mediante cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js).
- Despliegue en GPU y en WebGPU para la precisión fp16 publicada.
- Inferencia con pesos en fp16 (float16 en pesos y cómputo).
- No se documentan capacidades de segmentación, clasificación, pose, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, al tratarse de un modelo de visión.
- No se documentan capacidades multilingües.

## Casos de uso

- Detección de objetos en pipelines de visión por computador en producción: el grafo ONNX puede cargarse directamente con ONNX Runtime en servicios backend escritos en Python, C++ o C#, sin necesidad de instalar PyTorch ni el paquete Ultralytics.
- Despliegue en navegador mediante WebGPU: la precisión fp16 está marcada como ejecutable en WebGPU, lo que permite integrar la detección en aplicaciones web del lado del cliente con transformers.js u otros runtimes ONNX para JavaScript.
- Prototipado rápido en entornos con GPU de consumo: con 387 MB de VRAM medidos en una RTX 4070 Ti, el modelo cabe holgadamente en tarjetas de gama media y permite iterar sobre datasets propios sin infraestructura dedicada.
- Sistemas de videovigilancia o análisis de imágenes por lotes: la velocidad medida de 36.1 items/s en la configuración de referencia permite procesar flujos moderados de imágenes en una sola GPU.
- Integración en aplicaciones de escritorio o embebidas basadas en C# o C++: al ser un artefacto ONNX estándar, se puede enlazar con ONNX Runtime en aplicaciones nativas sin dependencias de Python.
- Evaluación comparativa de precisión y velocidad entre backends: el repositorio permite medir el rendimiento de un mismo grafo en distintos runtimes (CPU, CUDA, WebGPU) con una única fuente de pesos.
- Automatización de anotación de datasets: el modelo puede preetiquetar imágenes para revisión humana, reduciendo el coste de construcción de datasets propios.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden a la precisión fp16, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y backend CUDA:

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 20 MB | deteccion coco-val: f1 71.28 %; detection coco-val-agreement: agreement 90.70 % | 36.1 items/s | 387 MB |

No se han publicado resultados para otras precisiones ni comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 387 MB en la configuración fp16 medida sobre RTX 4070 Ti.
- GPU de referencia empleada por el autor: NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido consumo de VRAM medido.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript/WebGPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: 36.1 items/s medidos en la configuración de referencia; no se aportan datos de latencia por imagen ni de otros backends.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de detección ni datos de modelos alternativos de la misma familia.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial o la integración en servicios en red puede obligar a liberar el código fuente de la aplicación que lo incorpora. Es imprescindible revisar las implicaciones legales antes de un despliegue en producción.
- Solo se publica la precisión fp16; no hay variantes int8 ni fp32 disponibles en el repositorio, lo que limita el ajuste fino de rendimiento en CPU.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la conversión ni auditar la fidelidad completa respecto al checkpoint original.
- El repositorio muestra cero descargas y cero interacciones, y un tamaño de 0.0 GB registrado, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos del modelo original ni tasas de error por clase o por tipo de imagen; las métricas publicadas son agregadas sobre coco-val.
- No se especifican los parámetros del modelo original ni la versión exacta del checkpoint `yolo26s.pt` empleado, lo que dificulta la trazabilidad.
- Al ser un modelo de detección, no ofrece generación de texto, razonamiento ni soporte multilingüe; cualquier expectativa en ese sentido es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26s-ONNX
- Checkpoint original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26s.pt
