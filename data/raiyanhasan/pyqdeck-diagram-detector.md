# raiyanhasan/pyqdeck-diagram-detector

## Resumen

PYQDeck Diagram Detector es un modelo de deteccion de objetos basado en YOLOv8n, desarrollado por el usuario raiyanhasan como un componente del pipeline de ingestion documental de la plataforma PYQDeck GATE, orientada a la preparacion de examenes de ingenieria. El modelo resuelve un problema muy concreto: localizar y delimitar regiones graficas (diagramas, esquemas de circuitos, figuras de ingenieria, graficas y diagramas de flujo) sobre paginas de examenes tecnicos renderizadas como imagen, para su posterior recorte y procesamiento.

Se trata de un modelo muy pequeno, con 3.138.003 parametros y 8,7 GFLOPs, afinado desde el checkpoint base `yolov8n.pt` de Ultralytics. Trabaja a una resolucion de entrada de 640x640 y produce una unica clase generica (`diagram-detect-in-gate-paper`). Su relevancia practica esta en que actua como etapa de preprocesado barata y rapida (unos 129 ms por pagina en CPU) dentro de un flujo mayor que combina renderizado de PDF, extraccion de texto nativo, OCR con Tesseract y revision humana o por VLM.

No es un modelo de lenguaje ni un VLM: es un detector puro de vision por computador. Su interes para desarrolladores esta en su caracter ligero, su latencia en CPU y su licencia AGPL-3.0, que condiciona su uso comercial. No dispone de model card con datos de benchmarks externos comparables; las metricas publicadas son las de validacion almacenadas en el propio checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), tarea `detect` |
| Parametros totales | 3.138.003 (130 capas, 8,7 GFLOPs) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en FP32; exportaciones a otros formatos no documentadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, 6.506.538 bytes; SHA-256 `418A962E74A361DE4BBD371B5E16CFA44A3210EC6D99C00D790271AE0ED8905B`) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n estandar, la variante "nano" de la familia YOLOv8 de Ultralytics, con backbone y cabeza de deteccion convolucionales. Se entreno mediante fine-tuning desde el checkpoint `yolov8n.pt` durante 50 epocas (mejor fitness en la epoca 41), con `batch=16`, `imgsz=640`, optimizador AdamW (`lr0=0.002`), `seed=42` y precision mixta automatica (`amp=True`). La unica clase de salida es `diagram-detect-in-gate-paper`, lo que simplifica la cabeza de clasificacion a un unico objetivo binario de deteccion de region grafica.

No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento, mas alla de que el modelo se orienta a paginas de examenes tecnicos y documentos academicos. Los ejemplos publicados son paginas sinteticas de 1190x1684 pixeles (A4 a 2x) con licencia CC0, lo que sugiere un conjunto de validacion controlado. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un detector y no de un modelo generativo.

## Capacidades

- Deteccion de regiones graficas en paginas de documentos: diagramas de ingenieria, esquemas de circuitos, figuras mecanicas y civiles, graficas y diagramas de flujo.
- Salida de cajas delimitadoras con coordenadas en pixeles y puntuacion de confianza por deteccion.
- Filtrado de paginas solo texto (ejemplo negativo con 0 detecciones).
- Pre-recorte automatico de figuras candidatas con relleno de espacio en blanco configurable (por defecto 15 px).
- Salida en JSON con metadatos de imagen (ancho, alto) y lista de detecciones.
- Superposicion opcional de rejilla de coordenadas en pixeles sobre la imagen anotada.
- Inferencia por linea de comandos y por API de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Digitalizacion de bancos de preguntas de examenes: el detector localiza las figuras en cada pagina renderizada del PDF y permite recortarlas para asociarlas a la pregunta correspondiente en una base de datos estructurada.
- Preprocesado para OCR: al aislar las regiones graficas, el OCR de Tesseract se aplica solo a las zonas de texto, evitando ruido y errores de reconocimiento en diagramas.
- Extraccion asistida por VLM: los recortes con relleno se envian a un modelo vision-lenguaje para describir o transcribir el contenido del diagrama, reduciendo el coste frente a procesar la pagina completa.
- Filtrado de paginas sin contenido grafico: el modelo descarta paginas solo texto (0 detecciones) en flujos de ingestion masivos, ahorrando procesamiento posterior.
- Curacion manual asistida: la salida JSON con coordenadas y confianza permite a revisores humanos validar y corregir rapidamente las detecciones antes de publicar el contenido.
- Procesamiento por lotes en CPU: con unos 129 ms por pagina en CPU (unas 7,75 paginas por segundo), puede ejecutarse en servidores sin GPU para digitalizar volumenes moderados de examenes.
- Enriquecimiento de repositorios de apuntes tecnicos: deteccion de circuitos y graficas en libros de texto para construir indices visuales o buscadores por figura.

## Benchmarks y rendimiento

Metricas de validacion almacenadas en el checkpoint (mejor fitness, epoca 41 de 50):

| Metrica | Valor |
|---|---|
| Precision (B) | 0,92816 (92,82 %) |
| Recall (B) | 0,92306 (92,31 %) |
| mAP@50 (B) | 0,96389 (96,39 %) |
| mAP@50-95 (B) | 0,72493 (72,49 %) |

Metricas en la epoca final (50): Precision 0,90763, Recall 0,96429, mAP@50 0,95863, mAP@50-95 0,72152.

Latencia de inferencia en CPU (torch 2.8.0+cpu, sin CUDA), 5 ejecuciones por pagina de 1190x1684 tras calentamiento:

| Metrica | Valor |
|---|---|
| Latencia media global | 129,01 ms por pagina (~7,75 paginas/s) |
| Rango entre ejecuciones | 103,28 ms - 225,81 ms |

Ejemplos de deteccion publicados (conf >= 0,25):

| Pagina | Categoria | Detecciones | Confianza(s) | Latencia media CPU |
|---|---|---|---|---|
| `engineering_diagram.png` | Diagrama de viga | 1 | 0,8956 | 140,28 ms |
| `circuit_diagram.png` | Circuito RC con op-amp | 1 | 0,7961 | 134,45 ms |
| `graph_plot.png` | Grafica de respuesta en frecuencia | 1 | 0,5914 | 113,72 ms |
| `flowchart.png` | Diagrama de flujo | 2 (solapadas) | 0,5087, 0,4357 | 135,95 ms |
| `text_only_negative.png` | Pagina solo texto | 0 | — | 120,67 ms |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de validacion internas; no hay comparacion con otros detectores.

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeno (3,1 M de parametros, pesos de 6,5 MB), por lo que cabe holgadamente en cualquier GPU consumer; la VRAM necesaria es minima (del orden de cientos de MB incluyendo el runtime de PyTorch).
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Despliegue: Ultralytics (API de Python y CLI), con soporte nativo de exportacion a formatos como ONNX o TensorRT segun la libreria Ultralytics (no documentado explicitamente en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos 129 ms por pagina en CPU (~7,75 paginas/s); en GPU la latencia seria considerablemente menor, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYQDeck Diagram Detector (este) | 3,1 M | Deteccion de diagramas en documentos (1 clase) | 640x640 | AGPL-3.0 | Hugging Face |
| YOLOv8n base (Ultralytics) | ~3,2 M | Deteccion de objetos genericos (COCO, 80 clases) | 640x640 | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros detectores de layout documental | no disponible | Deteccion de regiones de layout | no disponible | no disponible | no disponible |

La comparacion directa con otros detectores especializados en layout documental no esta disponible en la informacion proporcionada. El referente mas cercano es el propio YOLOv8n base del que deriva, con la diferencia de que este modelo esta especializado en una unica clase de diagrama.

## Limitaciones y advertencias

- Clase unica generica: no distingue subtipos (circuito, grafica, diagrama de flujo); todas las figuras se etiquetan como `diagram-detect-in-gate-paper`.
- Cajas solapadas en diagramas altos o dispersos: con `conf=0.25` e `iou=0.7` pueden aparecer cajas secundarias solapadas (observado en `flowchart.png`); subir a `--conf 0.50` o bajar `--iou` reduce duplicados.
- Etiquetas y terminales pequenos cerca de bordes: las cajas pueden quedar muy ajustadas a etiquetas de ejes o simbolos de tierra; se recomienda usar `crop.py --padding 15` para incluir margen.
- No se documenta el dataset de entrenamiento ni su diversidad, por lo que la generalizacion a dominios distintos de examenes tecnicos es incierta.
- Riesgo de falsos negativos o positivos en figuras poco convencionales o de bajo contraste, dado el tamano reducido del modelo.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede restringir su integracion en productos comerciales cerrados; verificar con asesoria legal antes de uso en produccion.
- No procesa texto ni lenguaje; no es adecuado para tareas de VLM, razonamiento o generacion.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/raiyanhasan/pyqdeck-diagram-detector
- Ultralytics (framework y licencia): https://ultralytics.com/license
