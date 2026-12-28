# todo1111/drawing-ocr-det-z2c-plain

## Resumen

`drawing-ocr-det-z2c-plain` es un detector de objetos basado en RF-DETR en su variante LargeDeprecated, publicado por el usuario todo1111 en Hugging Face. El modelo parte de pesos preentrenados en COCO y se ha ajustado (fine-tuning) durante 8 epocas con un kit de entrenamiento llamado `drawing-ocr-v15-kit`, usando un conjunto de datos sintetico identificado como `todo1999/drawing-ocr-synth-z2c-plain-1500`. Su proposito aparente es la deteccion de elementos en dibujos o documentos para un pipeline de OCR.

El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0. Se trata de un modelo muy reciente (creado y actualizado el 28 de diciembre de 2026) sin descargas ni likes registrados, y sin pipeline de inferencia declarado en la ficha de Hugging Face. La model card es minima: no incluye descripcion de clases detectadas, resolucion de entrada, ni resultados de benchmarks.

Su relevancia es limitada por el momento: es un experimento de ajuste fino de RF-DETR para un dominio muy concreto (deteccion orientada a OCR sobre dibujos), publicado como artefacto reproducible junto con los scripts y metricas de entrenamiento. Para evaluarlo en produccion seria necesario inspeccionar el repositorio (pesos, `metrics.csv`, `train.log`) y validar el dominio de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante LargeDeprecated), detector de objetos basado en DETR con backbone preentrenado en COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best_ema.pth`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia RF-DETR, en concreto la variante denominada LargeDeprecated, inicializada desde pesos preentrenados en COCO. RF-DETR es una arquitectura de deteccion basada en transformers (DETR) con un backbone de extraccion de caracteristicas; en esta ficha no se detallan el backbone concreto, el numero de parametros ni la resolucion de entrada.

El ajuste fino se realizo con el script `train/det_train.py` del kit `drawing-ocr-v15-kit`, sin modificaciones, usando los hiperparametros `--size LargeDeprecated --epochs 8 --batch 2 --accum 8 --lr 2e-4`. El conjunto de entrenamiento es `todo1999/drawing-ocr-synth-z2c-plain-1500`, de caracter sintetico segun su nombre. Los pesos publicados corresponden al mejor checkpoint EMA (`checkpoint_best_ema.pth`). La model card menciona `metrics.csv` con el mAP de validacion por epoca y `train.log` con los registros de entrenamiento, pero no se reproducen los valores numericos en la informacion disponible. No se indica si hubo aumentos de datos, destilacion, RLHF/DPO ni otras tecnicas adicionales.

## Capacidades

- Deteccion de objetos en imagenes orientada a flujos de OCR sobre dibujos o documentos (dominio inferido del nombre y del dataset sintetico).
- Salida de cajas delimitadoras y clases segun el esquema de RF-DETR; las clases concretas no estan documentadas en la informacion disponible.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingue ni de generacion de texto: es un modelo de vision, no un modelo de lenguaje.
- No se documentan capacidades especiales (modo thinking, vision multimodal generativa, audio, etc.).

## Casos de uso

- Digitalizacion de planos y dibujos tecnicos: el detector localizaria regiones de interes (texto, simbolos, anotaciones) para pasarlas despues a un motor de OCR; es adecuado porque el ajuste fino se ha hecho sobre datos sinteticos de ese tipo de contenido.
- Extraccion de campos en formularios escaneados: combinado con un OCR posterior, permitiria recortar las zonas con texto antes de reconocer caracteres, reduciendo el coste computacional del OCR.
- Preprocesado en pipelines de documento: integrado como etapa de deteccion previa a un modelo de reconocimiento de texto, para segmentar regiones y ordenar la lectura.
- Prototipado de investigacion en deteccion para OCR: al publicarse junto con los scripts de entrenamiento y metricas, sirve como punto de partida reproducible para experimentar con RF-DETR en dominios sinteticos.
- Filtrado y clasificacion previa de imagenes en un repositorio documental: detectar si una imagen contiene elementos textuales o graficos antes de decidir si se envia al OCR.
- Evaluacion comparativa de detectores en un dominio especifico: usar el checkpoint como linea base frente a otros detectores (YOLO, DETR estandar) en el mismo conjunto sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo `metrics.csv` con el mAP de validacion por epoca, pero no se incluyen los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia general de la familia RF-DETR Large, se suele requerir una GPU con al menos 8-16 GB de VRAM en FP16, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del repositorio (0,5 GB) es plausible que quepa en GPU de consumo modernas, pero no se confirma.
- Opciones de despliegue: el checkpoint es PyTorch (`.pth`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision). El kit `drawing-ocr-v15-kit` sugiere un script de inferencia propio, no incluido en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa. Como alternativas de la misma categoria (deteccion de objetos para OCR en documentos) podrian considerarse detectores genericos como YOLOv8/YOLOv11 o DETR/RF-DETR preentrenados en COCO, pero no se dispone de sus resultados en este dominio sintetico ni de cifras comparables.

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-det-z2c-plain | no disponible | no aplica | no disponible (solo `metrics.csv` sin valores) | Apache 2.0 | Hugging Face, 0 descargas |
| RF-DETR (base COCO) | no disponible | no aplica | no disponible en este dominio | no disponible en la informacion | disponible publicamente |
| YOLOv8/YOLOv11 | no disponible | no aplica | no disponible en este dominio | AGPL/GPL segun variante | disponible publicamente |
| DETR estandar | no disponible | no aplica | no disponible en este dominio | Apache 2.0 | disponible publicamente |

## Limitaciones y advertencias

- Modelo muy reciente y sin validacion externa: 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion.
- La model card no documenta clases detectadas, resolucion de entrada, ni el esquema de salida; es imprescindible revisar el repositorio antes de usarlo.
- Entrenado sobre un dataset sintetico (`todo1999/drawing-ocr-synth-z2c-plain-1500`): puede haber brecha de dominio respecto a documentos reales (escaneos, fotos, ruido, variaciones de iluminacion).
- Solo 8 epocas de ajuste fino con batch 2 y acumulacion 8: riesgo de sobreajuste o de convergencia insuficiente; no se publican curvas de validacion en la informacion disponible.
- La variante del modelo se llama "LargeDeprecated": el propio nombre sugiere que la arquitectura base esta marcada como obsoleta en RF-DETR, lo que puede afectar al mantenimiento y soporte.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en produccion.
- No se documentan sesgos, riesgos de alucinacion (no aplica a un detector) ni limitaciones de idioma.
- No se proporciona informacion sobre cuantizacion, ONNX/TensorRT ni despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-det-z2c-plain
- Dataset de entrenamiento: `todo1999/drawing-ocr-synth-z2c-plain-1500` (referenciado en la model card; no se proporciona URL directa)
- Kit de entrenamiento: `drawing-ocr-v15-kit` (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
