# sssyyw/qr-code-sentry

## Resumen
qr-code-sentry es un detector de objetos de una sola clase (`qr_code`) fine-tuneado a partir de RF-DETR Small, el detector basado en DETR de Roboflow. Lo publica el usuario sssyyw en Hugging Face y forma parte de la herramienta homónima qr-code-sentry, que combina este detector con el decodificador zxing-cpp para localizar todos los códigos QR de un fichero y marcar los que no se pueden decodificar. La arquitectura es RF-DETR (transformer con decoder de consultas de objetos) a 512 x 512 píxeles, con un tamaño de repositorio de 0,1 GB y pesos derivados de la variante Small preentrenada en COCO.

Es relevante porque aborda un problema concreto de procesamiento de documentos: encontrar códigos QR legibles o dañados en escaneos y fotografías sin confundirlos con otros simbologías (Data Matrix, Aztec, PDF417, códigos de barras 1D). Sobre un conjunto de test de 435 fotografías reales reporta 0,788 de mAP50:95 y 0,975 de mAP50 con el preprocesado recomendado, y 0,998 de precisión con 0,967 de recall a un umbral de 0,3 (0,005 falsos positivos por imagen). El modelo se distribuye bajo licencia Apache-2.0 y está pensado para integrarse en pipelines de escaneo y auditoría documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector basado en transformer, backbone y decoder DETR de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos; entrada de imagen a 512 x 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; los idiomas no son una magnitud aplicable) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (`qr-code-sentry-small.pth`) cargado con `rfdetr.from_checkpoint` |

## Arquitectura y entrenamiento
El modelo parte de RF-DETR Small preentrenado en COCO (Apache-2.0), un detector DETR con backbone y decoder basados en transformer que se ha ajustado a una única clase `qr_code`. El entrenamiento se realizó a 512 x 512 píxeles durante 20 épocas con batch efectivo de 16, learning rate de 1e-4 (1.5e-4 en el encoder), 1 época de warmup y EMA, sobre hardware Apple M-series (MPS) en aproximadamente 10 horas.

El conjunto de entrenamiento tiene 22.969 imágenes: 20.000 sintéticas, 2.708 fotografías reales de Roboflow (con sobremuestreo 4x) y 261 negativos solo con código de barras. Las sintéticas componen símbolos QR limpios sobre fotos de COCO con perspectiva, iluminación, reflejos, color, inversión, desenfoque, ruido, artefactos JPEG y oclusores aleatorios, además de símbolos sin etiquetar (Data Matrix, Aztec, PDF417, códigos de barras 1D) como distractores. La validación usó 1.995 imágenes (1.500 sintéticas, 271 de Roboflow y 224 de BoofCV) para seleccionar checkpoint, y el test final empleó 435 fotografías reales (134 de Roboflow, 237 de BoofCV y 64 negativos solo con código de barras).

El autor advierte de un detalle operativo importante: cuando se invoca `model.predict` directamente, hay que redimensionar la imagen a un máximo de 512 px en el lado largo con un método de remuestreo con promedio de área (por ejemplo `Image.Resampling.BOX` de PIL), porque `predict` redimensiona sin antialiasing por defecto; con ese paso el recall en el conjunto de test sube de 0,87 a 0,97.

## Capacidades
- Detección de objetos de una sola clase (`qr_code`): localiza la caja delimitadora de cada código QR en documentos y fotografías.
- Uso en documentos escaneados y fotos de cámara, incluidos códigos dañados o parcialmente ocluidos.
- Integración con el decodificador zxing-cpp a través de la herramienta qr-code-sentry para reportar todos los códigos QR de un fichero y marcar los no decodificables.
- Discriminación frente a otras simbologías usadas como distractores en entrenamiento (Data Matrix, Aztec, PDF417, códigos de barras 1D).
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multilingüe.
- Capacidad especial: el pipeline qr-code-sentry escanea la imagen por teselas para compensar códigos muy pequeños en páginas grandes.
- Salida de detección compatible con rfdetr (`model.predict`).

## Casos de uso
- Digitalización y auditoría documental: escanear PDFs o lotes de imágenes para inventariar todos los códigos QR presentes y verificar cuáles son decodificables, usando la herramienta `qr-code-sentry scan`.
- Trazabilidad en certificados y facturas: detectar el QR de un documento escaneado antes de extraer su contenido con zxing-cpp y asociarlo a un registro interno.
- Control de calidad en preimpresión: comprobar en la prueba de impresión que el QR está presente, completo y legible, marcando los dañados para reimprimir.
- Verificación de caducidad o autenticidad de etiquetas en producto físico: fotografía de etiqueta, detección con este modelo y decodificación posterior; útil donde el diseño de la etiqueta rompe lectores clásicos.
- Procesado de archivos históricos o mal escaneados: localizar QR dañados o parcialmente ocluidos que otros lectores no detectan, al haber sido entrenado con reflejos, ruido, artefactos JPEG y oclusores.
- Orquestación de pipelines de OCR: usar las cajas devueltas como región de interés antes de aplicar OCR o decodificación, evitando pasar imágenes completas a etapas posteriores.
- Automatización en sistemas de gestión de archivos: barrido masivo de carpetas con la librería `qr-code-sentry` para clasificar documentos con QR y emitir informes de los que fallan.

## Benchmarks y rendimiento
Evaluación sobre 435 fotografías reales retenidas (sin duplicados cercanos a las de entrenamiento), con el preprocesado recomendado:

| Fuente | Imágenes | Cajas | mAP50:95 | mAP50 |
|---|---:|---:|---:|---:|
| Total | 435 | 1.099 | 0.788 | 0.975 |
| Roboflow QR Code Detection v1 | 22 | 15 | 0.869 | 0.900 |
| Roboflow qr codes detection v2 | 112 | 414 | 0.736 | 0.970 |
| BoofCV benchmark | 237 | 670 | 0.812 | 0.980 |

Precisión, recall y falsos positivos por imagen (IoU 0.5) sobre las 435 imágenes:

| Umbral | Precisión | Recall | FP/imagen |
|---:|---:|---:|---:|
| 0.2 | 0.992 | 0.971 | 0.021 |
| 0.3 (por defecto) | 0.998 | 0.967 | 0.005 |
| 0.5 | 1.000 | 0.950 | 0.000 |
| 0.7 | 1.000 | 0.907 | 0.000 |

No hubo falsos positivos en las 64 fotografías solo con código de barras en ninguno de estos umbrales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; es un RF-DETR Small con pesos de 0,1 GB en disco y entrada de 512 x 512, por lo que la huella de memoria será propia de un detector Small y no de un LLM.
- GPU recomendadas: no disponible; el autor entrenó con GPU Apple M-series (MPS), lo que indica compatibilidad con aceleración MPS además de CUDA.
- Compatibilidad con GPU de consumo: no confirmada de forma explícita; el tamaño del checkpoint (0,1 GB) y la resolución de entrada sugieren que cabe en GPU consumer actuales, pero no hay datos publicados de VRAM en la información disponible.
- Opciones de despliegue: librería `rfdetr` (carga con `rfdetr.from_checkpoint` y ejecución con `model.predict`) y la herramienta CLI `qr-code-sentry` (`pip install qr-code-sentry`); no se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.
- Detalle operativo: redimensionar la entrada a un máximo de 512 px en el lado largo con remuestreo por promedio de área (por ejemplo `Image.Resampling.BOX`) cuando se llame a `model.predict` directamente.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. La alternativa más cercana es el modelo base RF-DETR Small de Roboflow (`roboflow/rf-detr-small`), preentrenado en COCO frente a este fine-tune de una sola clase, pero no se ofrecen métricas comparativas en la model card.

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sssyyw/qr-code-sentry | no disponible | imagen 512 x 512 | mAP50:95 0.788 / mAP50 0.975 en test propio | Apache-2.0 | Hugging Face, librería rfdetr |
| roboflow/rf-detr-small (base) | no disponible | imagen 512 x 512 | no disponible | Apache-2.0 | Hugging Face / GitHub de RoBoflow |
| Otros detectores QR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo de distribución en el entrenamiento: predominan fotos y composiciones sintéticas; los documentos impresos limpios son más fáciles, pero los diseños atípicos (logos superpuestos al código, módulos redondeados o en forma de punto, estilos de color fuertes) estaban poco representados.
- Códigos muy pequeños: por debajo de aproximadamente el 2,5 % del lado corto de la imagen quedan fuera de la distribución de entrenamiento; la herramienta qr-code-sentry compensa escaneando por teselas.
- Micro QR y rMQR no se incluyeron en el entrenamiento; zxing-cpp puede decodificarlos cuando son legibles.
- La mitad del conjunto BoofCV se usó para seleccionar checkpoint, por lo que su mitad de test no es totalmente independiente de la selección de modelo.
- Riesgo de falsos positivos: bajo en los umbrales evaluados (0,005 FP/imagen a 0,3; 0 FP en los 64 negativos solo con código de barras), pero no se reportan datos fuera de esa distribución.
- Licencia: los pesos se publican bajo Apache-2.0 como derivado de RF-DETR (Apache-2.0); los datos de entrenamiento provienen de terceros bajo sus propios términos, documentados en DATA.md. Conviene revisar esas condiciones antes de un uso comercial con datos propios.
- Es un detector, no un decodificador: por sí solo no lee el contenido del QR; hace falta zxing-cpp o similar para decodificar.
- La model card no indica parámetros totales ni requiere el uso de etiquetas think (no aplica a este modelo); no hay datos de cuantización publicados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sssyyw/qr-code-sentry
- Repositorio qr-code-sentry: https://github.com/sssyyw/qr-code-sentry
- Documentación de entrenamiento: https://github.com/sssyyw/qr-code-sentry/blob/main/docs/TRAINING.md
- Documentación de datos: https://github.com/sssyyw/qr-code-sentry/blob/main/docs/DATA.md
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
