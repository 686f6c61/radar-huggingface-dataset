# thonypythony/yolo12l_custom_big_wave

## Resumen

`thonypythony/yolo12l_custom_big_wave` es un modelo de deteccion de objetos basado en Ultralytics YOLO11 (etiquetado como `base_model: Ultralytics/YOLO11`), afinado por el usuario thonypythony para detectar tres clases concretas en imagenes y video de surf: `surfer`, `surfboard` y `big_wave`. El repositorio no contiene una arquitectura propia ni pesos de un modelo de lenguaje, sino el resultado de un pipeline de anotacion, construccion de dataset y entrenamiento con Ultralytics sobre el checkpoint `yolo12l.pt` (variante large de la familia YOLO12), segun se desprende de la model card.

El modelo resuelve un problema acotado de vision por computador: la deteccion de surfistas, tablas y olas grandes en material audiovisual marino, donde los objetos son pequenos, parcialmente ocluidos y aparecen en escenas de alta variabilidad visual. Es relevante para desarrolladores que necesitan un detector especializado listo para integrar en pipelines de analisis de video deportivo, con un flujo reproducible de etiquetado (X-AnyLabeling, Label Studio) y entrenamiento documentado paso a paso.

La licencia es MIT y el tamano del repositorio es de 0,1 GB. No hay descargas ni likes registrados, y la model card esta redactada en ruso, con documentacion operativa del proceso de entrenamiento mas que de las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia YOLO12, checkpoint `yolo12l.pt`), derivado de Ultralytics YOLO11 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision); la documentacion del repo esta en ruso e ingles |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB; se menciona `yolo12l.pt` como punto de partida) |
| Clases detectadas | `surfer`, `surfboard`, `big_wave` |
| Formato de anotacion | YOLO HBB (Horizontal Bounding Box) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO, en concreto una variante large (`yolo12l`) entrenada con el framework Ultralytics. La model card describe el flujo completo: instalacion de `ultralytics`, `opencv-python` y `pyyaml`; extraccion de fotogramas con `extract_frames.py`; etiquetado manual en X-AnyLabeling o Label Studio; autoetiquetado con `auto_label_surf_new.py`; conversion masiva de anotaciones JSON a YOLO HBB mediante la exportacion integrada de X-AnyLabeling; fusion de etiquetas con `merge_labels.py`; construccion del dataset con `build_dataset.py` (con `CLASSES = ["surfer", "surfboard", "big_wave"]`) y entrenamiento con `train.py`.

El entrenamiento se ejecuto en una GPU RTX 4060 Ti, segun la ruta de salida `runs_4060ti/yolo12l_custom/`. Ultralytics genera automaticamente curvas de perdida, precision mAP, matrices de confusion y ejemplos de prediccion. No se documentan el numero de imagenes del dataset, el numero de epocas, el tamano de entrada, ni si hubo aumentos de datos o tecnicas de regularizacion especificas. Tampoco se indica si el modelo base fue YOLO11 o YOLO12 de forma consistente: las etiquetas de Hugging Face apuntan a `Ultralytics/YOLO11` como `base_model`, mientras que la model card menciona `yolo12l.pt`.

## Capacidades

- Deteccion de objetos en imagenes y video para tres clases: surfista, tabla de surf y ola grande.
- Inferencia sobre fotogramas extraidos de video (`extract_frames.py`) y prediccion con script propio (`predict_custom.py`).
- Flujo de autoetiquetado asistido (`auto_label_surf_new.py`) para acelerar la anotacion de nuevos fotogramas.
- Exportacion y conversion de anotaciones entre formatos (JSON de X-AnyLabeling a YOLO HBB).
- Entrenamiento reproducible con Ultralytics, con generacion automatica de metricas y graficos.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de lenguaje: es exclusivamente un modelo de vision.
- No se documentan capacidades de segmentacion (SEG), pose (POSE) ni cajas orientadas (OBB); la model card indica explicitamente que el formato usado es HBB.

## Casos de uso

- Analisis de video deportivo para competiciones de surf: el modelo permite detectar automaticamente surfistas, tablas y olas grandes en grabaciones, facilitando la indexacion de momentos clave y el montaje de resumenes.
- Monitorizacion de seguridad en playas: integrado en un pipeline de camaras, puede generar alertas cuando detecta surfistas en zonas de olas grandes, siempre como apoyo a la supervision humana.
- Etiquetado asistido de nuevos datasets: el script `auto_label_surf_new.py` permite preanotar fotogramas y reducir el trabajo manual en X-AnyLabeling antes de reentrenar.
- Investigacion en vision costera: cuantificacion de la presencia de surfistas y condiciones de ola a partir de video fijo, con el modelo como primer filtro de deteccion.
- Creacion de clips automaticos para redes sociales: `predict_custom.py` combinado con `ffmpeg` permite recortar y transcodificar los segmentos donde aparecen las clases detectadas.
- Control de calidad de material de archivo: revision automatica de bibliotecas de video para localizar escenas de surf y clasificarlas sin visionado manual.
- Base para reentrenamiento en dominios proximos: el pipeline documentado (`build_dataset.py`, `train.py`) sirve como plantilla para adaptar el detector a otras clases (por ejemplo, windsurf o kitesurf) cambiando `CLASSES`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que Ultralytics genera curvas de mAP y matrices de confusion en `runs_4060ti/yolo12l_custom/`, pero no se incluyen valores numericos de mAP, precision, recall ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (variante large de YOLO) y el repo de 0,1 GB, es un modelo ligero que cabe holgadamente en GPU de consumo.
- GPU de entrenamiento documentada: RTX 4060 Ti (8 GB o 16 GB, no se especifica), segun la carpeta de resultados `runs_4060ti/`.
- GPU recomendadas para inferencia: cualquier GPU NVIDIA consumer reciente (RTX 3060 en adelante) es suficiente; para procesamiento de video en tiempo real se recomienda RTX 4060 Ti o superior.
- Cabe en GPU consumer: si, el propio autor entreno en una RTX 4060 Ti.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX mencionada en la model card (`nvidia-modelopt[onnx]`, comentada), y en general los formatos de exportacion de Ultralytics (TensorRT, OpenVINO, CoreML) aunque no se detallan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo12l_custom_big_wave (este) | Detector YOLO large afinado | surfer, surfboard, big_wave | MIT | Hugging Face, 0 descargas |
| Ultralytics YOLO11 (base) | Detector generico COCO | 80 clases COCO | AGPL-3.0 / comercial | Ampliamente disponible |
| Ultralytics YOLO12l (base) | Detector generico COCO | 80 clases COCO | AGPL-3.0 / comercial | Ampliamente disponible |

No se dispone de datos de rendimiento del modelo afinado ni de comparativas publicadas con otros detectores especializados en surf. La ventaja diferencial frente a los modelos base es la especializacion en tres clases concretas; la desventaja es la ausencia de metricas publicadas y el escaso historial de uso (0 descargas, 0 likes).

## Limitaciones y advertencias

- No hay metricas publicadas (mAP, precision, recall), por lo que el rendimiento real en produccion es desconocido y debe validarse con un conjunto propio.
- El dataset de entrenamiento no esta documentado: se desconoce su tamano, diversidad de condiciones (luz, angulo, resolucion) y posible sesgo hacia las localizaciones o camaras usadas por el autor.
- Riesgo de falsos positivos y falsos negativos en escenas con oclusion, surfistas lejanos o mal tiempo, al no haber datos de evaluacion.
- La model card esta en ruso y mezcla instrucciones de entrenamiento con consejos ajenos al modelo (ffmpeg, VS Code), lo que dificulta extraer especificaciones tecnicas fiables.
- Inconsistencia en el modelo base: las etiquetas citan `Ultralytics/YOLO11` pero la card menciona `yolo12l.pt`; conviene verificar que checkpoint se uso realmente antes de reproducir el entrenamiento.
- La licencia del modelo es MIT, pero Ultralytics YOLO se distribuye bajo AGPL-3.0 con licencia comercial alternativa; el uso en produccion de pesos derivados de YOLO puede estar sujeto a esas condiciones y debe revisarse legalmente.
- El modelo solo detecta tres clases; no es util para tareas generales de vision ni para otras clases sin reentrenamiento.
- No se documentan formatos de pesos ni cuantizaciones disponibles, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/thonypythony/yolo12l_custom_big_wave
- Ultralytics YOLO (modelo base referenciado): https://huggingface.co/Ultralytics/YOLO11
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- X-AnyLabeling (herramienta de etiquetado): https://github.com/CVHub520/X-AnyLabeling
- Label Studio (herramienta de etiquetado): https://labelstud.io/
- Resultado de busqueda web sin relacion con el modelo: https://platform.muse.ai/
