# pavan-yadav-sde/surface-defect-segmentation

## Resumen

Surface defect segmentation es un conjunto de cinco checkpoints de segmentación semántica para la detección de cuatro tipos de defectos (`defect_a` a `defect_d`) en tiras de acero en escala de grises de 128 × 800 píxeles. Lo publica el autor pavan-yadav-sde (Pavan Kumar Yadav, 24f1001768) como proyecto del curso Deep Learning & Generative AI, con licencia MIT y pesos en formato PyTorch `.pth`.

El paquete incluye modelos FPN con encoder ResNet-101 y ResNet-50, una U-Net con ResNet-50 y una ResSE-UNet entrenada desde cero, construidos con la librería `segmentation-models-pytorch`. Es relevante como referencia reproducible de un pipeline completo de inspección visual industrial: define entradas de tres canales (intensidad normalizada, contraste local y magnitud de borde Sobel), umbrales por tipo de defecto, filtrado por área mínima y una regla de validación explícita sobre 1.140 tiras reservadas.

El repositorio ocupa 0,6 GB e incluye un Space de demostración en Hugging Face y el código de inferencia en un repositorio de GitHub. No es un modelo de lenguaje: no tiene parámetros activos tipo MoE, ni ventana de contexto, ni capacidades de tool calling o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FPN (ResNet-101 y ResNet-50), U-Net (ResNet-50) y ResSE-UNet desde cero |
| Parametros totales | no disponible (no se indica el recuento por checkpoint) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 128 × 800 píxeles) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en `.pth` (PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`ckpt_fpn101_bal.pth`, `ckpt_fpn50_bal_s2.pth`, `ckpt_fpn50_bal.pth`, `ckpt_resnet50_bal_r2.pth`, `ckpt_scratch_res.pth`) |

## Arquitectura y entrenamiento

Se publican cinco variantes de segmentación binaria multiclase (4 mapas de logits, uno por tipo de defecto). Las cuatro primeras usan encoders ResNet preentrenados dentro de `segmentation-models-pytorch`: FPN con ResNet-101, FPN con ResNet-50 (dos semillas, `ckpt_fpn50_bal.pth` y `ckpt_fpn50_bal_s2.pth`) y U-Net con ResNet-50. La quinta, `ckpt_scratch_res.pth`, es una ResSE-UNet entrenada desde cero con bloques de atención tipo squeeze-and-excitation.

La entrada de los modelos preentrenados tiene 3 canales: intensidad normalizada, contraste local y magnitud de borde Sobel. Para el modelo desde cero se repite tres veces el canal de intensidad normalizada. La salida son 4 mapas de logits; el postprocesado aplica sigmoide, umbral por tipo (0,15 / 0,15 / 0,25 / 0,35), área mínima (100 / 100 / 100 / 150 píxeles) y una compuerta adicional (0 / 0 / 0,5 / 0,7).

La métrica de validación es 0,7 × Dice de primer plano + 0,3 × precisión en tiras vacías, evaluada sobre 1.140 tiras reservadas con una regla fija (umbral 0,3 y área mínima 100). No se detallan en la información disponible el número de tokens, el tamaño del conjunto de entrenamiento, la composición del dataset ni si se aplicó aumento de datos o técnicas de balanceo más allá de la denominación `_bal` de los checkpoints.

## Capacidades

- Segmentación semántica de cuatro tipos de defecto superficial (`defect_a`, `defect_b`, `defect_c`, `defect_d`) sobre tiras de acero en escala de grises de 128 × 800 píxeles.
- Extracción de características manuales en la entrada: intensidad normalizada, contraste local y magnitud de borde Sobel.
- Inferencia por modelo individual o en conjunto (ensemble) de los cinco checkpoints, con generación de `submission.csv` mediante el script `src/inference.py`.
- Postprocesado configurable por tipo de defecto: umbral de probabilidad, área mínima y compuerta.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inspección visual en línea de tiras de acero: el modelo segmenta defectos píxel a píxel sobre imágenes de 128 × 800, lo que permite calcular área, posición y tipo de defecto por tira para descartar o marcar material en una línea de producción.
- Control de calidad con umbrales por tipo: los umbrales diferenciados (0,15 / 0,15 / 0,25 / 0,35) y las áreas mínimas (100 / 100 / 100 / 150) permiten ajustar la sensibilidad de cada clase según el coste de falsos positivos y falsos negativos en planta.
- Priorización de revisiones humanas: el filtrado por área mínima y compuerta reduce el número de alarmas y envía solo las regiones candidatas a un operario, lo que es útil cuando el volumen de tiras es alto y la revisión manual es el cuello de botella.
- Análisis de tendencias de defectos: al separar cuatro clases por tira y registrar su área, se pueden agregar series temporales por turno o por lote para detectar degradación de rodillos, temple o recubrimiento.
- Prototipado e investigación docente: el paquete incluye cinco arquitecturas comparables (FPN-101, FPN-50 con dos semillas, U-Net-50 y ResSE-UNet) y una métrica de validación explícita, lo que sirve como referencia reproducible para comparar encoders preentrenados frente a entrenamiento desde cero.
- Integración en pipelines de inspección existentes: los pesos `.pth` se cargan con `segmentation-models-pytorch` y `huggingface_hub`, y el script `src/inference.py` genera un `submission.csv`, lo que facilita incorporar el modelo a un sistema de visión ya desplegado.
- Evaluación de robustez de modelos de segmentación en entornos industriales: la métrica compuesta (Dice de primer plano y precisión en tiras vacías) es un punto de partida para medir el equilibrio entre detección y falsas alarmas en escenarios con muchas imágenes sin defecto.

## Benchmarks y rendimiento

Puntuación de validación = 0,7 × Dice de primer plano + 0,3 × precisión en tiras vacías, sobre 1.140 tiras reservadas con regla fija (umbral 0,3, área mínima 100).

| Checkpoint | Arquitectura | Puntuación de validación |
|---|---|---|
| `ckpt_fpn101_bal.pth` | FPN, ResNet-101 | 0,727 |
| `ckpt_fpn50_bal_s2.pth` | FPN, ResNet-50 (segunda semilla) | 0,724 |
| `ckpt_fpn50_bal.pth` | FPN, ResNet-50 | 0,720 |
| `ckpt_resnet50_bal_r2.pth` | U-Net, ResNet-50 | 0,704 |
| `ckpt_scratch_res.pth` | ResSE-UNet desde cero | no disponible |

No se han publicado resultados de benchmarks adicionales (IoU por clase, precisión/recall por tipo de defecto, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 0,6 GB, por lo que un único checkpoint en FP32 debería caber holgadamente en GPUs de consumo; el ensemble de los cinco modelos requiere cargar varios checkpoints a la vez.
- GPU recomendadas: no se especifican. Por el tamaño de los encoders (ResNet-50 y ResNet-101 con FPN o U-Net) y la resolución de entrada (128 × 800), el modelo es viable en GPUs de consumo como RTX 3060 o superiores, y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: previsiblemente sí, aunque el autor no publica mediciones de VRAM ni de latencia.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` y `huggingface_hub`; el repositorio de GitHub incluye `requirements.txt` y `src/inference.py`. No se mencionan exportaciones a ONNX, TensorRT, TorchScript ni integraciones con servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna, el propio paquete permite comparar cinco arquitecturas:

| Modelo | Arquitectura | Puntuación de validación | Licencia |
|---|---|---|---|
| `ckpt_fpn101_bal.pth` | FPN, ResNet-101 | 0,727 | MIT |
| `ckpt_fpn50_bal_s2.pth` | FPN, ResNet-50 | 0,724 | MIT |
| `ckpt_fpn50_bal.pth` | FPN, ResNet-50 | 0,720 | MIT |
| `ckpt_resnet50_bal_r2.pth` | U-Net, ResNet-50 | 0,704 | MIT |
| `ckpt_scratch_res.pth` | ResSE-UNet desde cero | no disponible | MIT |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre tiras de 128 × 800 píxeles de un único dataset; otras resoluciones o relaciones de aspecto pierden precisión según el propio autor.
- `defect_b` es una clase rara, por lo que sus resultados son los menos fiables.
- No se documenta el tamaño del conjunto de entrenamiento, la composición del dataset ni el origen de las imágenes, lo que dificulta evaluar la generalización a otras acerías o condiciones de iluminación.
- No se publican métricas desagregadas por clase (IoU, precisión, recall) ni curvas de calibración; la puntuación compuesta de validación puede ocultar diferencias entre tipos de defecto.
- El postprocesado (umbrales, área mínima y compuerta) está ajustado a la regla de validación del autor; cambiarlo puede alterar sustancialmente el equilibrio entre detección y falsas alarmas.
- Riesgo de sobreajuste al dominio: al ser un proyecto de curso con un único dataset, no hay evidencia de robustez frente a cambios de cámara, iluminación o acabado superficial.
- Licencia MIT: permite uso comercial y modificación, pero no incluye garantías ni soporte; el autor no ofrece mantenimiento ni versionado de los pesos.
- No hay información sobre sesgos demográficos ni sociales porque el modelo no procesa datos de personas, pero sí puede heredar sesgos del dataset de imagen industrial (por ejemplo, infrarrepresentación de ciertos tipos de defecto).
- Riesgo de alucinación en sentido estricto no aplica (no es generativo), pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, especialmente en clases raras.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la última actualización es del 25 de noviembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/pavan-yadav-sde/surface-defect-segmentation
- Código en GitHub: https://github.com/PAVAN2005-LAB/dl-24f1001768-t32026-
- Checkpoint FPN ResNet-101: https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation/resolve/main/ckpt_fpn101_bal.pth
- Checkpoint FPN ResNet-50 (segunda semilla): https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation/resolve/main/ckpt_fpn50_bal_s2.pth
- Checkpoint FPN ResNet-50: https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation/resolve/main/ckpt_fpn50_bal.pth
- Checkpoint U-Net ResNet-50: https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation/resolve/main/ckpt_resnet50_bal_r2.pth
- Checkpoint ResSE-UNet desde cero: https://huggingface.co/pavan-yadav-sde/surface-defect-segmentation/resolve/main/ckpt_scratch_res.pth
