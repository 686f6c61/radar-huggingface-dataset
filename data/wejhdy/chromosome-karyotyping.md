# wejhdy/chromosome-karyotyping

## Resumen

`wejhdy/chromosome-karyotyping` es un conjunto de pesos entrenados para un pipeline de cariotipado cromosomico automatico a partir de imagenes de metafase con bandas G. El autor es el usuario de Hugging Face `wejhdy`, y el diseno sigue el trabajo de Al-Kharraz et al. (IEEE Access, 2020) sobre reconocimiento de anomalias numericas cromosomicas mediante deep learning. El repositorio no contiene una libreria de inferencia empaquetada, sino cuatro checkpoints (dos detectores y dos clasificadores) que deben integrarse en el proyecto `karyotype` del autor para ejecutar el pipeline completo.

El sistema resuelve dos tareas encadenadas: primero localiza cada cromosoma en la imagen de metafase (deteccion de una sola clase) y despues asigna cada recorte a una de las 24 clases cromosomicas humanas (1-22, X, Y) para, finalmente, contar y senalar posibles anomalias numericas. La deteccion funciona con una precision muy alta (mAP@0.5 de 0.987 con YOLOv8s), pero la clasificacion es debil: el mejor clasificador (Swin-Tiny) alcanza solo un 43,8 % de exactitud en 24 clases, lejos de lo utilizable en un contexto clinico.

La relevancia del repositorio es, por tanto, la de un artefacto de investigacion reproducible mas que la de un modelo listo para produccion. Su valor esta en los pesos de deteccion, en el pipeline de preprocesado documentado y en la evaluacion honesta de sus limitaciones, que el propio autor declara explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (deteccion), Mask R-CNN R101-FPN (deteccion), Swin-Tiny (clasificacion), DenseNet-121 (clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en precision original PyTorch) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (Ultralytics YOLOv8), `.pth` (`state_dict` de PyTorch / Detectron2) |
| Tamano del repositorio | 0.6 GB |
| Entrada | Imagenes de metafase con bandas G; recortes de 224 x 224 px |
| Numero de clases | 1 (deteccion) y 24 (clasificacion: 1-22, X, Y) |

## Arquitectura y entrenamiento

El pipeline combina dos etapas. La deteccion se ofrece en dos variantes: YOLOv8s (Ultralytics 8.3.205, `imgsz` 960) y Mask R-CNN con backbone ResNet-101-FPN en modo box-only sobre Detectron2. La clasificacion se ofrece tambien en dos variantes: Swin-Tiny (`swin_tiny_patch4_window7_224` de `timm`) y DenseNet-121 de torchvision. Los pesos de los clasificadores son `state_dict` planos de PyTorch con orden de clases alfabetico: `A1 A2 A3 B4 B5 C10 C11 C12 C6 C7 C8 C9 D13 D14 D15 E16 E17 E18 F19 F20 G21 G22 X Y`.

Los detectores se entrenaron sobre un dataset privado de 2.000 imagenes de metafase anotadas (1.600 de entrenamiento y 400 de validacion). Los clasificadores se entrenaron con recortes procedentes de un dataset privado de 5.000 imagenes de metafase que contienen 229.852 cromosomas etiquetados. Ninguno de los datasets se distribuye. Un detalle critico del entrenamiento es que ambos clasificadores se entrenaron con backbone ImageNet congelado y solo aprendieron la capa final, lo que provoca un subajuste severo y explica sus bajas metricas.

El preprocesado es parte integral del modelo: el detector recibe la metafase mejorada mediante canal verde, CLAHE y desenfoque gaussiano; cada recorte se mejora con CLAHE, filtro bilateral y non-local means, y se rellena (sin deformar) hasta 224 x 224. El script `scripts/infer.py` del proyecto aplica este preprocesado automaticamente.

## Capacidades

- Deteccion de cromosomas en imagenes de metafase con bandas G (una sola clase, "cromosoma").
- Clasificacion de recortes cromosomicos en 24 clases (autosomas 1-22, cromosomas sexuales X e Y).
- Conteo de cromosomas por clase para senalar anomalias numericas (por ejemplo, trisomias).
- Pipeline end-to-end de inferencia mediante `scripts/infer.py` del proyecto `karyotype`.
- No dispone de tool calling, function calling ni capacidades de agente.
- No procesa texto, audio ni video; es exclusivamente un modelo de vision aplicada a imagen medica.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Investigacion en vision medica: servir de linea base reproducible para experimentos de deteccion y clasificacion cromosomica, comparando YOLOv8s frente a Mask R-CNN y Swin-Tiny frente a DenseNet-121 sobre el mismo pipeline de preprocesado.
- Docencia y prototipado: demostrar un flujo completo de cariotipado automatico (deteccion, recorte, clasificacion y conteo) en asignaturas de deep learning aplicado a imagen medica, usando el detector de alto mAP como ejemplo de deteccion fiable.
- Generacion de recortes cromosomicos etiquetados: emplear el detector YOLOv8s (mAP@0.5 de 0.987) para extraer automaticamente recortes de cromosomas de nuevas metafases y construir datasets de clasificacion a mayor escala, que es precisamente el cuello de botella del propio modelo.
- Analisis de anomalias numericas en entornos de investigacion: contar las predicciones por clase para estudiar la distribucion de errores y detectar sesgos del clasificador antes de plantear mejoras (por ejemplo, descongelar el backbone).
- Benchmarking de detectores: comparar el rendimiento de YOLOv8s y Mask R-CNN en imagenes de microscopia con objetos pequenos y solapados, aprovechando que el autor publica metricas sobre 400 imagenes reservadas.
- Integracion en herramientas de anotacion asistida: usar el detector como preanotador en plataformas de etiquetado de metafases, reduciendo el trabajo manual de dibujar cajas sobre cada cromosoma, aunque la clasificacion final requeriria revision humana.

## Benchmarks y rendimiento

Evaluacion del autor: deteccion sobre 400 imagenes de metafase reservadas; clasificacion sobre 57.484 recortes de cromosomas reservados.

| Modelo | Tarea | Metrica | Resultado |
|---|---|---|---|
| YOLOv8s (imgsz 960) | Deteccion (1 clase) | mAP@0.5 | 0.987 |
| YOLOv8s (imgsz 960) | Deteccion (1 clase) | mAP@0.5:0.95 | 0.733 |
| Mask R-CNN R101-FPN (box-only) | Deteccion (1 clase) | AP@0.5 | 0.967 |
| Mask R-CNN R101-FPN (box-only) | Deteccion (1 clase) | AP | 0.687 |
| Swin-Tiny | Clasificacion (24 clases) | Accuracy | 43.8 % |
| Swin-Tiny | Clasificacion (24 clases) | micro-AUPRC | 0.443 |
| DenseNet-121 | Clasificacion (24 clases) | Accuracy | 28.9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, YOLOv8s a `imgsz` 960 y Swin-Tiny a 224 x 224 son modelos ligeros que caben holgadamente en GPUs de consumo; Mask R-CNN con R101-FPN es la variante mas exigente en memoria.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia bastar para inferencia de los modelos ligeros; para entrenamiento o para Mask R-CNN se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 y superiores, aunque el autor no publica cifras de VRAM.
- Opciones de despliegue: inferencia nativa con PyTorch; YOLOv8s mediante Ultralytics; Mask R-CNN mediante Detectron2; clasificadores mediante `timm` y torchvision. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de cariotipado automatico en la informacion proporcionada. Como referencia interna, la comparativa entre los propios checkpoints del repositorio es la siguiente:

| Modelo | Tarea | Metrica principal | Licencia |
|---|---|---|---|
| YOLOv8s | Deteccion | mAP@0.5 0.987 | no disponible |
| Mask R-CNN R101-FPN | Deteccion | AP@0.5 0.967 | no disponible |
| Swin-Tiny | Clasificacion 24 clases | Accuracy 43.8 % | no disponible |
| DenseNet-121 | Clasificacion 24 clases | Accuracy 28.9 % | no disponible |

## Limitaciones y advertencias

- Los clasificadores son debiles: se entrenaron con backbone ImageNet congelado y solo aprendieron la capa final, lo que provoca subajuste. El cariotipo resultante sera incorrecto con frecuencia y senalara anomalias numericas inexistentes.
- No apto para uso clinico: los checkpoints son de investigacion y no han sido validados para diagnostico. El propio autor lo declara explicitamente.
- Datos de entrenamiento privados y no distribuidos, lo que impide reproducir el entrenamiento o auditar la composicion del dataset.
- Licencia no especificada: no se puede asumir permiso para uso comercial ni para redistribucion.
- Riesgo de sesgo desconocido: al no publicarse la procedencia de las metafases (equipos, laboratorios, poblaciones), no es posible evaluar la generalizacion a otras condiciones de captura.
- Dependencia estricta del preprocesado: si la imagen de entrada no se procesa con el mismo pipeline (canal verde, CLAHE, filtros y padding a 224 x 224), el rendimiento caera de forma significativa.
- El orden de clases de los clasificadores es alfabetico y no numerico, un detalle facil de pasar por alto que puede producir etiquetados erroneos si se integra sin leer la documentacion.
- Sin soporte de cuantizacion documentado ni de formatos como GGUF u ONNX, lo que limita el despliegue en entornos de bajo consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wejhdy/chromosome-karyotyping
- Paper de referencia (Al-Kharraz et al., IEEE Access, 2020): https://doi.org/10.1109/ACCESS.2020.3019937
- Proyecto `karyotype` (codigo de preparacion, entrenamiento, evaluacion e inferencia): referenciado en la model card, sin URL directa disponible
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Detectron2: https://github.com/facebookresearch/detectron2
- `timm`: https://github.com/huggingface/pytorch-image-models
