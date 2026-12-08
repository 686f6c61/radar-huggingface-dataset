# xaitalk/yolox-tiny-mirror

## Resumen

YOLOX-Tiny es un detector de objetos de una etapa (single-stage) desarrollado por Megvii y publicado en 2021 como parte de la familia YOLOX, presentada en el articulo arXiv:2107.08430. Esta ficha documenta una copia espejo del checkpoint original `yolox_tiny.pth` (release 0.1.1rc0 del repositorio oficial) mantenida por el usuario xaitalk en Hugging Face. El modelo y su licencia pertenecen a Megvii; el repositorio espejo no introduce modificaciones sobre los pesos originales.

YOLOX-Tiny es la variante mas pequena de la familia YOLOX y esta entrenada sobre el conjunto COCO 2017 para deteccion de objetos en 80 categorias. Emplea una arquitectura de red neuronal convolucional (CNN) con un backbone ligero derivado de CSPDarknet y una cabeza desacoplada (decoupled head) con predicciones de caja, objeto y clase separadas, una de las innovaciones clave de YOLOX frente a versiones anteriores de la serie YOLO.

Su relevancia practica reside en el equilibrio entre precision y coste computacional: es un modelo disenado para inferencia en tiempo real en hardware modesto, lo que lo hace util para prototipado rapido, sistemas embebidos y pipelines de deteccion en CPU o GPU de gama baja. Al tratarse de un espejo de un checkpoint de PyTorch, no incluye pesos en formato GGUF ni safetensors, y no dispone de model card tecnica detallada mas alla de la procedencia y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa (YOLOX), backbone CSPDarknet ligero con cabeza desacoplada |
| Parametros totales | no disponible (variante "tiny", cifra no publicada en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pth` en FP32; cuantizacion no documentada por el autor del espejo) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, `yolox_tiny.pth`) |

## Arquitectura y entrenamiento

YOLOX-Tiny sigue el diseno de la familia YOLOX: un detector de una etapa con backbone convolucional, neck de tipo PAN (Path Aggregation Network) y una cabeza desacoplada que separa las ramas de clasificacion, regresion de caja y objectness. A diferencia de YOLOv3/v4/v5, YOLOX elimina los anchors (anchor-free) y emplea una funcion de perdida basada en SimOTA para la asignacion dinamica de etiquetas, lo que simplifica el diseno y mejora la precision. La variante "tiny" reduce la anchura y profundidad del backbone para minimizar el coste computacional.

El entrenamiento se realizo sobre COCO 2017 (conjunto de 80 categorias, aproximadamente 118 000 imagenes de entrenamiento), segun la documentacion oficial de Megvii. No se dispone en la informacion proporcionada de detalles adicionales sobre numero de epocas, composicion exacta del dataset, tecnicas de aumento de datos o si se aplico algun tipo de refinamiento posterior. El checkpoint corresponde a la release 0.1.1rc0 del repositorio oficial de YOLOX.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica instancias de las 80 categorias de COCO (persona, vehiculo, animales, objetos cotidianos, etc.).
- Prediccion de cajas delimitadoras (bounding boxes) con coordenadas y puntuacion de confianza por clase.
- Inferencia en tiempo real: disenado para baja latencia en hardware modesto.
- Procesamiento por lotes de imagenes (batch inference) mediante el pipeline de PyTorch.
- Integracion con el repositorio oficial de YOLOX para tareas de entrenamiento, evaluacion y exportacion (ONNX, TensorRT, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision por computador.
- No dispone de modo "thinking", vision multimodal ni audio.

## Casos de uso

- Deteccion de personas y objetos en sistemas de videovigilancia: el modelo puede procesar flujos de video a resoluciones moderadas y marcar instancias en tiempo real, adecuado por su bajo coste computacional en GPUs de gama baja o incluso CPU.
- Prototipado rapido de aplicaciones de vision: util para validar pipelines de deteccion antes de migrar a variantes mayores de YOLOX o a modelos mas precisos.
- Conteo automatico de objetos en entornos industriales: por ejemplo, conteo de piezas en una cinta transportadora usando inferencia por lotes sobre fotogramas capturados.
- Sistemas embebidos y edge computing: al ser la variante "tiny", puede desplegarse en dispositivos con recursos limitados (Raspberry Pi con acelerador, Jetson Nano) para tareas de deteccion basica.
- Preprocesamiento en pipelines de analitica de imagenes: deteccion de regiones de interes antes de aplicar un modelo de clasificacion o segmentacion mas costoso.
- Educacion e investigacion: referencia ligera para estudiar la arquitectura YOLOX, la asignacion SimOTA y el diseno anchor-free sin requerir grandes recursos de computo.
- Automatizacion de inventario en retail: deteccion de productos en estanterias a partir de imagenes capturadas periodicamente, con integracion en scripts de Python via PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de precision (mAP), latencia ni throughput. Se recomienda consultar el repositorio oficial de Megvii (YOLOX) para obtener las cifras de referencia de la variante tiny sobre COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano reducido de la variante tiny, se estima un consumo bajo (inferior a 1 GB en FP32), aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponible. Por la naturaleza del modelo, es compatible con GPUs consumer (GTX 1060, RTX 2060, RTX 3060) y con aceleradores edge (Jetson Nano, Jetson Orin Nano).
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se dispone de confirmacion oficial.
- Opciones de despliegue: PyTorch nativo (repositorio oficial de YOLOX), exportacion a ONNX y TensorRT mediante las herramientas del repositorio de Megvii. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-Tiny (este espejo) | no disponible (variante tiny) | no aplica | Deteccion de objetos COCO | Apache 2.0 | Checkpoint PyTorch en HF (espejo) |
| YOLOX-S / YOLOX-M (Megvii) | no disponible | no aplica | Deteccion de objetos COCO | Apache 2.0 | Repositorio oficial de Megvii |
| YOLOv5n (Ultralytics) | no disponible | no aplica | Deteccion de objetos COCO | GPL-3.0 (verificar) | Repositorio Ultralytics |
| YOLOv8n (Ultralytics) | no disponible | no aplica | Deteccion de objetos COCO | AGPL-3.0 (verificar) | Repositorio Ultralytics |

Nota: no se dispone de datos de rendimiento comparativo (mAP, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es un espejo no oficial: el modelo, su credito y su licencia pertenecen a Megvii. La fuente autoritativa es el repositorio oficial de YOLOX; el espejo solo debe usarse como respaldo.
- Solo detecta las 80 categorias de COCO; no reconoce clases fuera de ese conjunto sin reentrenamiento.
- No es un modelo linguistico ni multimodal: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Riesgo de falsos positivos y negativos en escenas con oclusion, objetos pequenos o condiciones de iluminacion adversas, comun en detectores de una etapa de baja capacidad.
- Posibles sesgos en el conjunto COCO (desbalance de clases, sesgos geograficos y culturales en las imagenes), que pueden afectar al rendimiento en dominios distintos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los pesos y citar el trabajo original de Megvii.
- No se documentan procesos de cuantizacion ni versiones optimizadas en el espejo; el checkpoint esta en FP32 y requiere conversion manual para despliegues en edge.
- Fecha de creacion del repositorio (2026-12-07) posterior a la publicacion original del modelo (2021); verificar la integridad mediante el SHA-256 indicado en la model card.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/xaitalk/yolox-tiny-mirror
- Repositorio oficial de YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
- Checkpoint original: https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_tiny.pth
- Paper: Zheng Ge, Songtao Liu, Feng Wang, Zeming Li, Jian Sun. *YOLOX: Exceeding YOLO Series in 2021.* arXiv:2107.08430, 2021. https://arxiv.org/abs/2107.08430
