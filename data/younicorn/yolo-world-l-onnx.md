# Younicorn/yolo-world-l-ONNX

## Resumen

Younicorn/yolo-world-l-ONNX es un repositorio de grafos ONNX derivados de YOLO-World v2 en su variante L (yolov8l-worldv2), un modelo de deteccion de objetos de vocabulario abierto (open-vocabulary detection) desarrollado originalmente por Ultralytics. El repositorio no contiene un modelo linguistico ni un transformer generativo, sino la exportacion del detector YOLO-World a formato ONNX en varias precisiones, empaquetadas en un unico repositorio con pesos externos.

La relevancia del artefacto esta en la portabilidad: cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluyendo despliegue en GPU, WebGPU, wasm y NPU. Se publican cuatro precisiones (fp16, int16, q4f16 y q8f16) con metricas de calidad, velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti de 12 GB.

El modelo base YOLO-World permite deteccion guiada por texto (prompts de clase en lenguaje natural) sin reentrenamiento, lo que lo hace util para pipelines de vision por computador con clases dinamicas. La licencia es AGPL-3.0, heredada del checkpoint original de Ultralytics, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (detector de objetos de vocabulario abierto basado en YOLOv8-L) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16 (pesos 4 bits, computo fp16), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | no disponible (los prompts de clase dependen del tokenizador/encoder de texto del pipeline original) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El artefacto es una exportacion ONNX del checkpoint yolov8l-worldv2.pt publicado por Ultralytics. YOLO-World es un detector de una etapa que combina un backbone y cuello de YOLOv8 con un modulo de vision-lenguaje que permite definir clases mediante prompts de texto en lugar de una cabeza de clasificacion fija. El repositorio organiza los grafos como `onnx/{component}_{precision}.onnx`, con los pesos externos almacenados junto a cada grafo en ficheros `*.onnx_data`.

No se proporcionan datos sobre el entrenamiento original (numero de imagenes, composicion del dataset, uso de RLHF o ajuste fino) mas alla de la referencia al checkpoint de Ultralytics. La innovacion del repositorio es de empaquetado y despliegue: reune varias precisiones en un solo repositorio, descarta las variantes que perdian calidad y mide cada grafo contra el de float32 mediante similitud coseno sobre entradas reales (metrica de fidelidad). Los grafos float32 de referencia no se publican.

## Capacidades

- Deteccion de objetos de vocabulario abierto: las clases se especifican mediante prompts de texto, sin reentrenamiento.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA), WebGPU, wasm y NPU segun la precision elegida.
- Cuantizacion con pesos externos, apta para cargar grafos de gran tamano sin embeberlos en el fichero ONNX.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni capacidades de agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Deteccion con clases dinamicas en produccion: definir las clases en tiempo de ejecucion mediante prompts de texto y desplegar el grafo q8f16 sobre wasm para entornos sin GPU, manteniendo una fidelidad de 99,60 % respecto a float32.
- Analisis de video en el navegador: usar la variante fp16 o q4f16 con WebGPU para inferencia local en cliente, con 39,6 items/s y 523 MB de VRAM en el hardware de referencia.
- Vigilancia y conteo de objetos en edge: desplegar int16 en NPU para escenarios de bajo consumo, asumiendo un throughput de 2,4 items/s y una fidelidad de 97,49 %.
- Pipelines de inspeccion industrial: integrar el grafo ONNX en aplicaciones C++ o C# existentes mediante ONNX Runtime, sin dependencias de Python.
- Prototipado rapido de tareas de deteccion: cargar los grafos desde transformers.js para demos web sin infraestructura de servidor.
- Preprocesado en sistemas de vision mayores: usar el detector como etapa de regiones de interes antes de un modelo de clasificacion o segmentacion posterior.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo las variantes solo CPU. La calidad se expresa como f1 en coco-val y como acuerdo (agreement) con el grafo float32.

| Precision | Tamano | Ejecuta en | f1 coco-val | Acuerdo con fp32 | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 94 MB | GPU, WebGPU | 67,61 % | 99,72 % | 39,6 items/s | 523 MB |
| int16 | 48 MB | NPU | 67,76 % | 97,49 % | 2,4 items/s | 699 MB |
| q4f16 | 94 MB | GPU, WebGPU | 67,89 % | 99,37 % | 35,8 items/s | 523 MB |
| q8f16 | 94 MB | GPU, wasm | 67,55 % | 99,60 % | 39,7 items/s | 523 MB |

No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 523 MB para fp16, q4f16 y q8f16; 699 MB para int16, segun las mediciones del autor.
- GPU recomendadas: el autor mide sobre RTX 4070 Ti; por el reducido consumo de VRAM, cualquier GPU consumer con soporte CUDA o WebGPU deberia ser suficiente.
- Cabe en GPU consumer: si, con margen amplio en todas las precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con backends CUDA, WebGPU, wasm y NPU.
- Latencia y throughput: 39,6 items/s (fp16), 39,7 items/s (q8f16), 35,8 items/s (q4f16) y 2,4 items/s (int16) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/yolo-world-l-ONNX | Detector open-vocabulary | no disponible | no aplica | AGPL-3.0 | ONNX |
| yolov8l-worldv2.pt (Ultralytics) | Detector open-vocabulary | no disponible | no aplica | AGPL-3.0 | PyTorch |
| YOLOv8-L estandar | Detector closed-set | no disponible | no aplica | AGPL-3.0 | PyTorch |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada; la comparativa se limita a formato y licencia.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: su uso en servicios en red puede obligar a publicar el codigo fuente del servicio; revisar antes de un despliegue comercial propietario.
- No es un modelo de lenguaje: no genera texto ni razona; cualquier uso en ese sentido es un error de categoria.
- La calidad de deteccion depende de la formulacion de los prompts de clase; no se documentan limites en la model card.
- El grafo float32 de referencia no se publica, por lo que la metrica de fidelidad no es verificable de forma independiente con los artefactos del repositorio.
- La variante int16 presenta un throughput muy inferior (2,4 items/s) y menor fidelidad (97,49 %).
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion para este artefacto.
- El repositorio tiene 0 descargas y 1 like, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo-world-l-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolov8l-worldv2.pt
- Ultralytics (proyecto original): https://github.com/ultralytics
