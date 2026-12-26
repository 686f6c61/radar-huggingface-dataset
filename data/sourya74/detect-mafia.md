# sourya74/Detect-Mafia

## Resumen

Detect-Mafia es un detector de objetos basado en RT-DETRv2 con backbone ResNet-18 (unos 20 millones de parametros), afinado por el usuario sourya74 a partir del modelo preentrenado en COCO `PekingU/rtdetr_v2_r18vd`. El modelo detecta una unica clase, `bottle`, y se publica como demostracion del kit de herramientas homonimo Detect-Mafia, una utilidad offline que permite etiquetar unas pocas fotos en el navegador, entrenar en CPU y desplegar en una Raspberry Pi.

Su relevancia reside en el flujo de trabajo mas que en el rendimiento: demuestra que es posible obtener un detector especifico a partir de 9 imagenes (webcam, un objeto domestico sostenido en la mano en interior), con entrenamiento completo en la CPU de un portatil en unos 25 minutos. El repositorio incluye pesos en safetensors para Transformers y dos exportaciones ONNX (384x384 y 320x320) pensadas para inferencia en el borde con latencias de ~110 ms y ~85 ms por imagen en CPU de portatil.

No es un modelo de proposito general: el propio autor lo etiqueta como modelo de demostracion, sin conjunto de test reservado y evaluado unicamente sobre las 9 imagenes de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-18 |
| Parametros totales | 20.108.280 (~20 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 640x640 en Transformers, 384x384 y 320x320 en ONNX) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y grafos ONNX flotantes; no consta cuantizacion) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/Transformers) y ONNX (`model_384.onnx`, `model_320.onnx`) |

## Arquitectura y entrenamiento

Detect-Mafia emplea la arquitectura RT-DETRv2, un transformer de deteccion en tiempo real con decoder de consultas (DETR-like) y codificador hibrido, aqui con backbone ResNet-18. El modelo parte de los pesos de `PekingU/rtdetr_v2_r18vd`, preentrenados sobre COCO, y se afina de forma completa a 640 px de resolucion para una unica clase (`bottle`).

El conjunto de entrenamiento son 9 fotografias de webcam de un unico objeto domestico sostenido con la mano en interior, cada una con una caja delimitadora etiquetada como `bottle`. La aumentacion genera 4 variantes aleatorias por imagen y epoca: volteo horizontal, recorte que preserva cajas, alejamiento sobre lienzo rellenado, variacion de color, gris ocasional y variacion de escala. El entrenamiento dura 20 epocas completas con AdamW (1e-4 para cabeza y decoder, 1e-5 para el backbone), warm-up seguido de decaimiento coseno y tamano de lote 2, todo en CPU de portatil en unos 25 minutos. La perdida pasa de 407 en la epoca 1 a 6,1 en la epoca 20. No se menciona RLHF, DPO ni tecnicas de alineacion, por tratarse de un detector visual.

## Capacidades

- Deteccion de objetos de una sola clase (`bottle`) mediante cajas delimitadoras con puntuaciones.
- Inferencia en PyTorch/Transformers a 640x640 y en ONNX Runtime a 384x384 y 320x320.
- Ejecucion offline en dispositivos de borde (Raspberry Pi, CPU) mediante ONNX Runtime.
- Salida de hasta 300 detecciones por imagen con `scores` (ya pasadas por sigmoide) y `boxes` en formato cx, cy, w, h normalizado.
- Entrada de imagen RGB sin normalizacion media/desviacion en las exportaciones ONNX (escalado simple a 0-1).
- Soporte de few-shot mediante el propio kit: entrenamiento a partir de 6-10 fotos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Prototipado rapido de detectores personalizados: tomando 6-10 fotos de un objeto concreto, el flujo del kit permite obtener un detector funcional en menos de media hora en CPU y desplegarlo como base para iterar.
- Demo de vision en Raspberry Pi: usando `edge/edge_detect.py` del repositorio, es posible montar un bucle de camara con inferencia ONNX a 384 px y accion sobre GPIO o MQTT, adecuado para validar un pipeline de borde a bajo coste.
- Monitorizacion domestica sencilla: detectar la presencia de un objeto concreto en un interior con iluminacion controlada, mediante una camara fija y un dispositivo de bajos recursos.
- Aprendizaje y docencia: sirve como ejemplo completo y reproducible de afinar un RT-DETRv2 con pocos datos, incluyendo exportacion a ONNX y script de despliegue.
- Base para fine-tuning propio: partir de los pesos afinados o del checkpoint base para entrenar categorias distintas con el kit Detect-Mafia.
- Pruebas de integracion de pipelines ONNX: validar un stack de inferencia en CPU sin dependencias de red ni GPU, con entradas y salidas bien definidas.
- Punto de partida para automatizacion de inventario a pequena escala en entornos muy acotados (un tipo de objeto, una escena fija), siempre que se asuma su caracter de demostracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (COCO AP, etc.) en la informacion disponible. Si se reportan mediciones del propio autor sobre las 9 imagenes de entrenamiento (sin conjunto de test reservado):

| Runtime | Entrada | Latencia (CPU de portatil) | Detectados | IoU medio de caja |
|---|---|---|---|---|
| Transformers (PyTorch) | 640 px | ~550 ms | 9/9 | No disponible |
| ONNX Runtime | 384 px | ~110 ms | 9/9 | 0,81 |
| ONNX Runtime | 320 px | ~85 ms | 9/9 | 0,72 |

Estos valores corresponden a las imagenes de entrenamiento y no deben interpretarse como rendimiento en escenas nuevas.

## Requisitos de hardware

- Inferencia en Transformers (640 px): aproximadamente 1-1,5 GB de RAM, ejecutable en CPU (unos 550 ms por imagen en portatil). La memoria en GPU no se indica, pero con ~20 M de parametros las necesidades son muy reducidas (inferior a 1 GB para pesos y activaciones con lotes pequenos).
- Inferencia ONNX: ejecucion en CPU de Raspberry Pi o portatil con ONNX Runtime; latencias reportadas de ~110 ms (384 px) y ~85 ms (320 px) en CPU de portatil.
- GPU recomendadas: no se especifican; el modelo cabe sobradamente en cualquier GPU consumer (RTX 3060, RTX 4090) y no requiere aceleracion para la mayoria de usos.
- Opciones de despliegue: Transformers (PyTorch) y ONNX Runtime; no se menciona soporte probado de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este caso).
- Latencia y throughput: unicamente se reporta la latencia por imagen en CPU de portatil (~550 ms, ~110 ms y ~85 ms segun runtime y resolucion). No se aporta throughput en GPU ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Detect-Mafia (`sourya74/Detect-Mafia`) | ~20 M | 640 (Transformers), 384/320 (ONNX) | 1 (`bottle`) | Apache-2.0 | Hugging Face + GitHub | Demostracion, entrenado con 9 imagenes, sin test reservado |
| PekingU/rtdetr_v2_r18vd | ~20 M | 640 | 80 (COCO) | Apache-2.0 | Hugging Face | Modelo base preentrenado en COCO; deteccion generalista |
| Detectores YOLO de tamano nano | No disponible en la informacion | 640 | 80 (COCO) | No disponible en la informacion | Amplia | Referencia habitual para deteccion en el borde; no comparado en el material |
| Otros modelos fine-tuned de RT-DETRv2 | No disponible | 640 | Variable | Segun autor | Hugging Face | No hay datos comparativos en la informacion |

No se han publicado comparativas numericas frente a otros detectores en la informacion disponible.

## Limitaciones y advertencias

- Modelo de demostracion: entrenado con 9 fotos de un objeto concreto en una habitacion, no es un detector general de botellas.
- Riesgo de fallo en escenas nuevas: fotogramas con otra iluminacion, objetos parecidos u otros entornos pueden producir falsos positivos o falsos negativos.
- Evaluacion sin conjunto de test reservado: las metricas reportadas (9/9 detecciones, IoU 0,72-0,81) proceden de las propias imagenes de entrenamiento y no son representativas de generalizacion.
- Sesgo de dominio: el dato de entrenamiento procede de una webcam y de un objeto sostenido con la mano en interior, por lo que el modelo puede no generalizar a otras perspectivas, escalas o condiciones.
- Una unica clase (`bottle`): no detecta categorias distintas sin reentrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece ninguna garantia de rendimiento en produccion.
- Recomendacion explicita del autor: entrenar un modelo propio con el kit Detect-Mafia para cada objeto y escena de interes.
- Idiomas: no aplica; no hay procesamiento de lenguaje ni soporte multilingue.
- Descargas publicadas: 0 y 1 like en el momento de la consulta, indicativo de un modelo experimental sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sourya74/Detect-Mafia
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Repositorio GitHub del kit: https://github.com/sourya74/Detect-Mafia
- Script de despliegue en el borde (Raspberry Pi): https://github.com/sourya74/Detect-Mafia/tree/main/edge
- Paper de RT-DETRv2: https://arxiv.org/abs/2407.17140 (arXiv:2407.17140)
