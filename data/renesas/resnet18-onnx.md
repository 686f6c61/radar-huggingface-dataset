# Renesas/ResNet18-ONNX

## Resumen

ResNet18-ONNX es la exportación del modelo ResNet-18 publicada por el ONNX Model Zoo en su versión v1.7, redistribuida por Renesas para su plataforma R-Car X5H. Se trata de una red neuronal convolucional residual (ResNet) de 11,7 millones de parámetros entrenada para clasificación de imágenes en las 1000 clases de ImageNet ILSVRC2012. No es un modelo de lenguaje: es un clasificador de imágenes clásico de visión por computador.

La relevancia de esta ficha no reside en la arquitectura, bien conocida desde 2015, sino en el empaquetado para hardware específico. Renesas distribuye el ONNX en FP32 que su toolchain MWMX convierte automáticamente a INT8 en tiempo de compilación, sin necesidad de un paso de cuantización separado por parte del usuario. El objetivo es ejecutar inferencia sobre la NPU NPX6-48K integrada en el SoC R-Car X5H, orientado a automoción y sistemas embebidos.

El repositorio incluye latencias medidas en silicio real mediante hardware-in-the-loop (HIL) y resultados de precisión sobre un subconjunto de 1.000 imágenes. Es un artefacto de despliegue para un target concreto, no un modelo de propósito general: fuera del ecosistema Renesas X5H su utilidad se reduce al ONNX estándar que cualquiera puede obtener directamente del ONNX Model Zoo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | 11,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | FP32 en origen; INT8 automatico en compilacion (MWMX); Q/DQ insertados por el EP de ONNX Runtime |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32) |
| Tarea | Clasificacion de imagenes, 1000 clases (ImageNet ILSVRC2012) |
| Modelo base | onnxmodelzoo/resnet18-v1-7 |
| Hardware objetivo | Renesas R-Car X5H con NPU NPX6-48K |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

ResNet-18 es una CNN con conexiones residuales (skip connections) que resuelven el problema de degradación en redes profundas. Consta de 18 capas con pesos organizadas en bloques residuales básicos, seguidos de una capa fully connected de 1000 salidas. La entrada estándar es una imagen RGB de 224x224 píxeles. El modelo fue entrenado originalmente sobre ImageNet ILSVRC2012 (1,28 millones de imágenes de entrenamiento, 1000 clases) y esta exportación concreta proviene del ONNX Model Zoo v1.7.

No se dispone de información en la model card sobre el proceso de entrenamiento, la composición exacta del dataset, ni sobre técnicas de aumento de datos o regularización empleadas. Tampoco se documenta ningún ajuste fino posterior por parte de Renesas: el artefacto es una redistribución del export del ONNX Model Zoo con un pipeline de compilación específico para la NPU NPX6. La innovación técnica relevante no está en el modelo sino en el flujo de despliegue: el toolchain MWMX realiza el auto-cast de FP32 a INT8 en tiempo de compilación y particiona el grafo entre NPU y CPU (49 de 50 nodos ejecutan en NPU, el 98 %).

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet (objetos, animales, escenas, utensilios, etc.).
- Inferencia de baja latencia sobre NPU: 1,56 ms con 1 core y 1,30 ms con 12 cores mediante el runtime MWMX nativo.
- Ejecución mediante ONNX Runtime con el Execution Provider de Renesas: 2,11 ms (1 core) y 1,73 ms (12 cores), con throughput de 473 y 578 fps respectivamente.
- Fallback automático a CPU para los nodos no soportados por la NPU (1 nodo de 50 en este grafo).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generativa: es un clasificador discriminativo.
- No dispone de modo thinking, audio ni vídeo.

## Casos de uso

- Inspección visual en línea de fabricación: clasificar piezas o productos en cadenas de montaje usando la latencia sub-2 ms del modelo sobre la NPU del X5H, integrado en el propio SoC sin necesidad de un acelerador externo.
- Detección de defectos en automoción: el R-Car X5H está orientado a vehículos, y un clasificador de 11,7 M de parámetros cabe en el presupuesto térmico y de potencia de un módulo embebido para tareas de verificación visual en cabina o en el proceso de producción.
- Clasificación de imágenes en sistemas de vigilancia y tráfico: el throughput de 578 fps con 12 cores permite procesar múltiples flujos de cámara en tiempo real en un único SoC.
- Preprocesado para pipelines de visión más complejos: usar ResNet-18 como extractor de características o clasificador de primera etapa antes de un modelo mayor, aprovechando su bajo coste computacional.
- Prototipado y validación de la cadena de herramientas MWMX: sirve como referencia para verificar que el flujo ONNX → compilación → NPU funciona correctamente antes de desplegar modelos propios.
- Clasificación de imágenes médicas o industriales de dominio específico tras fine-tuning: al ser Apache 2.0 y ONNX estándar, se puede reentrenar la cabeza de clasificación y recompilar para la NPU.
- Benchmarking de hardware: comparar el rendimiento de la NPX6 frente a otras NPU o GPU embebidas usando una carga de trabajo de referencia bien conocida.

## Benchmarks y rendimiento

Latencia y throughput medidos en hardware real (R-Car X5H, batch 1, 1 NPU):

| Runtime | Precision | AI cores | Latencia (ms) | Throughput (fps) | Inferencia NPU (ms) | NPU % |
|---|---|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | 1 | 1,561618 | no disponible | no disponible | no disponible |
| MWMX Runtime | INT8 (auto) | 12 | 1,295733 | no disponible | no disponible | no disponible |
| ONNX Runtime + Renesas EP | INT8 (auto) | 1 | 2,114 | 473 | 1,476 | 69,8 % |
| ONNX Runtime + Renesas EP | INT8 (auto) | 12 | 1,729 | 578,4 | 0,799 | 46,2 % |

Partición del grafo en ONNX Runtime: 50 nodos totales, 49 en NPU (98 %) y 1 en CPU con Q/DQ insertados (2 %).

Precisión (evaluada sobre un subconjunto de 1.000 imágenes, no sobre el conjunto de validación completo):

| Runtime / Precision | Top-1 | Top-5 |
|---|---|---|
| CPU EP, FP32 (referencia) | 68,5 % | 90,1 % |
| Renesas EP + CPU EP, INT8, v2.1.0 | 71,4 % | 89,7 % |

La model card advierte explícitamente que la latencia con 12 cores no siempre es inferior a la de 1 core en modelos pequeños, porque el overhead del lado de la CPU domina el tiempo total. También señala que los resultados de este repositorio no deben compararse con los de ResNet50-ONNX, que corresponde a otra versión del export (v1.12).

## Requisitos de hardware

- Hardware imprescindible para el flujo documentado: placa Renesas R-Car X5H con NPU NPX6-48K, runtime MWMX y CLI de Hugging Face para descargar los pesos.
- El modelo no está pensado para ejecutarse en GPU de consumo; la model card no documenta despliegue en CUDA, ROCm ni Metal.
- Alternativa fuera del ecosistema Renesas: el ONNX FP32 puede ejecutarse en cualquier runtime compatible con ONNX (ONNX Runtime, OpenVINO, TensorRT) sobre CPU o GPU, pero sin las optimizaciones ni las latencias reportadas.
- VRAM estimada: no disponible en la model card. Por tamaño (11,7 M de parámetros), el modelo en FP32 ocupa aproximadamente 47 MB y en INT8 unos 12 MB, cantidades que caben holgadamente en cualquier GPU de consumo; esta estimación se deriva del recuento de parámetros, no de una medición publicada.
- Opciones de despliegue documentadas: runtime MWMX nativo y ONNX Runtime con el Renesas Execution Provider (v2.1.0, MWMX 2.2 ENG4). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia: 1,30-1,56 ms con MWMX y 1,73-2,11 ms con ONNX Runtime, según el número de cores y el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet18-ONNX (este repo) | 11,7 M | imagen 224x224 | 68,5 % FP32 / 71,4 % INT8 (subconjunto 1k) | Apache 2.0 | Hugging Face; optimizado para NPX6 del X5H |
| ResNet50-ONNX (Renesas) | no disponible | imagen 224x224 | no disponible | Apache 2.0 | Hugging Face; export ONNX Model Zoo v1.12, no comparable con este |
| ResNet34-ONNX (Renesas) | no disponible | imagen 224x224 | no disponible | Apache 2.0 | Hugging Face; mismo export v1.7 |
| ResNet101-ONNX (Renesas) | no disponible | imagen 224x224 | no disponible | Apache 2.0 | Hugging Face; mismo export v1.7 |
| ResNet152-ONNX (Renesas) | no disponible | imagen 224x224 | no disponible | Apache 2.0 | Hugging Face; mismo export v1.7 |

Los repositorios hermanos de Renesas (ResNet34, ResNet101 y ResNet152) comparten el export v1.7 y el mismo target hardware, por lo que son las alternativas naturales cuando se necesita más capacidad a costa de mayor latencia. La model card no proporciona cifras de precisión ni latencia para esos modelos, así que la comparación cuantitativa no es posible con los datos disponibles.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet: no genera texto, no razona y no responde a instrucciones. Cualquier uso fuera de clasificación de imágenes es inadecuado.
- La precisión reportada se midió sobre un subconjunto de 1.000 imágenes, no sobre el conjunto de validación completo de ImageNet; los valores no son directamente comparables con cifras publicadas sobre el conjunto completo.
- El resultado INT8 (71,4 % Top-1) supera al FP32 de referencia (68,5 %) en el subconjunto evaluado, lo que sugiere variabilidad estadística por el tamaño reducido de la muestra; no debe interpretarse como una mejora real de precisión.
- La resolución de entrada no está confirmada en la model card (aparece como TBD), lo que impide reproducir exactamente el benchmark sin consultar el export original.
- La latencia con 12 cores no siempre mejora respecto a 1 core en modelos pequeños por el overhead de CPU; conviene medir en la configuración real de despliegue.
- No se documentan sesgos del modelo. Al estar entrenado sobre ImageNet, hereda los sesgos de representación y las confusiones típicas de ese dataset.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB en los metadatos; conviene verificar la integridad de los artefactos antes de usarlo en producción.
- No se han publicado resultados de benchmarks de precisión sobre el conjunto completo de validación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/ResNet18-ONNX
- Modelo base en Hugging Face: https://huggingface.co/onnxmodelzoo/resnet18-v1-7
- Repositorio ONNX Model Zoo: https://github.com/onnx/models
- Repositorio hermano ResNet50-ONNX: https://huggingface.co/Renesas/ResNet50-ONNX
- Repositorio hermano ResNet34-ONNX: https://huggingface.co/Renesas/ResNet34-ONNX
- Repositorio hermano ResNet101-ONNX: https://huggingface.co/Renesas/ResNet101-ONNX
- Repositorio hermano ResNet152-ONNX: https://huggingface.co/Renesas/ResNet152-ONNX
- Renesas Electronics (sitio corporativo): https://www.renesas.com/en
- Renesas Electronics en Wikipedia: https://en.wikipedia.org/wiki/Renesas_Electronics
