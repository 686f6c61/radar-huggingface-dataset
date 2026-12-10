# vincent1512/vida-flaw-localization

## Resumen

vida-flaw-localization es un repositorio de pesos de deteccion de objetos orientado a la localizacion de defectos de calidad de imagen en el conjunto de datos ViDA-UGC. Lo publica el autor vincent1512 como material asociado a un proyecto academico (articulo enviado a FJCAI 2027) del repositorio GitHub `PTIT-CLC-HK1-2026-2027/vida-research`, que permanece privado. No es un modelo de lenguaje: son pesos de detectores entrenados con la libreria Ultralytics sobre un pipeline de object-detection.

El repositorio contiene dos familias de detectores finales, RT-DETR-L y YOLO11l, entrenados con tres tasas de aprendizaje distintas y una transformacion de datos denominada `pixel_safe`. El objetivo es delimitar con cajas las regiones de una imagen que presentan degradaciones de calidad (los seis tipos de defecto del benchmark ViDA-UGC). El mejor resultado publicado es un Box F1 a IoU 0,5 de 0,479 en test para RT-DETR-L.

Es relevante para quien trabaje en evaluacion de calidad de imagen (IQA) a nivel local, no solo global: aporta pesos listos para inferencia y una comparativa reproducible entre un detector transformer (RT-DETR) y uno convolucional (YOLO11) bajo el mismo protocolo. El repo ocupa 2,6 GB e incluye tambien un adaptador LoRA de Qwen2-VL-2B usado en una prueba exploratoria que el autor excluye de la comparativa principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR-L (detector transformer) y YOLO11l (detector convolucional), via Ultralytics |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 768x768) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch; no se documentan variantes GGUF/ONNX/INT8) |
| Idiomas soportados | no disponible (no aplica; tarea visual) |
| Licencia | AGPL-3.0 para los pesos YOLO11l y RT-DETR-L; Apache-2.0 para el adaptador LoRA de Qwen2-VL-2B |
| Formato de pesos | `.pt` (PyTorch/Ultralytics); el repo incluye tambien `safetensors` segun tags |

## Arquitectura y entrenamiento

Se entrenan dos detectores sobre el dataset ViDA-UGC (`DY-Evalab/ViDA-MIPI-dataset`, licencia BSD-3), con anotaciones de cajas asignadas por anotadores humanos para seis tipos de defecto. La configuracion es identica para ambos modelos: batch 8 con acumulacion hasta 64, optimizador AdamW, maximo 100 epocas con parada temprana tras 20 epocas sin mejora, entrada cuadrada de 768 pixeles y aumento de datos `pixel_safe` (volteo horizontal, volteo vertical y mosaico de 4 imagenes, sin alteraciones de color). La eleccion de no tocar el color es coherente con la tarea: perturbaciones cromaticas falsearian las etiquetas de calidad.

RT-DETR-L es un detector end-to-end basado en transformer con asignacion de consultas, mientras que YOLO11l es un detector convolucional de una etapa. El protocolo evalua Box F1 a IoU 0,5 promediado sobre los seis tipos de defecto, con 1.106 imagenes por conjunto y una sola semilla (42). La seleccion de epocas y umbral de confianza se hizo sobre validacion, por lo que el autor advierte que las cifras de val son ligeramente optimistas. El repositorio incluye ademas un adaptador LoRA de Qwen2-VL-2B de una prueba inicial (E0) que no entra en la comparativa principal.

## Capacidades

- Deteccion y localizacion de regiones con defectos de calidad de imagen mediante cajas delimitadoras.
- Clasificacion implicita del tipo de defecto entre las seis categorias de ViDA-UGC.
- Inferencia sobre imagenes redimensionadas a 768x768.
- Dos alternativas de detector (RT-DETR-L y YOLO11l) con tres tasas de aprendizaje cada una, para comparacion.
- Pesos listos para cargar con la libreria Ultralytics.
- Incluye checkpoints intermedios por epoca y ejecuciones de sondeo (`probe_*`).
- No soporta tool calling, agentes, texto ni capacidades multilingues: es exclusivamente vision por computador.

## Casos de uso

- Control de calidad en pipelines de captura de imagenes: el detector marca las zonas degradadas de cada imagen para que un sistema posterior decida si se descarta o se reprocesa, usando RT-DETR-L por su mayor F1 en test (0,479).
- Auditoria de datasets de imagen: localizar automaticamente defectos en lotes de imagenes antes de usarlos para entrenar otros modelos, evitando contaminar el conjunto con muestras de baja calidad.
- Monitorizacion de camaras y dispositivos IoT: YOLO11l ofrece un detector convolucional mas ligero en inferencia que el transformer, adecuado para hardware con recursos limitados.
- Investigacion en IQA local: servir de linea base reproducible para comparar metodos de localizacion de defectos sobre ViDA-UGC con el mismo protocolo (Box F1 a IoU 0,5, 1.106 imagenes, semilla 42).
- Preprocesado en sistemas de vision medica o industrial: delimitar regiones sospechosas de degradacion antes de un analisis posterior, siempre con supervision humana dada la ambiguedad de las cajas.
- Comparativa de arquitecturas: usar los seis entrenamientos publicados para estudiar el efecto de la tasa de aprendizaje y de la familia de detector en una tarea de calidad de imagen.
- Etiquetado asistido: generar propuestas de cajas que un anotador humano revise y corrija, acelerando la creacion de nuevos conjuntos anotados.

## Benchmarks y rendimiento

Resultados publicados por el autor (Box F1 a IoU 0,5, media de 6 tipos de defecto, 1.106 imagenes por conjunto, semilla 42):

| Modelo | Fichero | Val | Test |
|---|---|---|---|
| RT-DETR-L, lr 1e-3 | `vast_det_final/runs/rtdetr-l_lr0.001_pixel_safe_s42/weights/best.pt` | 0,497 | 0,479 |
| YOLO11l, lr 3e-4 | `vast_det_final/runs/yolo11l_lr0.0003_pixel_safe_s42/weights/best.pt` | 0,453 | 0,433 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un detector de la clase RT-DETR-L o YOLO11l a 768x768 suele requerir del orden de 2 a 6 GB de VRAM en FP32/FP16, pero el autor no publica medidas.
- GPU recomendadas: no especificadas por el autor. Por tamano de modelo, una RTX 3090/4090 o una A100/H100 son suficientes para inferencia y para reentrenamiento con batch 8 y acumulacion a 64.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la libreria Ultralytics (carga directa de `.pt`); exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (Box F1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-DETR-L (este repo) | no disponible | 768x768 | 0,479 | AGPL-3.0 | Publico en HF |
| YOLO11l (este repo) | no disponible | 768x768 | 0,433 | AGPL-3.0 | Publico en HF |
| Qwen2-VL-2B + LoRA (prueba E0) | ~2B | no aplica | no incluido en la tabla principal | Apache-2.0 | Adaptador en el repo |

No se dispone de otros modelos comparables con resultados sobre ViDA-UGC en la informacion proporcionada; los pesos COCO originales de Ultralytics no se incluyen en el repositorio.

## Limitaciones y advertencias

- Entrenado con una sola semilla y un unico conjunto de datos (ViDA-UGC), lo que limita la generalizacion a otros dominios de imagen.
- Las cajas de defecto son intrinsecamente ambiguas, segun reconoce el autor, lo que introduce ruido en las etiquetas y en la evaluacion.
- El redimensionado a 768 pixeles del lado largo puede eliminar ruido fino y romper bloques, afectando a la deteccion de defectos pequenos.
- Las cifras de validacion estan ligeramente sesgadas al alza porque epocas y umbral de confianza se eligieron sobre val.
- Licencia AGPL-3.0 en los pesos de deteccion: el uso comercial en productos cerrados exige revisar las obligaciones de copyleft de Ultralytics.
- El repositorio de codigo fuente en GitHub es privado, lo que dificulta la reproducibilidad completa del pipeline de entrenamiento y evaluacion.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a vision) ni rendimiento multilingue.
- El adaptador LoRA de Qwen2-VL-2B es una prueba exploratoria y no debe tomarse como resultado principal.

## Enlaces

- Hugging Face: https://huggingface.co/vincent1512/vida-flaw-localization
- Dataset ViDA-UGC: https://huggingface.co/datasets/DY-Evalab/ViDA-MIPI-dataset
- Licencia Ultralytics (AGPL-3.0): https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Repositorio de codigo (privado): `PTIT-CLC-HK1-2026-2027/vida-research` en GitHub
- Modelo base del adaptador LoRA: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
