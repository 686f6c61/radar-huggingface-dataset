# vikash128/mosquito-detector-yolo11m-V2

## Resumen

Mosquito detector (yolo11m) es un modelo de detección de objetos basado en YOLO11 en su variante mediana (yolo11m), ajustado mediante fine-tuning por el usuario vikash128 para la detección y clasificación de mosquitos en imágenes de teléfono tomadas en condiciones de baja luminosidad. El modelo distingue seis clases de mosquito: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus, lo que lo orienta a aplicaciones de vigilancia entomológica y salud pública.

Se distribuye a través de Hugging Face con la librería Ultralytics y el pipeline de object-detection. El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria. La model card reporta métricas de validación en un hold-out: mAP@0.5 de 0.3463 y mAP@0.5:0.95 de 0.2185.

Su relevancia es acotada y específica: cubre un nicho concreto (identificación de especies de mosquito en imágenes de baja luz) donde los detectores genéricos no ofrecen clases taxonómicas. No obstante, el rendimiento reportado es moderado y la documentación publicada es mínima, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante mediana, yolo11m), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; imgsz=640 en el ejemplo) |
| Tipos de cuantizacion | no disponible (formato de pesos .pt de PyTorch; cuantizaciones no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11m, un detector de objetos de una etapa perteneciente a la familia YOLO11 de Ultralytics. Se trata de una red convolucional con cuello de agregación de características y cabezal de detección, optimizada para inferencia en tiempo real. El ajuste se realizó mediante fine-tuning sobre el checkpoint yolo11m preentrenado, especializándolo en seis clases de mosquito y en imágenes de baja luminosidad capturadas con teléfono móvil.

No se dispone de información sobre el volumen del dataset de entrenamiento, su composición, el número de épocas, las técnicas de aumento de datos ni si se aplicaron estrategias específicas para baja luz (por ejemplo, normalización o aumentos de brillo y contraste). La model card únicamente reporta los resultados de validación sobre un hold-out, sin detallar la partición train/val/test ni el proceso de selección del mejor checkpoint. Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning sobre la arquitectura YOLO11.

## Capacidades

- Detección de objetos en imágenes: localiza instancias de mosquito mediante cajas delimitadoras.
- Clasificación taxonómica en seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Funcionamiento en condiciones de baja luminosidad, según declara el autor en la model card.
- Entrada de imagen con resolución configurable (el ejemplo usa imgsz=640) y umbral de confianza ajustable (conf=0.001 en el ejemplo).
- Integración con la librería Ultralytics: carga mediante `YOLO` y `hf_hub_download`, con API de predicción estándar.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Vigilancia entomológica de campo: procesar fotografías tomadas con teléfono por personal de salud pública para identificar especies de mosquito presentes en una zona y priorizar intervenciones de control vectorial.
- Monitorización de trampas con cámara: integrar el modelo en trampas automatizadas que capturan imágenes de insectos y clasifican la especie detectada para generar alertas tempranas.
- Estudios de distribución de especies: analizar lotes de imágenes recogidas en campañas de muestreo y obtener recuentos por especie como apoyo a mapas de riesgo.
- Aplicaciones móviles de ciencia ciudadana: permitir que usuarios envíen fotos de mosquitos y reciban una clasificación preliminar, sujeta a revisión por expertos.
- Triaje en laboratorio: preclasificar imágenes de baja calidad antes de la revisión manual, reduciendo el volumen de imágenes que requieren inspección experta.
- Investigación sobre detección en baja luz: servir como punto de partida (baseline) para experimentos de detección de insectos en condiciones de iluminación adversa, dado que el autor declara ese escenario como objetivo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de validación sobre el hold-out:

| Split | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|
| hold-out val | 0.3463 | 0.2185 |

No se han publicado resultados comparativos con otros modelos ni métricas por clase en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un detector yolo11m a imgsz=640 se sitúa típicamente en el rango de 1 a 3 GB según lote y precisión, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible; al ser un modelo de detección ligero, es compatible con GPU de consumo, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de la variante m de YOLO11, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: Ultralytics (Python), exportación a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría comparar con otros detectores de la familia YOLO11 (n, s, l, x) o con detectores genéricos como YOLOv8, pero no se han publicado datos que permitan una comparación rigurosa de rendimiento, licencia o disponibilidad para este fine-tuning concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-detector-yolo11m-V2 | no disponible | no aplica | mAP@0.5 0.3463 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: un mAP@0.5 de 0.3463 y un mAP@0.5:0.95 de 0.2185 indican una precisión limitada, insuficiente para decisiones críticas sin revisión humana.
- Licencia no especificada: la ausencia de licencia declarada impide conocer las restricciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Documentación mínima: no se detallan dataset, proceso de entrenamiento, particiones ni métricas por clase, lo que dificulta evaluar la robustez y la generalización.
- Riesgo de falsos positivos y negativos: con umbrales de confianza muy bajos (conf=0.001 en el ejemplo) el modelo puede generar detecciones espurias; es necesario calibrar el umbral para cada aplicación.
- Sesgo potencial hacia el dominio de entrenamiento: al estar ajustado sobre imágenes de teléfono en baja luz, su comportamiento en otros sensores, resoluciones o condiciones de iluminación no está documentado.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de su funcionamiento.
- Confusión entre especies: la clasificación taxonómica fina (seis clases con especies morfológicamente próximas) es propensa a errores, especialmente en imágenes de baja calidad.
- No apto para usos distintos a la detección visual: carece de capacidades de lenguaje, razonamiento o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/mosquito-detector-yolo11m-V2
- Documentación de Ultralytics (YOLO11): https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
