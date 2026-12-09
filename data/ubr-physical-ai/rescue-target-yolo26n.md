# ubr-physical-ai/rescue-target-yolo26n

## Resumen

`rescue-target-yolo26n` es un detector de objetos YOLO26n de una sola clase, desarrollado por `ubr-physical-ai`, especializado en localizar a una persona tumbada en el suelo (decúbito prono o supino) que lleva un chaleco de alta visibilidad. El modelo parte de los pesos preentrenados `Ultralytics/YOLO26` y se ha afinado exclusivamente con imágenes sintéticas generadas en NVIDIA Isaac Sim, publicadas en el dataset `ubr-physical-ai/isaac-sdg-rescue-target`. Su propósito es servir de banco de pruebas para investigación en robótica de rescate, no como componente de seguridad certificado.

La relevancia del modelo reside en su enfoque: entrenamiento 100 % sintético para una tarea de detección muy específica (víctimas encubiertas por postura), con una model card inusualmente honesta que documenta fallos en condiciones de órbita no vistas, falsos positivos sobre personas de pie con chaleco y un techo de saturación en las métricas de validación. Es, por tanto, un caso de estudio útil sobre los límites de la transferencia sim-to-real y sobre cómo reportar métricas de detección cuando el conjunto de validación es demasiado fácil.

El repositorio incluye pesos PyTorch y exportaciones ONNX con dos resoluciones (640 y 1280) y dos configuraciones de clases (1 y 2), además de las curvas de entrenamiento y la tabla completa de un barrido de 13 ejecuciones. La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso en productos cerrados y en servicios expuestos por red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (familia Ultralytics YOLO26, detector de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de imagenes; entrada 640x640 o 1280x1280) |
| Tipos de cuantizacion | no disponible (solo se publican pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n de una etapa, derivado por fine-tuning de `Ultralytics/YOLO26`. La variante por defecto (`v0_640_2cls.pt`) opera a 640 píxeles de entrada con dos clases: `person_lying_vest` (id 0) y `distractor` (id 1), esta última compuesta por primitivas de clutter aleatorio cuyo único fin es proporcionar formas negativas que el modelo aprenda a rechazar. La mejor rama del barrido (`B_1280_1cls_s0`) opera a 1280 píxeles con una sola clase y se distribuye como `best_1280_1cls.onnx`.

El entrenamiento se realizó íntegramente sobre renders sintéticos de NVIDIA Isaac Sim del dataset `isaac-sdg-rescue-target` (licencia CC-BY-4.0). No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un detector). La model card sí publica la curva de entrenamiento por época (`v0_results.csv`) y la configuración completa de las ejecuciones (`configs/args.yaml`, `configs/run.json`), así como una tabla de barrido de 13 ejecuciones (`B_summary.csv`) que explora resolución y número de clases.

Un detalle técnico relevante: ambas exportaciones ONNX se generaron con `nms=False` y `end2end=False`, de modo que la red no aplica supresión de no máximos. La salida es el tensor `output0` con forma `(1, 4 + num_classes, N)`: `(1, 6, 8400)` para el modelo de 640 con 2 clases y `(1, 5, 33600)` para el de 1280 con 1 clase. Las cajas vienen en formato `cx, cy, w, h` en píxeles de la resolución de entrada y las puntuaciones de clase ya están activadas por sigmoide; el consumidor debe ejecutar NMS por su cuenta.

## Capacidades

- Detección de una única clase de interés: personas en decúbito prono o supino con chaleco de alta visibilidad naranja o amarillo.
- Clase auxiliar `distractor` en la variante de 2 clases, pensada como negativo y no como salida útil.
- Inferencia a dos resoluciones: 640x640 (variante v0) y 1280x1280 (mejor rama del barrido).
- Exportación ONNX lista para integrarse en pipelines propios, con NMS a cargo del usuario.
- Detección en imágenes individuales y en vídeo (la model card incluye un script `media/det_video.py` y un vídeo de demostración sobre órbitas no vistas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector visual puro.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la detección de objetos.

## Casos de uso

- Banco de pruebas para robótica de rescate: el modelo sirve para evaluar pipelines de percepción en robots terrestres o aéreos antes de invertir en datos reales, ya que su entrenamiento sintético permite reproducir escenarios controlados en Isaac Sim y medir la brecha sim-to-real.
- Investigación en transferencia sim-to-real: comparar el rendimiento del modelo sobre renders sintéticos frente a vídeo real permite cuantificar el coste del dominio sintético y diseñar estrategias de aumento de datos o fine-tuning con pocas muestras reales.
- Generación de negativos duros: la clase `distractor` y los falsos positivos documentados sobre personas de pie con chaleco proporcionan material para entrenar un segundo modelo o un clasificador de postura que filtre detecciones espurias.
- Prototipado de sistemas de alerta en interiores: en almacenes y hospitales simulados, el detector localiza personas tumbadas hasta 17,5 m en pasillos despejados, lo que permite validar la lógica de alarma y la integración con el sistema de gestión del robot antes de desplegar hardware.
- Evaluación de arquitecturas de detección ligeras: al ser un YOLO26n con exportación ONNX y curvas de entrenamiento publicadas, resulta adecuado para comparar variantes de resolución y número de clases en un caso de uso acotado.
- Docencia y reproducción de experimentos: el repositorio incluye configuraciones, tabla de barrido y scripts, lo que facilita reproducir el entrenamiento y estudiar el efecto de la saturación de métricas en conjuntos de validación fáciles.
- Pruebas de integración de NMS externo: al no incluir NMS en el grafo ONNX, el modelo es útil para validar implementaciones propias de post-procesado en C++, Rust o Python antes de llevarlas a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP) en la información disponible. La model card reporta métricas propias de validación y pruebas cualitativas sobre órbitas no vistas:

| Prueba | Resultado |
|---|---|
| mAP@0.5 clase 0 (validación, variante v0) | 0,9949 |
| mAP@0.5 todas las clases (última época, `v0_results.csv`) | 0,94565 |
| Almacén, prono, 10 m (órbita no vista) | encontrado en 91 de 93 fotogramas |
| Almacén, supino, 15 m | encontrado en 31 de 31 fotogramas |
| Almacén, supino, 17,5 m | encontrado en 17 de 18 fotogramas; una caja falsa sobre un carro |
| Hospital, prono, 5 m (cámara en la sala) | encontrado en 48 de 53 fotogramas |
| Hospital, prono, 5 m (a través de ventana) | encontrado en 1 de 24 fotogramas |
| Hospital, supino, 6,5 m (cámara en la sala) | encontrado en 36 de 41 fotogramas |
| Hospital, prono, 10 m (cámara en la sala) | encontrado en 2 de 22 fotogramas |
| Hospital, supino, 10 m (cámara en la sala) | encontrado en 15 de 24 fotogramas |
| Persona de pie con chaleco, 10 m (debería ser 0) | dispara en 71 de 93 fotogramas |

Criterios: "encontrado" = detección con IoU ≥ 0,3 respecto a la persona tumbada; "dispara sobre la persona de pie" = al menos la mitad de la caja de detección dentro de esa persona. Cada fila corresponde a una sola órbita y es ilustrativa, no un benchmark. La model card advierte explícitamente de que las métricas de validación están en el techo del conjunto y no distinguen entre modelos del barrido, especialmente en el segmento de larga distancia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un YOLO26n (variante nano), la huella es reducida y cabe holgadamente en GPU de consumo, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles. Por el tamaño de la familia YOLO26n, cualquier GPU con al menos unos pocos GB de VRAM debería bastar; se recomienda validar con medidas propias.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior), aunque no se aportan cifras verificadas.
- Opciones de despliegue: ONNX Runtime, TensorRT (previa conversión desde ONNX), OpenCV DNN y el propio paquete `ultralytics` para los pesos `.pt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, de la resolución (640 frente a 1280) y de la implementación de NMS externa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa cuantitativa con otros detectores. Cualitativamente:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ubr-physical-ai/rescue-target-yolo26n` | no disponible (YOLO26n) | 640 o 1280 px | AGPL-3.0 | Hugging Face |
| `Ultralytics/YOLO26` (modelo base) | no disponible | no disponible | AGPL-3.0 | Hugging Face / Ultralytics |
| Detectores COCO genéricos de la familia YOLO | no disponible | 640 px típicamente | AGPL-3.0 (Ultralytics) | Amplia |

La comparación cuantitativa con alternativas de la misma categoría (por ejemplo, otros detectores afinados para rescate) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Falsos positivos graves sobre personas de pie con chaleco: el modelo dispara en 71 de 93 fotogramas de una órbita con una persona erguida, con cajas pequeñas sobre partes del cuerpo y confianza entre 0,33 y 0,71. La model card recomienda emparejarlo con una comprobación de postura o reentrenar con negativos duros de personas de pie.
- Rendimiento muy degradado en interiores de hospital: a 10 m solo encuentra a la persona en 2 de 22 fotogramas (prono) y 15 de 24 (supino); a través de cristal encuentra a alguien en 2 de 110 fotogramas.
- Métricas de validación saturadas: el mAP@0.5 de 0,9949 está en el techo del conjunto y no distingue entre las ramas del barrido; la comprobación de falsos positivos usó únicamente fotogramas vacíos, por lo que no mide el fallo sobre personas de pie.
- Entrenamiento exclusivamente sintético: no se documenta validación sobre imágenes reales, lo que introduce un riesgo de brecha sim-to-real no cuantificado.
- Licencia AGPL-3.0: si se modifican los pesos o el código y se ofrecen por red (API, demo web, interfaz remota de robot), la sección 13 obliga a ofrecer el código fuente correspondiente a los usuarios. Para productos cerrados se necesita una licencia empresarial de Ultralytics, que este repositorio no puede conceder.
- Sin NMS en el grafo ONNX: el consumidor debe implementar la supresión de no máximos; omitirla produce múltiples cajas por objeto.
- No es un componente de seguridad: la propia model card lo declara adecuado para banco de pruebas e investigación, no para despliegue como sistema de seguridad.
- Idiomas y sesgos demográficos: no disponibles; al ser un detector visual no procesa lenguaje, pero no se documenta la diversidad de los avatares sintéticos empleados.
- Riesgo de alucinación en el sentido de detecciones espurias: documentado sobre carros y personas erguidas, con confianzas moderadas que pueden superar umbrales habituales de 0,25.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubr-physical-ai/rescue-target-yolo26n
- Dataset de entrenamiento: https://huggingface.co/datasets/ubr-physical-ai/isaac-sdg-rescue-target
- Vídeo de detecciones sobre órbitas no vistas: https://huggingface.co/ubr-physical-ai/rescue-target-yolo26n/resolve/main/media/detections_unseen_orbits.mp4
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Ultralytics (licencia y licencia empresarial): https://www.ultralytics.com/
- NVIDIA Isaac Sim: https://developer.nvidia.com/isaac/sim
