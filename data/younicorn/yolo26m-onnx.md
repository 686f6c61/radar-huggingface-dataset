# Younicorn/yolo26m-ONNX

## Resumen

yolo26m-ONNX es la conversión a formato ONNX del modelo de detección de objetos yolo26m, publicado por el usuario Younicorn. Se trata de un repositorio de grafos ONNX que empaqueta distintas precisiones numéricas del modelo original de Ultralytics, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin depender del framework de origen. El repositorio se distribuye con licencia AGPL-3.0, heredada del modelo base de Ultralytics.

El modelo resuelve la necesidad de desplegar un detector de objetos en entornos donde PyTorch no está disponible o no es deseable, aprovechando el ecosistema de ONNX Runtime para ejecución en GPU, CPU y WebGPU. La información publicada es muy escasa: el repositorio figura con 0 GB de tamaño, 0 descargas y sin pipeline declarado, y la model card solo documenta una precisión (`fp16`). No se especifican parámetros totales, longitud de contexto ni idiomas, ya que no se trata de un modelo de lenguaje sino de un modelo de visión por computador.

La relevancia actual del artefacto es fundamentalmente práctica: ofrece un grafo ONNX cuantizado a `fp16` con métricas medidas sobre un conjunto de validación COCO, lo que permite evaluar su idoneidad para despliegues de detección en producción con hardware de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos de la familia YOLO de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | `fp16` (float16 en pesos y cómputo); el resto de precisiones no se publican |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base yolo26m más allá de su pertenencia a la familia YOLO de Ultralytics, orientada a detección de objetos. La model card no detalla el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO, algo por otra parte impropio de un detector visual.

Lo que sí documenta el autor es el proceso de conversión: los grafos float32 sirven de referencia y no se publican, y a partir de ellos se generan las variantes de precisión. Las variantes que perdían calidad fueron eliminadas y no se listan. El repositorio organiza los artefactos como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes.

## Capacidades

- Detección de objetos sobre imágenes, evaluada sobre el conjunto de validación COCO.
- Ejecución mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en GPU y en WebGPU según la precisión.
- Carga directa de grafos ONNX con pesos externos, sin necesidad de PyTorch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por no tratarse de un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, visión generativa o audio.

## Casos de uso

- Despliegue de detección de objetos en aplicaciones de escritorio: el grafo ONNX `fp16` puede cargarse desde C++ o C# con ONNX Runtime, lo que facilita integrar detección en aplicaciones nativas sin arrastrar una dependencia de PyTorch.
- Detección en el navegador: la precisión `fp16` declara compatibilidad con WebGPU, lo que permite ejecutar el modelo en clientes web mediante transformers.js para tareas como moderación de imágenes o etiquetado en el cliente.
- Procesamiento por lotes en servidores con GPU de gama media: con 441 MB de VRAM y 35,4 items/s medidos en una RTX 4070 Ti, encaja en pipelines de análisis de imágenes donde el coste por elemento importa más que la latencia por petición.
- Prototipado rápido de sistemas de visión: al estar disponible como ONNX, se puede validar el modelo en distintos runtimes y hardware antes de comprometerse con un stack de producción.
- Sistemas embebidos o de borde con aceleración GPU: el tamaño reducido del grafo `fp16` (41 MB) permite incluirlo en imágenes de contenedor ligeras o en dispositivos con memoria limitada.
- Evaluación comparativa de precisión: las métricas de fidelidad respecto a float32 (similitud coseno) permiten decidir si la pérdida de calidad de `fp16` es aceptable para un dominio concreto antes de adoptarlo.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la precisión `fp16`, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Metrica | Valor |
|---|---|
| Tamano del grafo | 41 MB |
| Ejecucion | GPU, WebGPU |
| Deteccion coco-val (f1) | 74,58 % |
| Deteccion coco-val-agreement | 92,70 % |
| Velocidad | 35,4 items/s |
| VRAM | 441 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 441 MB con la precisión `fp16` según la medición del autor.
- GPU de referencia en las pruebas: NVIDIA RTX 4070 Ti (12 GB).
- Cabe holgadamente en cualquier GPU de consumo con al menos 1 GB de VRAM libre; también se declara ejecución en WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) con backend CUDA o WebGPU; no se documentan otros runners.
- Throughput medido: 35,4 items/s en la configuración de referencia; no se publican datos de latencia por elemento ni métricas en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de detección comparables (por ejemplo, otras variantes de la familia YOLO u otros detectores convertidos a ONNX) que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La información publicada es mínima: no se detallan parámetros, arquitectura interna ni composición del entrenamiento, lo que dificulta evaluar el modelo con rigor.
- Solo se publica la precisión `fp16`; las variantes que perdían calidad fueron retiradas, de modo que no hay alternativas de mayor o menor precisión disponibles en el repositorio.
- El repositorio figura con 0 GB de tamaño y 0 descargas, lo que sugiere que los artefactos podrían no estar efectivamente alojados o que el repositorio es reciente; conviene verificar la integridad de los ficheros antes de usarlo en producción.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red puede exigir la publicación del código fuente derivado; es necesario revisar el cumplimiento legal antes de integrarlo.
- No se documentan sesgos del modelo base, riesgos de alucinación (no aplica a detección) ni limitaciones de idioma; al ser un detector visual, los sesgos relevantes serían los del dataset COCO y los del modelo original de Ultralytics.
- Las métricas de velocidad y VRAM provienen de una única GPU y una única versión de ONNX Runtime, por lo que no son extrapolables sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26m-ONNX
- Modelo base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26m.pt
