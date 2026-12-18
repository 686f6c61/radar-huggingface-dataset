# Zelote07/debiaising_model

## Resumen

Zelote07/debiaising_model no es un modelo generativo, sino un repositorio de auditoria de sesgo publicado en Hugging Face. Contiene un notebook (`celeba_yolo_bias_audit.ipynb`) que mide si el detector de caras `arnabdhar/YOLOv8-Face-Detection` rinde de forma homogenea entre distintos grupos demograficos usando el dataset CelebA. El analisis aplica pruebas chi-cuadrado con correccion de Bonferroni, ratios del tipo "regla de las 4/5", regresion logistica ajustada y analisis interseccional para identificar atributos de CelebA asociados a brechas de rendimiento.

El repositorio no incluye pesos del modelo auditado ni datos: CelebA (1,3 GB) se descarga via `torchvision.datasets.CelebA` o, si falla el cupo de Google Drive, desde un espejo publico de Kaggle (`jessicali9530/celeba-dataset`) que el notebook convierte al formato de torchvision. La licencia es MIT y el codigo esta pensado para ejecutarse en un Space de Hugging Face con SDK Docker y plantilla JupyterLab, o en local con `pip install -r requirements.txt`.

Es relevante para equipos que despliegan sistemas de vision por computador y necesitan evidencias cuantitativas de equidad antes de ponerlos en produccion, especialmente en aplicaciones de deteccion facial con implicaciones regulatorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de auditoria (notebook) sobre un detector YOLOv8 externo |
| Parametros totales | No disponible (los pesos pertenecen a `arnabdhar/YOLOv8-Face-Detection`) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible; el notebook usa FP16 en GPU y FP32 como respaldo |
| Idiomas soportados | No disponibles (el codigo y la documentacion estan en frances) |
| Licencia | MIT |
| Formato de pesos | No aplica; el repositorio contiene un notebook `.ipynb` y `requirements.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su componente tecnico es un pipeline de evaluacion estadistica aplicado sobre las predicciones de un detector YOLOv8 de caras. El flujo descarga CelebA (split `test`, 19 962 imagenes por defecto), ejecuta inferencia con el detector, cachea las predicciones en disco y calcula metricas de rendimiento condicionadas por atributos de CelebA.

Sobre esas metricas se aplican contrastes estadisticos: pruebas chi-cuadrado con correccion de Bonferroni para controlar comparaciones multiples, ratios de seleccion equivalentes a la "regla de las 4/5" empleada en auditorias de impacto adverso, regresion logistica ajustada para aislar el efecto de atributos confundentes y analisis interseccional para detectar brechas que no aparecen en analisis marginales. El notebook tambien calibra una degradacion artificial de baja resolucion hasta alcanzar un tasa de fallo objetivo (`TARGET_FAIL_LOWRES`, por defecto 0,25).

La inferencia usa FP16 en GPU, con una salvaguarda que revierte a FP32 si el FP16 degrada las detecciones, y una exclusion explicita para las GTX 16xx, que segun la model card devuelven detecciones erroneas en FP16.

## Capacidades

- Auditoria de sesgo de un detector de caras YOLOv8 sobre el dataset CelebA.
- Calculo de metricas de rendimiento condicionadas por atributos demograficos de CelebA.
- Contrastes estadisticos: chi-cuadrado con correccion de Bonferroni, ratios tipo "regla de las 4/5", regresion logistica ajustada y analisis interseccional.
- Calibracion de una degradacion de baja resolucion hasta un tasa de fallo objetivo configurable.
- Cache de predicciones en disco para reutilizar resultados entre ejecuciones.
- Ejecucion en Space de Hugging Face (Docker + JupyterLab) o en local con Jupyter.
- Configuracion por variables de entorno (`CELEBA_ROOT`, `SPLIT`, `MAX_IMAGES`, `CONF_THR`, `TARGET_FAIL_LOWRES`).
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Auditoria previa a produccion de un sistema de deteccion facial: ejecutar el notebook sobre CelebA y revisar los ratios tipo "regla de las 4/5" por atributo antes de aprobar el despliegue de un detector YOLOv8 en un producto.
- Cumplimiento normativo de IA: generar evidencias cuantitativas de equidad (p-valores corregidos por Bonferroni, regresiones ajustadas) para expedientes de evaluacion de impacto en sistemas de vision.
- Analisis interseccional de fallos: identificar combinaciones de atributos (por ejemplo, genero y edad) donde el detector falla de forma desproporcionada aunque los analisis marginales no muestren brecha.
- Estudio de robustez a baja resolucion: usar `TARGET_FAIL_LOWRES` para calibrar una degradacion controlada y medir si ciertos grupos pierden rendimiento antes que otros en condiciones de imagen degradada.
- Reproducibilidad de investigacion: clonar el repositorio, fijar `SPLIT` y `MAX_IMAGES` y reproducir el analisis con cache de predicciones para comparar variantes del detector.
- Formacion interna de equipos de ML: usar el notebook como plantilla docente para explicar pruebas estadisticas de equidad aplicadas a vision por computador.
- Integracion en un pipeline de evaluacion continua: ejecutar el notebook en un Space con almacenamiento persistente (`/data`) para revisar el sesgo de nuevas versiones del detector sin redescargar CelebA en cada iteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de rendimiento del detector auditado ni de las pruebas estadisticas; los resultados se obtienen al ejecutar el notebook sobre CelebA.

## Requisitos de hardware

- GPU recomendada segun la model card: Nvidia T4 small en un Space de Hugging Face (hardware de pago por uso).
- VRAM estimada: no disponible de forma explicita; el notebook admite ejecucion en GPU con FP16 y dispone de respaldo en FP32.
- Ejecucion en CPU: viable pero lenta, dado que implica inferencia sobre 19 962 imagenes del split `test` por defecto.
- Almacenamiento: CelebA ocupa aproximadamente 1,3 GB; se recomienda un volumen persistente en `/data` para cachear el dataset y las predicciones.
- Despliegue: Space de Hugging Face con SDK Docker y plantilla JupyterLab, o ejecucion local con `jupyter lab celeba_yolo_bias_audit.ipynb` tras `pip install -r requirements.txt`.
- Latencia y throughput: no disponibles.
- Advertencia de hardware: las GTX 16xx producen detecciones erroneas en FP16 segun la model card, por lo que quedan excluidas de la ruta FP16.

## Comparativa con modelos similares

No disponible. El repositorio es una herramienta de auditoria, no un modelo, y la informacion proporcionada no incluye herramientas comparables de auditoria de sesgo en vision por computador.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe tratarse como un checkpoint de deteccion de caras ni de generacion de texto.
- Los pesos y la arquitectura del detector auditado pertenecen a `arnabdhar/YOLOv8-Face-Detection`; el rendimiento observado depende de ese modelo externo y de su version.
- Las conclusiones de sesgo estan acotadas al dataset CelebA y al split configurado; no son extrapolables sin mas a otros dominios o poblaciones.
- La descarga de CelebA via `torchvision` puede fallar por cupos de Google Drive; el notebook recurre a un espejo de Kaggle, lo que introduce una dependencia externa adicional.
- El analisis estadistico con multiples comparaciones exige aplicar la correccion de Bonferroni incluida; interpretar p-valores sin corregir puede inflar falsos positivos.
- Las GTX 16xx devuelven detecciones erroneas en FP16 segun la model card.
- La documentacion y el codigo estan en frances; no hay version en castellano.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no ofrece garantias sobre el detector auditado ni sobre el dataset CelebA, que tiene sus propias condiciones de uso.
- No se han publicado metricas de rendimiento ni validaciones externas del propio notebook.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zelote07/debiaising_model
- Detector auditado: https://huggingface.co/arnabdhar/YOLOv8-Face-Detection
- Creacion de Space en Hugging Face: https://huggingface.co/new-space
- Mirror de CelebA en Kaggle: `jessicali9530/celeba-dataset` (sin URL directa en la informacion proporcionada)
