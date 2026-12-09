# yooson/so101-rack-panel-yolo

## Resumen

SO101 rack panel YOLO es un modelo de detección de objetos basado en la arquitectura YOLO11s de Ultralytics, publicado por el usuario yooson en Hugging Face. Está diseñado específicamente para el pipeline de percepción de una tarea robótica con el brazo SO101: la colocación de tubos de ensayo en una gradilla azul de 2×2. El modelo detecta la gradilla y los tapones de cuatro colores (rojo, verde, amarillo y negro) en la vista cenital de la cámara principal (vista scene), y su salida se utiliza para superponer un panel de estado de ocupación de las cuatro ranuras sobre el vídeo original.

El modelo resuelve un problema muy concreto de visión para robótica: determinar qué ranuras de la gradilla están ocupadas y por qué color, a partir de un flujo de vídeo a 30 FPS y 640×480. No es un modelo de propósito general ni un modelo de lenguaje: es un detector de objetos de 19,2 MB entrenado sobre 41.264 fotogramas anotados de forma automática mediante un proceso de etiquetado por visión por computador (localización geométrica de la caja azul y extracción de regiones conectadas por color para los tapones).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible para un setup robótico específico, con métricas de validación que el propio autor advierte que miden la consistencia con etiquetas auto-generadas, no con verdad humana. No hay información sobre licencia, idiomas ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos |
| Parametros totales | no disponible (peso de 19.164.826 B, aprox. 19,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640×640) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt de PyTorch) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas de clase en inglés: red, green, yellow, black, rack) |
| Licencia | no disponible |
| Formato de pesos | best.pt (PyTorch, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11s de Ultralytics en tarea `detect`, con entrada de 640×640 y cinco clases: `0 red`, `1 green`, `2 yellow`, `3 black` y `4 rack`. La salida son cajas delimitadoras con clase y confianza, más una máscara de oclusión calculada por el script de inferencia. El entrenamiento se realizó sobre el conjunto `yolo_dataset_v7` (41.264 fotogramas de entrenamiento y 1.455 de validación), con 30 épocas, batch 32, imgsz 640, semilla 0 y paciencia 10.

El detalle metodológico más relevante es que las etiquetas no son humanas: se generaron de forma automática con `relabel_cv.py`, que localiza geométricamente la caja azul y extrae las cajas de los tapones mediante componentes conectados por color. El autor advierte explícitamente que las métricas de validación miden la concordancia con esas etiquetas auto-generadas, no con verdad humana. El pipeline completo incluye inferencia por fotograma, agregación temporal mediante votación en ventana deslizante con histéresis y filtro de mediana, y renderizado del panel sobre el vídeo con PyAV (libx264, 640×480, crf 30, preset fast).

## Capacidades

- Detección de la gradilla azul 2×2 (`rack`) en la vista cenital de la cámara principal.
- Detección y clasificación de tapones de tubo en cuatro colores: rojo, verde, amarillo y negro.
- Estimación de pose de la gradilla (centro, lado y ángulo) con bloqueo por tolerancias (`POSE_MAX_DC`, `POSE_MAX_DSIDE`, `POSE_MAX_DANGLE`).
- Cálculo de máscara de oclusión por parche (blanco, alto brillo con baja saturación, alta varianza).
- Salida estructurada en JSONL por fotograma con detecciones, ocupación de ranuras y estado de pose.
- Agregación temporal de estados de ranura mediante votación, histéresis y filtro de mediana.
- Superposición de panel de estado sobre el vídeo scene y re-codificación a mp4.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector puro.

## Casos de uso

- Control de colocación de tubos en robótica de laboratorio: el detector identifica qué ranuras de la gradilla están ocupadas y de qué color, lo que permite al brazo SO101 decidir el siguiente movimiento de recogida o colocación.
- Monitorización de estado en tiempo real: con la agregación en ventana de 120 fotogramas y confirmación reciente de 25 fotogramas, el sistema puede mantener un estado fiable de ocupación pese a detecciones débiles o parpadeantes.
- Generación de vídeo anotado para depuración: el pipeline reescribe el vídeo scene con el panel de estado superpuesto, útil para revisar episodios de demostración y detectar fallos de percepción.
- Etiquetado asistido de nuevos episodios: las detecciones por fotograma y la agregación temporal pueden servir como pre-etiquetado para revisión humana en nuevos conjuntos de datos.
- Evaluación de políticas de manipulación: el estado de ranura por fotograma permite comparar la secuencia real de colocación con una etiqueta de orden humano (opción `--labels` del script de agregación).
- Investigación en percepción para manipulación con objetos pequeños: los tapones ocupan unos 30 px en el fotograma de 640, lo que lo convierte en un caso de estudio de detección de objetos de pequeño tamaño bajo oclusión.
- Replicación de pipelines de visión para robótica: los scripts de entrenamiento y etiquetado permiten reproducir el flujo completo sobre nuevos setups con ajuste de umbrales.

## Benchmarks y rendimiento

Resultados de validación sobre el conjunto v7 (etiquetas auto-generadas, según el autor):

| Metrica | Valor |
|---|---:|
| mAP50 (total) | 0,9938 |
| mAP50-95 (total) | 0,8822 |
| AP50-95 red | 0,889 |
| AP50-95 green | 0,882 |
| AP50-95 yellow | 0,865 |
| AP50-95 black | 0,813 |
| AP50-95 rack | 0,962 |

Cobertura de inferencia sobre 246.666 fotogramas (30 FPS, 640×480):

| Conjunto | Fotogramas | Rack detectado | Sin pose | Fallo de pose |
|---|---:|---:|---:|---:|
| four | 102.483 | 101.667 (99,20 %) | 892 (0,87 %) | 76 (0,07 %) |
| dagger | 144.183 | 143.230 (99,34 %) | 1.149 (0,80 %) | 196 (0,14 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO, etc.) en la información disponible; los datos anteriores son métricas internas del pipeline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un YOLO11s a 640×640 con batch 32 requiere típicamente varios GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el pipeline usa inferencia en GPU (el script `panel_infer.py` se describe como "GPU").
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño del modelo (19,2 MB) es plausible en GPUs de consumo, pero no hay dato oficial.
- Opciones de despliegue: Ultralytics (formato `.pt`), con scripts propios de inferencia, agregación y renderizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el pipeline procesa 246.666 fotogramas en los conjuntos four y dagger, pero no se publica tiempo de ejecución.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros detectores (por ejemplo, variantes de YOLO de distinto tamaño u otros modelos de detección para robótica), ni datos de modelos alternativos que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Las métricas de validación se calculan contra etiquetas auto-generadas por visión por computador, no contra verdad humana; el propio autor advierte que no equivalen a la concordancia con anotaciones humanas.
- Los tapones ocupan solo unos 30 px en el fotograma de 640; con poca luz u oclusión parcial, la confianza en verde y amarillo es baja y pueden producirse falsos negativos (ranura juzgada como vacía de forma persistente).
- En fotogramas con oclusión no se aporta evidencia de color y el panel conserva el último estado visible; las ranuras tapadas por la pinza no se actualizan hasta que vuelven a ser visibles.
- Las etiquetas no han sido verificadas caja por caja por humanos; antes de migrar a un escenario nuevo se recomienda revisar manualmente una muestra de fotogramas y reajustar umbrales.
- El pipeline solo reescribe la vista scene; la vista de muñeca no está cubierta.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- No hay información sobre sesgos, idiomas ni robustez fuera del dominio de la gradilla azul 2×2 y los cuatro colores de tapón.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yooson/so101-rack-panel-yolo
- Dataset asociado: https://huggingface.co/datasets/yooson/so101-four-tubes-color-order-rack-annotated
- Dataset asociado: https://huggingface.co/datasets/yooson/so101-dagger-colored-tubes-rack-annotated
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
