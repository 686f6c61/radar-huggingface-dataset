# yehort/dfine-small-aerial-tank-v2

## Resumen

D-FINE-small Aerial Tank & Armored Vehicle Detector (v2) es un modelo de deteccion de objetos basado en la familia DETR, concretamente en la arquitectura D-FINE (Fine-grained Distribution Refinement, presentada como Spotlight en ICLR 2025). Lo desarrolla el autor independiente yehort y esta especializado en la deteccion de dos clases sobre imagenes aereas de dron: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado). El modelo parte de los pesos `ustc-community/dfine-small-coco` y se ha reentrenado especificamente para esta tarea.

El modelo resuelve un problema de vision por computador aplicada: la deteccion fiable de vehiculos militares en imagenes capturadas por UAV, un escenario con objetos pequenos, alta densidad y negativos dificiles (imagenes aereas sin vehiculos). Con 10,21 millones de parametros, se posiciona como una alternativa compacta frente a detectores YOLO y RT-DETR, y en la comparativa del propio autor ocupa el segundo puesto de rendimiento con menos de un tercio de los parametros del primer clasificado.

Es relevante porque demuestra que la cabeza de refinamiento de distribucion de D-FINE aporta ventajas medibles en tareas de objetos pequenos en imagenes aereas, y porque publica un benchmark cerrado y reproducible sobre 505 imagenes de validacion con negativos dificiles, lo que permite comparar arquitecturas de forma justa. La licencia es de todos los derechos reservados, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (familia DETR) con cabeza de refinamiento de distribucion (Fine-grained Distribution Refinement) y autodestilacion GO-LSD |
| Parametros totales | 10.249.905 (10,21 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de deteccion visual, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (otros, todos los derechos reservados) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un detector transformer de la familia DETR. D-FINE redefine la regresion de cajas delimitadoras como un proceso de refinamiento de distribucion (Fine-grained Distribution Refinement), sustituyendo la cabeza de regresion directa habitual en DETR por una representacion probabilistica que se refina iterativamente. Ademas incorpora autodestilacion mediante el mecanismo GO-LSD (Global Optimal Localization Self-Distillation), que transfiere conocimiento de las capas profundas a las superficiales para mejorar la localizacion. La cabeza original de COCO se reinicializo para dos clases y se ajusto fino.

El entrenamiento se realizo sobre `dataset_v2_coco`, una conversion a formato COCO de `dataset_v2` con 2.623 imagenes de entrenamiento. Se uso el `Trainer` de la libreria `transformers` durante 30 epocas, con batch de 8, tasa de aprendizaje 1e-4, schedule coseno, optimizador AdamW y precision fp16, sobre una NVIDIA A100-SXM4-80GB. La validacion se hizo sobre un conjunto bloqueado de 505 imagenes con 439 instancias de `tank`, 202 de `armored_vehicle` (incluyendo 32 imagenes BMP-1 y 32 de un simulador de UAV) y 137 imagenes aereas de negativos dificiles procedentes de VisDrone.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron para dos clases: `tank` (indice 0) y `armored_vehicle` (indice 1).
- Localizacion precisa de objetos pequenos gracias a la cabeza de refinamiento de distribucion.
- Discriminacion frente a negativos dificiles: solo 4 falsos positivos sobre 137 imagenes aereas sin vehiculos a confianza 0,25.
- Buen recall en subtipos especificos: 0,9697 sobre BMP-1 y 0,9212 sobre imagenes de simulador de UAV.
- Inferencia en tiempo real (39 ms por imagen en A100 con batch 1).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Vigilancia aerea con drones: el modelo procesa fotogramas de UAV y detecta vehiculos blindados en tiempo real (39 ms/imagen en A100), adecuado para sistemas de monitorizacion que requieren baja latencia y deteccion de objetos pequenos.
- Analisis de imagenes satelitales o de reconocimiento: con mAP@50 de 0,92, permite inventariar vehiculos militares en extensiones amplias de terreno a partir de capturas aereas.
- Verificacion de tratados y control de armamento: la deteccion automatizada de carros y blindados en imagenes aereas facilita el conteo y la localizacion de material en zonas de conflicto o desarme.
- Filtrado de falsos positivos en pipelines de vision: su bajo indice de falsos positivos sobre negativos dificiles (4/137) lo hace util como segunda etapa de verificacion en sistemas que ya detectan candidatos con modelos mas ligeros.
- Investigacion en arquitecturas DETR: sirve como referencia reproducible para comparar D-FINE frente a YOLO y RT-DETR en tareas de objetos pequenos, con un benchmark cerrado de 505 imagenes.
- Despliegue en sistemas de borde con ONNX: al exportarse a ONNX y tener solo 10,21 M de parametros, puede integrarse en plataformas con recursos limitados para procesamiento a bordo de dron.
- Evaluacion de modelos de deteccion en dominios de defensa: el conjunto de validacion con negativos de VisDrone y subtipos BMP-1 permite medir robustez en escenarios realistas antes de desplegar un detector en produccion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes aereas:

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,7100 |
| mAP@50 | 0,9200 |
| Tank AP@50 | 0,8986 |
| Armored Vehicle AP@50 | 0,9413 |
| UAV Tank Recall@0.5 | 0,9212 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos dificiles (conf=0,25) | 4/137 |
| Parametros | 10,21 M |
| Latencia en A100 (batch=1) | 39,00 ms/imagen |

Comparativa dentro de la familia evaluada por el autor (mismo benchmark):

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-small-v2 (este modelo) | 10,21 | 0,7100 | 0,9200 | 39,00 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |
| yolo11s-v3 | 9,43 | 0,5511 | 0,8731 | 17,35 |
| yolo11n-v1 | 2,61 | 0,5341 | 0,8803 | 7,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 10,21 M de parametros, la huella en memoria es minima; en fp32 los pesos ocupan aproximadamente 41 MB, y en fp16 unos 20 MB. La memoria adicional depende del tamano de imagen de entrada y del batch.
- GPU recomendadas: NVIDIA A100 para el rendimiento medido (39 ms/imagen). Cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPU de gama baja y posiblemente aceleradores integrados.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime para el formato exportado, y servidores de inferencia compatibles con ONNX. No se documentan integraciones especificas con vLLM, llama.cpp u Ollama, que no aplican a un detector visual.
- Latencia y throughput: 39,00 ms/imagen en A100 con batch 1 segun el autor; el throughput escala con el batch, aunque no se publican cifras para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| dfine-small-v2 (este modelo) | 10,21 | no aplica | 0,7100 | all-rights-reserved | Hugging Face |
| rfdetr-large-v2 | 33,62 | no aplica | 0,7868 | no disponible | Hugging Face (misma familia del autor) |
| yolo26n-v3 | 2,53 | no aplica | 0,5981 | no disponible | Hugging Face (misma familia del autor) |
| yolo11s-v3 | 9,43 | no aplica | 0,5511 | no disponible | Hugging Face (misma familia del autor) |

Frente a `rfdetr-large-v2`, este modelo pierde 0,077 puntos de mAP@50-95 pero usa un tercio de los parametros y es mas lento en A100 (39 ms frente a 16,43 ms). Frente a los YOLO de tamano similar, gana entre 0,16 y 0,21 puntos de mAP@50-95, a costa de mayor latencia que las variantes YOLO mas ligeras. La licencia restrictiva es una desventaja frente a alternativas de codigo abierto.

## Limitaciones y advertencias

- Licencia de todos los derechos reservados: no se permite uso comercial sin autorizacion expresa del autor; hay que contactar en `yehor.tereshchenko@outlook.com`.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`) y esta entrenado exclusivamente con imagenes aereas de dron; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos en escenarios visualmente similares; el benchmark reporta 4 falsos positivos sobre 137 negativos dificiles, lo que exige umbrales de confianza calibrados en produccion.
- Sesgos de dataset: el entrenamiento usa 2.623 imagenes, un volumen reducido; la composicion del dataset (fuentes, geografia, condiciones de iluminacion) no se detalla, lo que puede introducir sesgos no medidos.
- Contexto limitado: no es un modelo de lenguaje ni multimodal; no admite instrucciones en texto ni razonamiento, solo deteccion visual.
- Latencia superior a alternativas: 39 ms/imagen en A100 frente a 7-17 ms de varios YOLO, lo que puede ser limitante en despliegues de muy alta frecuencia de fotogramas.
- Sin datos sobre cuantizacion: no se documentan variantes cuantizadas ni su impacto en precision, lo que complica el despliegue en hardware de muy bajos recursos.
- Modelo de autor independiente con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/dfine-small-aerial-tank-v2
- Pesos base: https://huggingface.co/ustc-community/dfine-small-coco
- Paper D-FINE (ICLR 2025 Spotlight): no disponible en la informacion proporcionada
- Repositorio del autor con la familia completa de modelos: no disponible en la informacion proporcionada
- Contacto del autor: yehor.tereshchenko@outlook.com
