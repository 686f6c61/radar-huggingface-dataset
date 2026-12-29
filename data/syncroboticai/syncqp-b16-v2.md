# SyncRoboticai/SyncQP-B16-v2

## Resumen

SyncQP-B16-v2 es un modelo de percepción visual multitarea desarrollado por Syncrobotic (publicado bajo el identificador SyncRoboticai) y orientado específicamente a robots cuadrúpedos y robots con patas. A partir de una única imagen RGB y de los parámetros intrínsecos de la cámara (fx, fy, cx, cy), una sola pasada hacia adelante devuelve seis salidas distintas: detección de objetos, keypoints humanos, segmentación semántica, profundidad métrica en metros, cajas 3D y vectores de reidentificación de personas.

El modelo se construye sobre un backbone ViT-S/16 de 384 canales y 12 bloques, afinado a partir de Roboflow/rf-detr-medium, con 42.752.434 parámetros totales y pesos en formato safetensors de 32 bits (736 tensores, aproximadamente 0,2 GB de repositorio). La resolución de entrada es de 704 x 1280 o 704 x 1024 píxeles (alto x ancho).

Su relevancia radica en que agrupa en un único modelo compacto tareas de percepción que habitualmente requieren varios modelos independientes, lo que reduce la latencia y la complejidad de los pipelines en robótica móvil. No obstante, se trata de un checkpoint de investigación: el entrenamiento se detuvo en la época 39 de las 50 planificadas y los pesos publicados corresponden a la media de la época 32. La licencia es estrictamente de investigación y prohíbe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-S/16 (384 canales, 12 bloques) con decodificador RF-DETR y cabezas multitarea (Semantic-FPN, DPT, cajas 3D, re-ID) |
| Parametros totales | 42.752.434 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen de 704 x 1280 o 704 x 1024 píxeles más intrínsecos de cámara) |
| Tipos de cuantizacion | No disponible (pesos publicados en 32 bits; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (etiquetas del conjunto de detección); el modelo no procesa texto |
| Licencia | syncqp-b16-v2-research-only (solo investigación, no comercial) |
| Formato de pesos | safetensors (`syncqp_b16_v2.safetensors`, 736 tensores, 32 bits) |

## Arquitectura y entrenamiento

El backbone es un ViT-S/16 de 384 canales y 12 bloques, afinado desde Roboflow/rf-detr-medium. La detección de objetos y los keypoints humanos provienen del decodificador RF-DETR con 300 object queries; cada query transporta además 17 tokens de keypoint, y el modelo no utiliza supresión de no máximos (NMS). La segmentación semántica emplea una pirámide de características y una cabeza Semantic-FPN a un cuarto de la resolución de entrada. La profundidad métrica utiliza un decodificador DPT junto con un pequeño camino convolucional para el detalle de imagen y los intrínsecos de la cámara. Las cajas 3D combinan la query, la caja 2D, la profundidad predicha dentro de la caja y los intrínsecos; la reidentificación de personas combina la query, sus tokens de keypoint y las características del backbone dentro de la caja.

El modelo se entrenó durante 39 de las 50 épocas previstas y los pesos publicados son la media de la época 32, lo que lo convierte en un checkpoint de investigación. La información disponible no detalla el número de tokens de imagen, la composición exacta del conjunto de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO. La salida de detección cubre 88 clases y las cajas 3D cubren 75 de esas 88 clases.

## Capacidades

- Detección de objetos: cajas, puntuaciones y etiquetas para 88 clases, sin máscaras de instancia, mediante decodificador RF-DETR con 300 object queries y sin NMS.
- Keypoints humanos: 17 articulaciones corporales por persona.
- Segmentación semántica: una de 22 clases por píxel, con cabeza Semantic-FPN a un cuarto de la resolución de entrada.
- Profundidad métrica: distancia en metros a lo largo del eje de la cámara para cada píxel, utilizando los intrínsecos de la cámara.
- Cajas 3D: centro, tamaño y rotación en metros para 75 de las 88 clases.
- Reidentificación de personas: un vector de 128 números por persona, comparable mediante similitud del coseno.
- Percepción multitarea en una sola pasada: las seis salidas comparten un único backbone ViT-S/16.
- Entrada con intrínsecos de cámara: requiere fx, fy, cx, cy para las salidas métricas (profundidad y cajas 3D).
- No dispone de tool calling, capacidades de agente, generación de texto ni procesamiento de audio.

## Casos de uso

- Navegación y evitación de obstáculos en robots cuadrúpedos: el modelo devuelve profundidad métrica en metros y cajas 3D por pasada, lo que permite al planificador de trayectorias estimar distancias reales a obstáculos sin un sensor de profundidad dedicado.
- Seguimiento de personas en entornos peatonales: la combinación de keypoints humanos (17 articulaciones) y vectores de reidentificación de 128 dimensiones permite mantener la identidad de un peatón entre fotogramas mediante similitud del coseno.
- Conciencia situacional para robots de inspección: la detección de 88 clases junto con la segmentación semántica de 22 clases ofrece una descripción densa de la escena para decidir si una zona es transitable.
- Análisis de interacción persona-robot: los keypoints corporales permiten detectar gestos y posturas de personas cercanas al robot para modular el comportamiento social o evitar colisiones.
- Percepción en plataformas con cómputo limitado: al agrupar seis tareas en un backbone ViT-S de 42,7 millones de parámetros y 0,2 GB de pesos, se evita desplegar varios modelos independientes en el robot.
- Investigación en percepción multitarea para robótica con patas: el checkpoint permite reproducir y comparar arquitecturas de cabezas compartidas sobre RF-DETR en tareas de detección, segmentación, profundidad y re-ID.
- Etiquetado y anotación asistida de datos robóticos: las salidas de cajas 2D, cajas 3D, keypoints y segmentación pueden servir como preanotaciones en pipelines de investigación no comercial.

## Benchmarks y rendimiento

Los siguientes resultados están declarados por el autor del modelo en el model-index y no están verificados (verified: false).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Detección de objetos | COCO 2017 (validation) | box AP | 50,9 |
| Detección de objetos | COCO 2017 (validation) | box AP50 | 69,8 |
| Keypoints humanos | COCO 2017 keypoints (validation) | keypoint AP | 68,5 |
| Keypoints humanos | COCO 2017 keypoints (validation) | keypoint AP50 | 86,7 |
| Segmentación semántica | ADE20K (fusionado en 22 clases, validation) | mIoU | 69,9 |
| Profundidad métrica | NYU Depth v2 (test) | AbsRel | 0,097 |
| Profundidad métrica | NYU Depth v2 (test) | delta1 | 0,918 |
| Profundidad métrica | iBims-1 (test) | AbsRel | 0,130 |
| Profundidad métrica | iBims-1 (test) | delta1 | 0,832 |
| Reidentificación de personas | MEVID (test) | mAP | 17,2 |
| Reidentificación de personas | MEVID (test) | Rank-1 | 33,9 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estas mismas tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,75 millones de parámetros en 32 bits y pesos de aproximadamente 0,2 GB, el modelo es muy ligero y cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que una GPU CUDA acelera la inferencia, aunque la CPU también funciona.
- Cabe en GPU consumer: sí, por el tamaño del modelo (42,75 millones de parámetros, 0,2 GB de repositorio), aunque no se documentan mediciones por modelo concreto.
- Opciones de despliegue: paquete Python `syncqp` instalable desde el repositorio, con el comando `syncqp-infer`; requiere Python 3.11 o superior, torch 2.16.0, torchvision 0.29.2, numpy 2.4.6 o 2.6.0 y opencv-python-headless 5.1.0.95. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: solo Linux, con Python 3.11, 3.13 y 3.14; PyTorch ya no soporta Macs con procesador Intel.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyncQP-B16-v2 | 42,75 M | Imagen 704 x 1280 o 704 x 1024 + intrínsecos | Detección, keypoints, segmentación, profundidad métrica, cajas 3D, re-ID | Solo investigación, no comercial | Hugging Face (revisión v2.0.0) |
| Roboflow/rf-detr-medium (modelo base) | No disponible | No disponible | Detección de objetos | No disponible | Hugging Face |
| Otros modelos multitarea de percepción robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparados, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia syncqp-b16-v2-research-only prohíbe explícitamente el uso comercial; solo es válida para investigación no comercial.
- Checkpoint incompleto: el entrenamiento se detuvo en la época 39 de 50 y los pesos publicados corresponden a la media de la época 32, por lo que el rendimiento puede ser inferior al de un modelo totalmente entrenado.
- Resultados no verificados: todas las métricas del model-index están marcadas como verified: false y corresponden a declaraciones del autor.
- Sin máscaras de instancia: la detección devuelve cajas, puntuaciones y etiquetas, pero no máscaras por instancia.
- Cobertura parcial de cajas 3D: solo 75 de las 88 clases de detección tienen salida de caja 3D.
- Dependencia de los intrínsecos de cámara: la profundidad métrica y las cajas 3D requieren fx, fy, cx y cy; si la focal se estima a partir del modelo de cámara, las distancias son aproximadas, como advierte el propio autor en el ejemplo publicado.
- Reidentificación débil: los resultados en MEVID (mAP 17,2 y Rank-1 33,9) indican un rendimiento limitado en reidentificación de personas, por lo que no es fiable como único mecanismo de seguimiento de identidad.
- Idioma: las etiquetas del conjunto de detección están en inglés; el modelo no procesa texto ni admite otros idiomas.
- Plataforma: solo se ha probado en Linux; no hay validación documentada en Windows ni en macOS con procesador Intel (PyTorch ya no lo soporta).
- Sesgos y alucinaciones: no se documentan análisis de sesgos ni tasas de error específicas más allá de las métricas anteriores; en modelos de visión, los riesgos habituales son falsos positivos en detección y errores de profundidad en superficies reflectantes o con poca textura, no cuantificados en la información disponible.
- Nombres y tamaños: el sufijo B16 hace referencia al tamaño de parche de 16 píxeles; el backbone es un ViT-S, no un ViT-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyncRoboticai/SyncQP-B16-v2
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Guía de instalación de PyTorch: https://pytorch.org/get-started/locally/
- Licencia (archivo LICENSE en el repositorio del modelo): https://huggingface.co/SyncRoboticai/SyncQP-B16-v2/blob/main/LICENSE
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demostraciones.
