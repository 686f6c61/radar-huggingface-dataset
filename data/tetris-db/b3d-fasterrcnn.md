# tetris-db/b3d-fasterrcnn

## Resumen

b3d-fasterrcnn es un detector de objetos basado en Faster R-CNN con backbone ResNet-101 (variante 32x8d) y FPN, implementado sobre Detectron2. Lo desarrolla el usuario tetris-db y se ha afinado desde el checkpoint original de COCO sobre recortes de vehículos etiquetados manualmente del dataset B3D (Berkeley DeepDrive Drone), con una única clase `vehicle` y a escala nativa 4K. El modelo se publica como artefacto de investigación asociado a una revisión del trabajo Tetris.

Su relevancia es acotada pero concreta: generó las pre-etiquetas que después fueron corregidas manualmente para construir el ground truth del conjunto de test de B3D utilizado en dicha revisión. Por tanto, es una pieza de reproducibilidad de un pipeline de anotación asistida, no un modelo de propósito general. El repositorio ocupa 0,4 GB e incluye la configuración de entrenamiento y los pesos finales.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica, es visión), la composición exacta del dataset más allá de los recortes de vehículos de B3D, ni métricas de evaluación publicadas en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-101 32x8d y FPN (Detectron2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no aplica (detección de objetos, sin componente lingüístico) |
| Licencia | other (licencia no especificada, requiere consulta al autor) |
| Formato de pesos | model_final.pth (PyTorch, checkpoint Detectron2) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Faster R-CNN de Detectron2: un backbone convolucional ResNet-101 con el patrón de bloques 32x8d (wide ResNet), una Feature Pyramid Network para la extracción multiescala y una cabeza de detección de dos etapas (RPN más ROI head). La configuración de entrenamiento (`config.yaml`) desactiva el redimensionado de entrada, de modo que las imágenes se procesan a su resolución nativa 4K, y fija un máximo de 500 detecciones por imagen, coherente con escenas aéreas densas de vehículos.

El ajuste fino parte del checkpoint preentrenado en COCO y se realiza sobre recortes de vehículos etiquetados manualmente del dataset B3D, con una sola clase. No se documentan en la model card el número de iteraciones, el tamaño del conjunto de entrenamiento, el esquema de aumentos de datos ni si hubo fases adicionales de refinamiento. Tampoco se indica ninguna innovación arquitectónica más allá del ajuste de resolución y del límite de detecciones.

## Capacidades

- Detección de objetos de una única clase: `vehicle`.
- Funcionamiento sobre imágenes de alta resolución (hasta 4K nativo) sin redimensionado previo, lo que preserva detalles de vehículos pequeños en tomas aéreas.
- Generación de hasta 500 detecciones por imagen, adecuado para escenas con alta densidad de vehículos.
- Producción de pre-etiquetas para pipelines de anotación asistida y corrección humana.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, de audio ni de vídeo de forma nativa.
- No dispone de modo thinking ni de salidas estructuradas más allá de las cajas y puntuaciones estándar de Detectron2.

## Casos de uso

- Anotación asistida de datasets aéreos: el modelo genera pre-etiquetas de vehículos sobre imágenes de dron a 4K que después se corrigen manualmente, reduciendo el coste de etiquetado respecto a la anotación desde cero.
- Reproducibilidad de investigación: permite regenerar el ground truth del test de B3D usado en la revisión de Tetris, verificando los resultados publicados con los mismos pesos (sha256 documentado).
- Conteo de vehículos en aparcamientos o vías: al procesar la imagen a resolución nativa y admitir 500 detecciones, es viable en escenas densas donde otros detectores pierden objetos pequeños.
- Monitorización de tráfico con imágenes de dron: integrable en un pipeline por lotes que ejecute Detectron2 sobre capturas periódicas para estimar ocupación viaria.
- Baseline para comparativas de detección aérea: sirve como referencia fuerte (ResNet-101 FPN) frente a detectores más ligeros en experimentos de eficiencia.
- Extracción de recortes para clasificación posterior: las cajas generadas alimentan etapas siguientes (por ejemplo, clasificación de tipo de vehículo o reidentificación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del backbone (ResNet-101 FPN) y la entrada a 4K sin redimensionado, se requiere memoria considerable, previsiblemente por encima de 8 GB en FP32 y con picos mayores al procesar imágenes completas a resolución nativa.
- GPU recomendadas: no especificadas por el autor; por arquitectura, una GPU con al menos 16-24 GB (A100, RTX 3090/4090, L4) resulta razonable para lotes pequeños a 4K.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí con lotes de tamaño 1 y posible recorte o teselado de la imagen, pero no hay datos del autor.
- Opciones de despliegue: Detectron2 (nativo), exportación a TorchScript u ONNX no documentada; no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clase(s) | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b3d-fasterrcnn | Faster R-CNN R101-32x8d-FPN | vehicle | 4K nativo, 500 detecciones | other | Hugging Face (13 descargas) |
| YOLOv8/v9 (Ultralytics) | CNN de una etapa | múltiples (COCO) | configurable | AGPL-3.0 / comercial | Amplia, pesos públicos |
| DETR / Deformable DETR | Transformer de detección | múltiples (COCO) | configurable | Apache-2.0 (referencia) | Hugging Face / repos oficiales |
| Faster R-CNN COCO (Detectron2) | Faster R-CNN R101-FPN | 80 clases COCO | configurable | Apache-2.0 (código) | Model zoo oficial |

La comparación cuantitativa de precisión no está disponible al no publicarse métricas del modelo. Frente a detectores de una etapa como YOLO, este modelo prioriza precisión en objetos pequeños a alta resolución a costa de mayor coste computacional; frente a DETR, mantiene el esquema clásico de dos etapas con RPN, más maduro en Detectron2 pero menos eficiente en entrenamiento.

## Limitaciones y advertencias

- Entrenado para una única clase (`vehicle`); no detecta peatones, señales ni otras categorías.
- Dominio restringido a imágenes aéreas de dron del dataset B3D; el rendimiento fuera de ese dominio (cámaras fijas, ángulos terrestres, otras resoluciones) no está validado.
- Sin métricas publicadas de precisión, recall o mAP: no es posible estimar su calidad objetiva sin evaluarlo.
- La licencia es "other" y no se detalla; el uso comercial requiere contactar con el autor para aclarar términos.
- Riesgo de falsos positivos y negativos en escenas densas u oclusiones; el límite de 500 detecciones puede truncar escenas muy pobladas.
- El procesado a 4K sin redimensionado implica alto consumo de memoria y latencia elevada, poco adecuado para inferencia en tiempo real en hardware modesto.
- Es un artefacto de investigación ligado a una revisión concreta; no hay garantía de mantenimiento ni de soporte.
- No dispone de componentes de texto, por lo que no aplican sesgos lingüísticos, pero sí posibles sesgos de dominio (tipo de vehículo, iluminación, geografía de B3D).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetris-db/b3d-fasterrcnn
- Detectron2 (framework): https://github.com/facebookresearch/detectron2
- Dataset B3D (Berkeley DeepDrive Drone): no disponible en la información proporcionada
- Paper o blog de la revisión Tetris: no disponible en la información proporcionada
