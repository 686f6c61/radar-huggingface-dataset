# StafLoker/LPN-FasterRCNN-parking-spot

## Resumen

LPN-FasterRCNN-parking-spot es un detector de objetos especializado en reconocimiento de ocupación de plazas de aparcamiento. Dada una fotografía de un aparcamiento, devuelve una caja delimitadora por plaza con su clase (`empty` u `occupied`) y una puntuación de confianza. Lo desarrolla el usuario StafLoker y se publica bajo licencia "other" en Hugging Face.

El modelo parte de un Faster R-CNN ResNet-50 FPN v2 de `torchvision` con pesos preentrenados en COCO, que se ajusta sobre el conjunto Meta-PKLot-mini. La innovación principal es el uso de la pérdida del RPN de la Layout Proposal Network (LPN, Hsieh et al., 2017) durante el entrenamiento: aprovecha la regularidad espacial de las plazas (filas y columnas alineadas) para ponderar los anchors positivos. En inferencia, el modelo resultante es un Faster R-CNN estándar, sin coste adicional.

Es relevante para proyectos de visión artificial aplicada a movilidad y gestión de estacionamientos, especialmente en el ámbito hispanohablante, ya que la model card está en castellano y el modelo se orienta a ese contexto. Con 43,3 M de parámetros y 165 MB de pesos, es ligero y desplegable en hardware modesto, aunque su rendimiento declarado es moderado (mAP@0.5 de 0,425).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN ResNet-50 FPN v2 (torchvision) |
| Parametros totales | 43,3 M (41,8 M entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | es (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | other |
| Formato de pesos | `.pt` (state_dict de PyTorch, 165 MB) |

## Arquitectura y entrenamiento

El modelo es un Faster R-CNN con backbone ResNet-50 y FPN v2 de `torchvision`. La entrada es una fotografía completa preprocesada, reescalada a lado corto 720 y lado largo máximo 1280. La salida son hasta 300 cajas con clase (`1 = empty`, `2 = occupied`) y puntuación. El generador de anchors usa tamaños de 20, 40, 80, 160 y 320 px (uno por nivel de la FPN) y proporciones alto/ancho de 0,4, 0,7 y 1,1. La cabeza de predicción se sustituye por una `FastRCNNPredictor` con 3 clases (fondo, libre, ocupada).

La innovación técnica es la Layout Proposal Network: durante el entrenamiento, la pérdida de objectness del RPN multiplica cada anchor positivo por un score de patrón espacial K, calculado como una gaussiana sobre las plazas cercanas vistas desde 8 giros. Una plaza aislada mantiene K = 1, como en la pérdida estándar. El entrenamiento usa el split `train` de Meta-PKLot-mini 3.1 (fotos `parkXXX` más las de `mixXXX` con al menos 5 plazas y plazas de hasta 160 px), con validación sobre `park005` completo y el 10 % de las fotos de cada `mixXXX`. Los pesos publicados corresponden a la época con mejor mAP@0.5 en validación. No se documenta el número de tokens ni el uso de RLHF/DPO (no aplica a un detector).

## Capacidades

- Detección de plazas de aparcamiento con clasificación binaria de ocupación (libre u ocupada) y puntuación de confianza por caja.
- Detección de objetos en imágenes completas de aparcamientos, con hasta 300 cajas por imagen.
- Aprovechamiento de patrones espaciales de filas y columnas de plazas durante el entrenamiento (LPN), lo que mejora la propuesta de regiones en aparcamientos estructurados.
- Preprocesado específico incluido en el repositorio (balance de blancos, CLAHE, gamma y bordes Canny superpuestos) que debe aplicarse a las imágenes de entrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección de objetos.

## Casos de uso

- Gestión de aparcamientos en tiempo real: integrado en un pipeline que capture imágenes de cámaras fijas, el modelo detecta cada plaza y su estado, permitiendo actualizar un panel de disponibilidad con la confianza por caja.
- Aplicaciones móviles de búsqueda de aparcamiento: el modelo puede procesar fotos enviadas por usuarios para estimar la ocupación de una zona y mostrar plazas libres cercanas.
- Auditoría de ocupación para operadores de parking: análisis por lotes de imágenes históricas para calcular tasas de ocupación por franja horaria y optimizar tarifas.
- Sistemas de guiado en parkings subterráneos: con cámaras cenitales, el detector identifica plazas libres y alimenta paneles de señalización hacia plazas concretas.
- Investigación en visión artificial aplicada: el modelo sirve como línea base reproducible para comparar técnicas de propuesta de regiones (LPN frente a RPN estándar) en dominios con estructura espacial regular.
- Control de acceso y cumplimiento: detección de plazas ocupadas por vehículos no autorizados en zonas reservadas, con revisión humana sobre las cajas de mayor confianza.
- Prototipado rápido en entornos con recursos limitados: sus 165 MB de pesos y 43,3 M de parámetros permiten desplegarlo en GPUs de gama media o incluso en CPU para pruebas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.5 | Meta-PKLot-mini (test) | 0,425 |
| mAP@0.5:0.95 | Meta-PKLot-mini (test) | 0,163 |
| F1 por plaza | Meta-PKLot-mini (test) | 0,523 |

No se han publicado en la información disponible resultados comparativos con otros modelos en los mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 43,3 M de parámetros y pesos de 165 MB, la inferencia en FP32 requiere aproximadamente 1-2 GB de VRAM, incluyendo activaciones para imágenes de 720x1280.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo (script de ejemplo en la model card), TorchServe, ONNX Runtime tras exportación, o integración en servicios propios con `torchvision`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con detectores genéricos de `torchvision` (Faster R-CNN ResNet-50 FPN v2 sin ajuste), pero no hay resultados publicados en el mismo dataset para establecer una comparación numérica. Se indica "no disponible" para parámetros, contexto y rendimiento de alternativas.

## Limitaciones y advertencias

- El rendimiento declarado es moderado: mAP@0.5 de 0,425 y mAP@0.5:0.95 de 0,163, lo que indica dificultades para localizar con precisión plazas pequeñas o parcialmente ocluidas.
- El F1 por plaza de 0,523 sugiere un equilibrio limitado entre precisión y exhaustividad; en producción requerirá umbrales de confianza ajustados y posible revisión humana.
- El modelo depende críticamente del preprocesado específico (balance de blancos, CLAHE, gamma y bordes Canny). Sin él, el rendimiento cae; es un acoplamiento fuerte a la pipeline de entrenamiento.
- Está entrenado sobre Meta-PKLot-mini, un conjunto acotado; puede no generalizar a otros aparcamientos con condiciones de iluminación, perspectiva o densidad de plazas distintas.
- No se documentan sesgos específicos, pero al ser un detector visual puede verse afectado por condiciones meteorológicas, ángulos de cámara y oclusiones.
- Riesgo de alucinación: como detector, puede producir falsos positivos (cajas en zonas sin plaza) y falsos negativos (plazas no detectadas), especialmente con puntuaciones bajas.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario contactar con el autor o revisar el repositorio para confirmar restricciones.
- El modelo no procesa texto ni mantiene contexto conversacional; cualquier uso que requiera razonamiento lingüístico queda fuera de su alcance.
- La fecha de creación del repositorio (2026) y la ausencia de descargas o likes sugieren que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StafLoker/LPN-FasterRCNN-parking-spot
- Dataset Meta-PKLot-mini: https://huggingface.co/datasets/StafLoker/Meta-PKLot-mini
- Paper Layout Proposal Network (Hsieh et al., 2017): https://arxiv.org/abs/1707.05972v3
- Paper adicional citado (arXiv:2306.04288): https://arxiv.org/abs/2306.04288
- Paper adicional citado (arXiv:2111.11429): https://arxiv.org/abs/2111.11429
- Repositorio de preprocesado y notebook: incluidos en el propio repositorio de Hugging Face (`tools/preprocessing.py`, `notebooks/LPN-FasterRCNN-parking-spot.ipynb`)
