# todo1111/drawing-ocr-det-z2c-slant

## Resumen

`drawing-ocr-det-z2c-slant` es un detector de objetos basado en RF-DETR (variante LargeDeprecated) entrenado por el usuario `todo1111` para la deteccion de elementos en dibujos tecnicos con inclinacion (slant), dentro de un pipeline de OCR sobre dibujos. El modelo parte de pesos preentrenados en COCO y se ha afinado durante 8 epocas con un dataset sintetico propio (`todo1999/drawing-ocr-synth-z2c-slant-1500`), usando el kit `drawing-ocr-v15-kit` sin modificaciones en su script de entrenamiento (`train/det_train.py`).

El repositorio ocupa 0,5 GB y se publica bajo licencia Apache 2.0. No se proporcionan datos sobre el numero de parametros, longitud de contexto (no aplica a un detector), idiomas ni resultados de benchmarks; la model card se limita a documentar el comando de entrenamiento, el dataset y los artefactos incluidos (`checkpoint_best_ema.pth`, `metrics.csv`, `train.log`). Su relevancia es acotada: es un componente especializado de un pipeline OCR propio, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante LargeDeprecated), detector de objetos basado en transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion visual, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch: `checkpoint_best_ema.pth`) |

## Arquitectura y entrenamiento

El modelo es un detector RF-DETR en la variante LargeDeprecated. RF-DETR es una familia de detectores de objetos construida sobre un backbone DETR (transformer de deteccion end-to-end), con asignacion bipartita de predicciones y sin necesidad de anchors ni NMS en la inferencia. En este caso se parte de pesos preentrenados en COCO y se realiza un ajuste fino sobre un dataset sintetico especifico de dibujos con inclinacion.

El entrenamiento se ejecuto con el script `train/det_train.py` del kit `drawing-ocr-v15-kit` sin cambios, con los hiperparametros `--size LargeDeprecated --epochs 8 --batch 2 --accum 8 --lr 2e-4`. El dataset utilizado es `todo1999/drawing-ocr-synth-z2c-slant-1500`, de caracter sintetico. Se conserva el mejor checkpoint segun la metrica EMA (`checkpoint_best_ema.pth`), y el repositorio incluye `metrics.csv` con el mAP de validacion por epoca y `train.log` con los registros de entrenamiento. No se documenta el numero de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos (bounding boxes) sobre imagenes de dibujos tecnicos, en particular con inclinacion (slant), segun el nombre y el dataset de entrenamiento.
- Salida de cajas delimitadoras por objeto, propia de la arquitectura DETR end-to-end (asignacion bipartita, sin NMS).
- Integracion dentro de un pipeline OCR sobre dibujos, como etapa de deteccion previa al reconocimiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues (no es un modelo de lenguaje).
- No se documenta soporte de tool calling, agentes ni modos especiales como thinking o vision generativa.

## Casos de uso

- Digitalizacion de planos y dibujos tecnicos: el detector localiza las regiones de interes (cajas de texto, anotaciones, simbolos) en imagenes con inclinacion, que luego se recortan y se envian a una etapa de reconocimiento OCR.
- Pipeline de OCR documental sobre dibujos sinteticos: al estar entrenado con `drawing-ocr-synth-z2c-slant-1500`, encaja en flujos que procesan dibujos generados o escaneados con rotacion, actuando como primera etapa de localizacion.
- Preprocesado para extraccion de anotaciones en CAD rasterizado: permite aislar etiquetas y cotas antes de pasarlas a un motor de reconocimiento de texto o de simbolos.
- Automatizacion de inventario de elementos en planos: las cajas detectadas pueden contarse y clasificarse para generar listados de componentes o anotaciones.
- Validacion de calidad en pipelines de sintesis de datos: al conocer el dataset de entrenamiento, se puede usar para comprobar si las detecciones sinteticas se localizan correctamente en imagenes generadas.
- Investigacion en detectores DETR especializados: sirve como punto de partida reproducible (script, hiperparametros y metricas incluidos) para experimentar con ajuste fino de RF-DETR en dominios de dibujo tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `metrics.csv` con el mAP de validacion por epoca y `train.log`, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,5 GB, lo que sugiere un checkpoint de tamaño moderado, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar si cabe en tarjetas como RTX 4090 o similares sin datos de parametros.
- Opciones de despliegue: no disponibles. Los pesos estan en formato `.pth` (PyTorch), por lo que se requiere cargarlos con el codigo del kit `drawing-ocr-v15-kit` o con una implementacion de RF-DETR compatible; no se documenta exportacion a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de parametros, rendimiento ni contexto de modelos comparables (otros detectores DETR o RF-DETR afinados para OCR sobre dibujos) en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (dibujos con inclinacion del dataset `drawing-ocr-synth-z2c-slant-1500`); su generalizacion a otros tipos de documentos o imagenes naturales no esta documentada.
- No se publican metricas numericas de rendimiento (mAP, precision, recall) en la informacion disponible, por lo que no se puede evaluar su calidad objetiva.
- Al ser un detector, no genera texto ni mantiene conversaciones; cualquier uso como modelo de lenguaje es inadecuado.
- No se documentan sesgos, pero al entrenarse con datos sinteticos puede heredar las distribuciones y artefactos del generador sintetico.
- La licencia Apache 2.0 permite uso comercial y modificaciones con atribucion; no obstante, el modelo base RF-DETR y el kit `drawing-ocr-v15-kit` pueden tener sus propias condiciones que conviene revisar antes de produccion.
- No se documentan requisitos de hardware ni formatos de despliegue, lo que dificulta su integracion directa en entornos de produccion sin trabajo adicional de ingenieria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, por lo que no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/todo1111/drawing-ocr-det-z2c-slant
- Dataset de entrenamiento: todo1999/drawing-ocr-synth-z2c-slant-1500 (referenciado en la model card; no se proporciona URL directa)
- Kit de entrenamiento: `drawing-ocr-v15-kit` (referenciado en la model card; no se proporciona URL directa)
