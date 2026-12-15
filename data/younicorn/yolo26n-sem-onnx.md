# Younicorn/yolo26n-sem-ONNX

## Resumen

yolo26n-sem-ONNX es un repositorio de grafos ONNX del modelo YOLO26n-SEM de Ultralytics, publicado por el usuario Younicorn. El modelo original es un detector de objetos de la familia YOLO (variante nano, tarea de segmentacion semantica segun la nomenclatura "sem") distribuido en formato PyTorch (.pt) por Ultralytics, y este repositorio lo convierte a ONNX con pesos externos para su uso en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js).

El repositorio ofrece dos precisiones (fp16 y fp32) en un unico lugar, con pesos externos junto a cada grafo (`*.onnx_data`). La relevancia practica es la portabilidad: al estar en ONNX, el modelo puede ejecutarse en GPU, CPU, WebGPU y WASM sin depender de PyTorch, lo que facilita el despliegue en entornos de produccion heterogeneos.

El modelo tiene un tamano muy reducido (4 MB en fp16, 7 MB en fp32) y esta pensado para inferencia de segmentacion semantica en tiempo real sobre imagenes, con velocidades medidas de entorno a 50 imagenes por segundo en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics, variante nano "n", tarea semantica "sem"); grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (sin cuantizacion entera documentada) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un YOLO26n-SEM de Ultralytics, es decir, una red neuronal convolucional de deteccion/segmentacion de la familia YOLO en su variante nano, adaptada a una tarea semantica ("sem"). El repositorio no documenta la arquitectura interna del grafo ni los datos de entrenamiento utilizados por Ultralytics para el modelo original; esa informacion corresponde al proyecto Ultralytics y no se reproduce en la model card.

La contribucion tecnica de este repositorio es la conversion a ONNX: se publican grafos `onnx/{component}_{precision}.onnx` con pesos externos (`*.onnx_data`), en precisiones fp16 y fp32. La model card indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo float32 se publica como referencia a partir del cual se construyen las demas precisiones. No se documentan detalles de entrenamiento, dataset, ni tecnicas de RLHF/DPO (no aplicables a un modelo de vision).

## Capacidades

- Segmentacion semantica de imagenes (tarea "sem" del modelo YOLO26n).
- Inferencia en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en GPU (CUDA) y CPU, segun la precision.
- Precisión fp16 con fidelidad del 99,85 % respecto al grafo float32 en vision coco-sem.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues (es un modelo de vision).
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Deteccion y segmentacion en tiempo real en video: con unos 50 imagenes por segundo en GPU (RTX 4070 Ti), el modelo es adecuado para pipelines de vision por computador que procesan flujos de camara a 30-60 fps.
- Despliegue en navegador: al ser ONNX compatible con WebGPU y WASM, puede integrarse en aplicaciones web que ejecutan segmentacion semantica en el cliente sin servidor.
- Sistemas embebidos y edge computing: el tamano de 4-7 MB permite cargar el modelo en dispositivos con memoria limitada y ejecutarlo en CPU.
- Integracion en aplicaciones C++ o C#: cualquier programa con ONNX Runtime puede cargar los grafos directamente, lo que facilita su uso en aplicaciones de escritorio o industriales.
- Procesamiento por lotes de imagenes en servidor: con ONNX Runtime y CUDA, se puede desplegar en un servidor para segmentar lotes de imagenes de forma eficiente.
- Prototipado rapido en Python con transformers.js u ONNX Runtime: util para validar pipelines de vision antes de comprometerse con un stack de entrenamiento.
- Automatizacion de control de calidad visual: segmentar objetos o regiones en imagenes de produccion para detectar defectos o presencia de elementos.

## Benchmarks y rendimiento

Datos proporcionados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 4 MB | GPU, CPU, WebGPU, WASM | fidelidad 99,85 % (vision coco-sem) | 50,9 imagenes/s (GPU) | 389 MB |
| fp32 | 7 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a float32) | 54,4 imagenes/s (GPU) | 385 MB |

No se han publicado resultados de benchmarks adicionales (mAP, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 385-389 MB de memoria de proceso en carga ligera (segun la model card), aunque un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: la model card midio en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~1 GB de VRAM libre deberia ser suficiente para carga ligera.
- Cabe en GPU consumer: si, el modelo es muy pequeno (4-7 MB) y la memoria de proceso ronda los 390 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte de CUDA para GPU y CPU para ejecucion sin GPU; tambien WebGPU y WASM.
- Latencia y throughput: 50,9 imagenes/s en fp16 y 54,4 imagenes/s en fp32 sobre RTX 4070 Ti (GPU). No se documentan cifras de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-sem-ONNX (este) | no disponible | no aplica | 50,9-54,4 img/s (GPU, RTX 4070 Ti) | AGPL-3.0 | Hugging Face (ONNX) |
| YOLO26n-SEM original (.pt) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics assets |
| Otras variantes YOLO nano | no disponible | no aplica | no disponible | variable (AGPL-3.0 en Ultralytics) | Hugging Face / Ultralytics |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios puede requerir licencia comercial de Ultralytics. Es un caveat importante para produccion.
- Es un modelo de vision (segmentacion semantica), no un modelo de lenguaje: no soporta texto, codigo, razonamiento ni tool calling.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica en el sentido de LLM), pero si existe el riesgo habitual de errores de segmentacion en condiciones de imagen no vistas.
- La model card no documenta el dataset de entrenamiento ni las clases soportadas, lo que limita evaluar su idoneidad para dominios especificos.
- El rendimiento medido corresponde a una configuracion concreta (RTX 4070 Ti, ONNX Runtime 1.29); en otros hardware o versiones de runtime puede variar.
- La memoria indicada es en carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene muy pocas descargas (61) y ningun like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-sem-ONNX
- Modelo original (.pt): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-sem.pt
