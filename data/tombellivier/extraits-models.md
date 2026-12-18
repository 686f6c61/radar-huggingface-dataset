# TomBellivier/extraits-models

## Resumen

EXTRAITS models (v0.2.0) es un conjunto de pesos publicados por TomBellivier que da soporte al proyecto EXTRAITS, una herramienta de morfometría de insectos a partir de imágenes dorsales. El paquete combina dos componentes: un ensamble de cinco modelos YOLO-pose (uno por fold de validación cruzada) que predice 42 keypoints sobre el cuerpo del insecto, y una colección de clasificadores de bosque aleatorio de scikit-learn que determinan, para cada una de las 27 medidas derivadas de esos keypoints, si la medición es válida o no.

El modelo resuelve un problema concreto de biología computacional: automatizar la extracción de medidas morfológicas (longitud total, anchura de cabeza, longitudes de alas, fémur, tibia, tarsos, etc.) sobre especímenes fotografiados en vista dorsal, sustituyendo el trabajo manual de medición con regla o software de anotación. Los modelos de pose se ajustan finamente desde `yolo26n-pose.pt` de Ultralytics, con entrada de 640x640 píxeles, y el ensamble alcanza un oks_ap medio de 0,810 ± 0,007 en validación cruzada de 5 folds.

Es relevante ahora porque publica de forma abierta los pesos y las métricas de validación por medición, algo poco habitual en pipelines de morfometría, y porque la validez de cada medida se modela explícitamente en lugar de asumirse. La licencia AGPL-3.0 (heredada de Ultralytics YOLO) condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de 5 modelos YOLO-pose (Ultralytics, fine-tuned desde `yolo26n-pose.pt`) + 27 clasificadores Random Forest de scikit-learn (`.joblib`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos nativos Ultralytics; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 (pesos); código EXTRAITS bajo MIT |
| Formato de pesos | Pesos Ultralytics YOLO (`.pt`) para pose; `.joblib` (pickles de Python) para los clasificadores de validez |

## Arquitectura y entrenamiento

La parte de detección de keypoints es un ensamble de cinco detectores YOLO-pose, cada uno entrenado sobre un fold distinto de una validación cruzada agrupada (`kfold5_grouped_seed42_pooled`). Cada miembro predice 42 keypoints según el esquema `insect42_v1`, a partir de los cuales se derivan 27 mediciones morfológicas. La entrada es de 640x640 píxeles y los modelos parten de `yolo26n-pose.pt` de Ultralytics. La escala de la imagen (barra de escala o regla) se lee sin modelo entrenado, mediante procesamiento determinista.

La parte de validez de medición está formada por 27 clasificadores Random Forest independientes, uno por medida, entrenados con 1198 muestras cada uno. La clase positiva para la average precision es "unmeasurable", es decir, el clasificador predice si una medida concreta debe descartarse. Los datos de entrenamiento son imágenes dorsales de insectos de varias bases de imágenes de historia natural, anotadas para el proyecto GRIT; ni las imágenes ni las anotaciones son redistribuibles, por lo que no se publican. Los insectos cubiertos pertenecen a cuatro órdenes: Coleoptera, Diptera, Hymenoptera y Lepidoptera.

## Capacidades

- Detección de pose de insectos en vista dorsal con 42 keypoints por espécimen (`insect42_v1`).
- Derivación de 27 mediciones morfológicas a partir de los keypoints (longitud total, anchura y longitud de cabeza, distancia interocular, antenas, tórax, abdomen, distancia intertegular, alas anteriores y posteriores, fémur, tibia y tarso de patas traseras).
- Clasificación de validez por medición: cada Random Forest indica si la medida es fiable o debe marcarse como no medible.
- Lectura de escala (barra o regla) sin modelo entrenado, para convertir píxeles a unidades físicas.
- Procesado por lotes mediante la CLI de EXTRAITS (`extraits process -i <carpeta> -o results.csv`).
- Adaptación a nuevas imágenes mediante fine-tuning (`extraits finetune`).
- Verificación de integridad de los pesos por sha256 en la descarga (`extraits download-models`).
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Digitalización de colecciones entomológicas: procesar lotes de fotografías dorsales de especímenes de museo para obtener un CSV con 27 medidas por individuo, reduciendo el tiempo de medición manual con regla o con software de anotación.
- Estudios de morfometría comparada: comparar distribuciones de medidas (por ejemplo, longitud del ala posterior o distancia intertegular) entre órdenes o poblaciones, usando la columna de validez para filtrar medidas no fiables antes del análisis estadístico.
- Monitorización de polinizadores: medir abejas y otros himenópteros en programas de seguimiento, donde la distancia intertegular es un proxy habitual del tamaño corporal y el clasificador de validez alcanza MCC 0,930 en esa medida.
- Control de calidad de datasets de imágenes: usar los clasificadores de validez como filtro automático para descartar imágenes mal orientadas, ocluidas o con partes fuera de plano antes de entrenar otros modelos.
- Investigación en taxonomía y ecología: obtener rasgos morfológicos cuantitativos de coleópteros, dípteros, himenópteros y lepidópteros para análisis de forma, alometría o identificación asistida.
- Adaptación a una colección propia: ejecutar `extraits finetune` sobre imágenes nuevas del laboratorio o de una base concreta para reajustar los modelos de pose al dominio de captura (iluminación, fondo, cámara).
- Integración en pipelines de biología computacional: consumir el CSV resultante desde Python o R para análisis posteriores, con la ventaja de que la validez de cada medida viene ya etiquetada.

## Benchmarks y rendimiento

Evaluación del ensamble de pose (oks_ap en el fold retenido, 5 folds):

| Miembro | Fold retenido | oks_ap |
|---|---|---|
| `...fold0__pooled_yolo-tuned__e019aa15` | 0 | 0,809 |
| `...fold1__pooled_yolo-tuned__dc08bcf5` | 1 | 0,808 |
| `...fold2__pooled_yolo-tuned__9a1dc23c` | 2 | 0,820 |
| `...fold3__pooled_yolo-tuned__ef4ff9d8` | 3 | 0,801 |
| `...fold4__pooled_yolo-tuned__583de0c4` | 4 | 0,812 |
| Media del ensamble | — | 0,810 ± 0,007 |

Evaluación de los clasificadores de validez (n = 1198 por medida; clase positiva "unmeasurable"):

| Medida | MCC | Average precision | Balanced accuracy |
|---|---|---|---|
| total length | 0,281 | 0,523 | 0,612 |
| head width | 0,684 | 0,797 | 0,772 |
| head length | 0,486 | 0,575 | 0,768 |
| inter ocular distance | 0,616 | 0,806 | 0,748 |
| right antenna length | 0,325 | 0,474 | 0,657 |
| left antenna length | 0,288 | 0,439 | 0,638 |
| thorax width | 0,845 | 0,905 | 0,886 |
| abdomen width | 0,701 | 0,845 | 0,805 |
| abdomen length | 0,366 | 0,323 | 0,770 |
| intertegular distance | 0,930 | 0,945 | 0,944 |
| left hind wing length | 0,926 | 0,997 | 0,957 |
| right hind wing length | 0,894 | 0,996 | 0,939 |
| left hind wing width | 0,945 | 0,998 | 0,973 |
| right hind wing width | 0,924 | 0,996 | 0,960 |
| left fore wing length | 0,540 | 0,613 | 0,825 |
| right fore wing length | 0,549 | 0,641 | 0,798 |
| left fore wing width | 0,748 | 0,899 | 0,875 |
| right fore wing width | 0,757 | 0,918 | 0,881 |
| left hind leg length | 0,281 | 0,998 | 0,781 |
| left hind leg femur length | 0,202 | 0,997 | 0,605 |
| left hind leg tibia length | 0,636 | 0,946 | 0,814 |
| left hind leg tarsus length | 0,654 | 0,929 | 0,815 |
| right hind leg length | 0,193 | 0,997 | 0,670 |
| right hind leg femur length | 0,256 | 0,994 | 0,756 |
| right hind leg tibia length | 0,652 | 0,930 | 0,814 |
| right hind leg tarsus length | 0,715 | 0,930 | 0,846 |

No se han publicado resultados de benchmarks comparativos con otros modelos de pose en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tratarse de YOLO de la familia `n` (nano) con entrada 640x640, el modelo cabe con holgura en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA para PyTorch/Ultralytics es suficiente en la práctica, y el procesado también puede ejecutarse en CPU en lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior), dado el tamaño nano del backbone y la resolución de entrada.
- Opciones de despliegue: librería Ultralytics (PyTorch) para los modelos de pose; scikit-learn para los `.joblib`; la CLI oficial `extraits download-models` y `extraits process` como vía recomendada. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EXTRAITS models (v0.2.0) | Ensamble YOLO-pose + Random Forest | no disponible (backbone `yolo26n-pose`) | Entrada 640x640, 42 keypoints | oks_ap 0,810 ± 0,007 (5 folds) | AGPL-3.0 | Hugging Face |
| Ultralytics `yolo26n-pose.pt` | YOLO-pose genérico | no disponible | Entrada configurable | no disponible en la información | AGPL-3.0 | Ultralytics |
| Otros modelos de keypoint detection para insectos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación se limita al modelo base del que derivan los pesos.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con cuatro órdenes (Coleoptera, Diptera, Hymenoptera, Lepidoptera) en vista dorsal; otros órdenes o vistas (lateral, ventral) quedan fuera de distribución.
- Clasificadores de validez desiguales: varias medidas tienen MCC bajo (por ejemplo, longitud total 0,281, fémur de pata trasera izquierda 0,202, longitud de antena derecha 0,325), por lo que la etiqueta de validez no es fiable para esas medidas.
- Datos de entrenamiento no redistribuibles: ni las imágenes ni las anotaciones están publicadas, lo que dificulta auditar sesgos o reproducir el entrenamiento.
- Riesgo de alucinación de keypoints: como cualquier YOLO-pose, puede predecir keypoints con confianza en imágenes fuera de dominio o con oclusiones; el filtro de validez mitiga pero no elimina este riesgo.
- Licencia AGPL-3.0 en los pesos: derivada de Ultralytics YOLO; impone obligaciones de copyleft en servicios en red y puede ser incompatible con productos propietarios. El código EXTRAITS es MIT, pero los pesos no.
- Los `.joblib` son pickles de Python: solo deben cargarse desde una fuente de confianza; la CLI oficial verifica el sha256, pero una carga manual de un archivo manipulado implica ejecución de código arbitrario.
- Sin datos de latencia, throughput ni requisitos de VRAM publicados: la planificación de producción requiere medición propia.
- Idiomas y contexto: no aplica, al no ser un modelo de lenguaje; no debe esperarse ninguna capacidad textual.

## Enlaces

- Hugging Face: https://huggingface.co/TomBellivier/extraits-models
- Repositorio EXTRAITS: https://github.com/TomBellivier/EXTRAITS
- Ultralytics (modelos base YOLO-pose): https://github.com/ultralytics/ultralytics
- Proyecto GRIT: no disponible (referenciado en la model card sin enlace directo)
