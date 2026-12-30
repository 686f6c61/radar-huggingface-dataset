# SadikNawazAI/sn-safety-wear-detector

## Resumen

SN Safety Wear Detector es un repositorio de Hugging Face publicado por SadikNawazAI (Sadik Nawaz) que documenta un proyecto de visión por computador orientado a la detección de equipos de protección individual (EPI, o PPE por sus siglas en inglés) en imágenes y vídeo. Se presenta como un «scaffold» (esqueleto de proyecto) con scripts de inferencia para imagen estática y webcam, apoyados en la interfaz Python de Ultralytics YOLO y con pesos en formato PyTorch (`best.pt`).

El punto crítico es que el repositorio no incluye pesos entrenados: la propia model card indica que el ZIP no contiene el fichero de pesos porque «no se han proporcionado todavía» y pide al usuario que coloque su propio `best.pt`. Por tanto, no existe un artefacto desplegable listo para usar, ni información sobre arquitectura concreta (versión de YOLO), tamaño, dataset de entrenamiento o métricas.

Su relevancia es limitada y de carácter educativo o de andamiaje: sirve como plantilla reproducible para montar un detector de EPI con Ultralytics, pero no permite evaluar calidad de detección ni sustituye en ningún caso a inspecciones humanas de seguridad, tal y como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia de detectores de un solo paso; version concreta no disponible) segun la interfaz Ultralytics empleada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; tamano de entrada no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin etiquetas de idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, compatible con Ultralytics); los pesos no se incluyen en el repositorio |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de las etiquetas `object-detection`, `computer-vision`, `pytorch` y `yolo`, y de la indicación de que los scripts usan la interfaz Python de Ultralytics YOLO. No se especifica si se trata de YOLOv5, YOLOv8, YOLO11 u otra variante, ni el tamaño (nano, small, medium, etc.). Tampoco hay información sobre el número de clases de EPI detectadas más allá de la referencia genérica a «safety wear (PPE)», ni sobre el fichero `config/model_config.yaml` que habría que editar según el mapeo de clases del usuario.

No hay datos de entrenamiento: no se indica número de imágenes, composición del dataset, resolución de entrenamiento, número de épocas, técnicas de aumento de datos ni proceso de validación. Tampoco se documenta ninguna innovación técnica (attention lineal, decodificación especulativa, destilación, etc.). La única información operativa es el flujo de trabajo: colocar `best.pt`, ejecutar `inference/predict.py --source <imagen> --weights best.pt` o `inference/camera.py --weights best.pt --camera 0`.

## Capacidades

- Detección de objetos en imágenes estáticas mediante `inference/predict.py`, con salida de cajas y etiquetas de clase (mapeo de clases a definir por el usuario).
- Detección en flujo de vídeo en tiempo real desde webcam mediante `inference/camera.py`, con cierre de ventana pulsando `q`.
- Integración con el ecosistema Ultralytics a través de su API Python, lo que permite reutilizar utilidades de entrenamiento, validación y exportación de esa librería.
- Capacidad de reentrenamiento o sustitución de pesos: el repositorio funciona como plantilla para cualquier modelo Ultralytics compatible con `.pt`.
- Clasificación de EPI (cascos, chalecos y similares) solo si el usuario aporta un modelo entrenado con esas clases; el repositorio no incluye ese modelo.
- Soporte de tool calling, agentes, razonamiento multi-paso, multilingüismo, modo de pensamiento, visión descriptiva o audio: no disponible.

## Casos de uso

- Monitorización de obra con webcam: ejecutando `inference/camera.py --weights best.pt --camera 0` sobre una cámara IP o USB se obtendría detección de EPI en tiempo real, siempre que el usuario haya entrenado antes el modelo con las clases adecuadas.
- Auditoría de imágenes de inspección: procesar por lotes las fotografías tomadas por supervisores con `inference/predict.py` para triar visualmente posibles incumplimientos antes de la revisión humana.
- Prototipado de un sistema de vigilancia industrial: usar el proyecto como base para integrar un detector YOLO en un pipeline mayor de analítica de planta, sustituyendo el `.pt` por un modelo propio.
- Formación y docencia en visión por computador: el andamiaje permite a estudiantes entender el ciclo completo (instalación de requisitos, carga de pesos Ultralytics, inferencia sobre imagen y vídeo) con muy poca configuración.
- Punto de partida para etiquetado y reentrenamiento: el repositorio y su `config/model_config.yaml` sirven de esqueleto para adaptar el mapeo de clases a un conjunto propio de EPI y entrenar con Ultralytics.
- Pruebas de concepto en entornos de bajo presupuesto: el requisito de pesos propios y la licencia MIT facilitan experimentar localmente antes de comprometerse con una plataforma comercial.
- Integración en cámaras de borde: al ser un detector de un solo paso exportable desde Ultralytics, podría desplegarse en dispositivos con GPU integrada o aceleradores, aunque el repositorio no documenta ninguna exportación a ONNX o TensorRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos entrenados ni métricas de detección (mAP, precisión, recall, FPS) sobre ningún dataset.

## Requisitos de hardware

- VRAM para inferencia: no disponible, ya que depende del tamaño de YOLO elegido (nano, small, medium, large, xlarge) y del `.pt` que aporte el usuario; no hay pesos que medir.
- GPU recomendadas: no disponible. Cualquier GPU compatible con PyTorch y CUDA puede ejecutar la interfaz de Ultralytics; no se documentan requisitos mínimos.
- GPU de consumo: no disponible. Los modelos YOLO de la familia Ultralytics suelen caber en GPU de consumo de gama media, pero el repositorio no confirma qué variante use.
- Modo CPU: no documentado; la ejecución en CPU es posible con Ultralytics, sin cifras de rendimiento.
- Opciones de despliegue: la model card solo menciona la API Python de Ultralytics (`py -m pip install -r requirements.txt`). No se documenta exportación a vLLM, llama.cpp, Ollama, TGI, ONNX, TensorRT ni OpenVINO.
- Latencia y throughput: no disponibles; no se han publicado mediciones de FPS ni de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos incluidos | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SN Safety Wear Detector | Scaffold YOLO para EPI | No | no disponible | MIT | Hugging Face, repositorio sin pesos |
| Ultralytics YOLO (modelos oficiales) | Detector de objetos | Si | Segun variante (no disponible en la informacion) | AGPL-3.0 / comercial | Repositorio y Hugging Face de Ultralytics |
| YOLOv5 (ultralytics/yolov5) | Detector de objetos | Si | Variantes nano a xlarge | GPL-3.0 | Repositorio GitHub |
| Detectores de EPI basados en YOLO en Hugging Face | Detector de objetos | Variable segun repositorio | no disponible | Variable | Hugging Face |

La comparativa con detectores específicos de EPI entrenados no puede completarse con datos concretos: el repositorio analizado no publica pesos y no se dispone en la información proporcionada de modelos comparables con métricas verificadas.

## Limitaciones y advertencias

- No incluye pesos: el fichero `best.pt` debe aportarlo el usuario; el repositorio no es directamente desplegable.
- Ausencia total de métricas: sin mAP, precisión, recall ni evaluación sobre datasets, no es posible determinar su fiabilidad.
- Clases de EPI no definidas: la model card no enumera qué tipos de protección detecta; depende del mapeo del `.pt` aportado.
- Advertencia explícita del autor: «This is an experimental aid, not a substitute for trained human safety inspections. Do not rely on it as the sole basis for workplace safety decisions».
- Riesgo de falsos positivos y negativos no cuantificado: en aplicación real de seguridad laboral una detección errónea puede derivar en decisiones incorrectas.
- Dependencia de la versión de Ultralytics: los scripts asumen un `.pt` compatible, y una versión distinta de la librería puede provocar errores de carga o de mapeo de clases.
- Licencia MIT del repositorio, pero con posible contaminación por la licencia AGPL-3.0 de Ultralytics al usar su código y sus modelos: conviene revisar el cumplimiento en uso comercial.
- Sin descargas ni «likes» en el momento de la publicación (0 y 0), y creado el 2026-12-30: se trata de un repositorio recién publicado y sin validación comunitaria.
- Idiomas y sesgos: no aplica directamente a modelos de visión, pero no se documenta el sesgo en escenarios de iluminación, ángulo, oclusiones o diversidad de uniformes.
- No se documenta manejo de vídeo de alta resolución ni de múltiples cámaras simultáneas.

## Enlaces

- Hugging Face: https://huggingface.co/SadikNawazAI/sn-safety-wear-detector
- Repositorio de Ultralytics (dependencia declarada en los scripts): no se enlaza en la información disponible
- Paper, blog, demo o repositorio GitHub del autor: no disponible
