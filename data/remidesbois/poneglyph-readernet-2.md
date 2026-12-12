# Remidesbois/poneglyph-readernet

## Resumen

Poneglyph · ReaderNet es un modelo de visión por computador especializado en la comprensión de la estructura de páginas de manga. Detecta bocadillos (bubbles) y viñetas (panels), asigna cada bocadillo a su viñeta contenedora y establece un orden de lectura tanto de viñetas como de bocadillos dentro de cada viñeta. Forma parte de la etapa de page-understanding del proyecto Poneglyph, que alimenta reconocedores OCR como PP-OCRv6 SmallRec.

El modelo lo desarrolla Remidesbois y se distribuye en formato ONNX bajo licencia AGPL-3.0. No es un modelo generativo ni un LLM: es un pipeline de detección de objetos (YOLO26n para bocadillos, YOLO11n-seg para viñetas) combinado con cabezas MLP independientes que puntúan el orden de lectura. El repositorio ocupa aproximadamente 0,1 GB y la inferencia se ejecuta con onnxruntime.

La relevancia actual radica en que resuelve un problema específico y poco cubierto: la serialización correcta de la lectura en cómics y manga de estilo japonés, donde el orden de lectura no es trivial (derecha a izquierda, arriba a abajo, con excepciones por composición). La release de entrenamiento de 2026-11-03 añade candidatos YOLO reentrenados y un checkpoint nativo recuperado con inferencia equivalente, manteniendo los pesos de producción de bocadillos con confianza calibrada a 0,25.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: YOLO26n (detector de bocadillos) + YOLO11n-seg (detector de viñetas) + cabezas MLP de ordenación |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre páginas de One Piece en francés; la tarea es visual, no lingüística) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (producción) y `.pt` (checkpoints nativos Ultralytics) |

## Arquitectura y entrenamiento

El sistema se compone de tres módulos. El detector de bocadillos es un YOLO26n con entrada `[1,3,800,800]` y salida `[1,300,6]`, con letterbox RGB y relleno gris. El detector de viñetas es un YOLO11n-seg con entrada `[1,3,1504,1504]`; la aplicación representa sus cajas detectadas como polígonos rectangulares de cuatro puntos para la ordenación. La ordenación se realiza mediante cabezas MLP independientes: `panel_features[*,96] -> panel_logits[*]` y `bubble_features[*,102] -> bubble_logits[*]`.

El algoritmo de lectura detecta viñetas y bocadillos, ordena las viñetas por suma de probabilidades sigmoides dirigidas por pares, asigna cada bocadillo por contención de centro (la viñeta contenedora más pequeña, o en su defecto la frontera más cercana) y ordena los bocadillos de forma independiente dentro de cada viñeta. No existe un ordenador global de bocadillos.

El reentrenamiento del detector de bocadillos (2026-11-03) se ejecutó en una RTX 4090 de RunPod con semilla 42, preservando los splits históricos por página: 1.065 páginas de entrenamiento y 127 de validación del detector, tras excluir 5 páginas con anotaciones no validadas y recortar 2 cajas fuera de límites. Los umbrales y la selección de candidatos se congelaron antes del test final de página completa. Los candidatos incluyen ejemplos de SFX sin omisión por clase. El checkpoint nativo recuperado (`bubble_detector.pt`) usa Ultralytics 8.4.48 y PyTorch 2.8.0; se recuperaron las 366 tensores de parámetros, copiando del cabezal exportado los tensores del cabezal de entrenamiento que faltaban. Las estadísticas originales de batch-normalization no son recuperables: la BN neutra preserva la inferencia y las estadísticas en ejecución deben permanecer congeladas en entrenamientos posteriores. La paridad medida sobre 4 páginas reales y 39 detecciones arroja una diferencia máxima de caja de 0,00003052 px y de score de 0,00000303.

## Capacidades

- Detección de bocadillos de diálogo en páginas de cómic y manga (YOLO26n, 800 px).
- Segmentación y detección de viñetas de página (YOLO11n-seg, 1504 px).
- Asignación de cada bocadillo a su viñeta contenedora mediante contención de centro.
- Ordenación de viñetas mediante ranking por probabilidades sigmoides dirigidas por pares.
- Ordenación de bocadillos dentro de cada viñeta de forma independiente.
- Salida compatible con pipelines OCR posteriores (por ejemplo, PP-OCRv6 SmallRec para francés).
- Inferencia vía onnxruntime, sin dependencia de frameworks de deep learning pesados en producción.
- No dispone de tool calling, capacidades de agente, generación de texto ni multimodalidad de lenguaje; es exclusivamente un modelo de percepción visual.

## Casos de uso

- Digitalización y traducción de manga: el pipeline detecta viñetas y bocadillos y establece el orden de lectura, de modo que un OCR posterior puede transcribir cada línea en la secuencia correcta antes de pasar a traducción automática.
- Escaneo de colecciones privadas: al ejecutarse en ONNX con onnxruntime, puede desplegarse en servidores modestos o en local para procesar lotes de páginas sin enviar imágenes a servicios externos.
- Preprocesado para asistentes de lectura: la asignación bocadillo-viñeta permite construir una representación estructurada de la página que alimente interfaces de lectura guiada o resúmenes por viñeta.
- Control de calidad en pipelines editoriales: la detección de viñetas y bocadillos sirve para verificar que una página escaneada conserva la composición original y para detectar páginas mal escaneadas o recortadas.
- Indexación y búsqueda en archivos de cómic: la estructura de página extraída (número de viñetas, distribución de bocadillos, orden) permite generar metadatos y buscar páginas por composición.
- Investigación en visión por computador: el modelo y sus métricas publicadas en `metrics/` ofrecen un punto de partida reproducible para estudiar detección de layout y ordenación de lectura en dominios con reglas de lectura no occidentales.
- Integración en aplicaciones de accesibilidad: la secuencia de lectura correcta puede emplearse para generar narraciones o descripciones ordenadas de la página para lectores con discapacidad visual.

## Benchmarks y rendimiento

Selección del detector de bocadillos en validación (2026-11-03), con preprocesado de producción y matching uno a uno con IoU ≥ 0,5 sobre 1.193 bocadillos de validación:

| Detector | Confianza | Anotaciones no detectadas | Predicciones sin emparejar |
|---|---:|---:|---:|
| Producción existente (baseline) | 0,45 | 16 | 2 |
| Producción existente, seleccionada | 0,25 | 7 | 2 |
| YOLO26n reentrenado, 800 px | 0,25 | 8 | 14 |
| Detector recuperado con cabezal entrenado, 800 px | 0,25 | 7 | 5 |
| YOLO26n reentrenado, refinamiento 1024 px | 0,25 | 7 | 8 |

Los candidatos no mejoraron el criterio de selección, por lo que ninguno sustituye a los pesos activos. Las predicciones sin emparejar no están verificadas como falsos positivos, ya que la completitud de las anotaciones no está demostrada. Las métricas nativas de mAP y las mediciones en el punto de operación de producción usan preprocesados y protocolos distintos y no son intercambiables. El holdout histórico de test ya ha sido inspeccionado y no es ciego.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la naturaleza de los modelos (YOLO26n y YOLO11n-seg), la inferencia cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: RTX 4090 (RunPod) para el reentrenamiento del detector de bocadillos.
- GPU recomendadas para producción: cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior es suficiente por tamaño); también es viable la ejecución en CPU para lotes pequeños, aunque no se publican cifras de latencia.
- Cabe en GPU de consumo: sí, por el tamaño de los modelos (variantes nano de YOLO).
- Opciones de despliegue: onnxruntime (librería declarada), con los artefactos ONNX del repositorio; los checkpoints `.pt` requieren Ultralytics 8.4.48 en instalación aislada, ya que 8.4.201 cambia la arquitectura de YOLO26.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph · ReaderNet | Detección de bocadillos y viñetas, orden de lectura | YOLO26n + YOLO11n-seg + MLP | Imágenes 800 px y 1504 px | AGPL-3.0 | Hugging Face, ONNX |
| Detectores YOLO genéricos (YOLOv8/YOLO11) | Detección de objetos de propósito general | CNN | Resoluciones variables | AGPL-3.0 (Ultralytics) | Amplia |
| Modelos de layout documental (p. ej. LayoutLMv3, DiT) | Análisis de layout en documentos | Transformer | Texto + imagen | Varía (a menudo restrictiva) | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas específicas de análisis de manga en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado sobre páginas de One Piece en francés; su generalización a otros estilos, editoriales o idiomas no está documentada.
- No existe un ordenador global de bocadillos: la ordenación es local por viñeta, lo que puede fallar en composiciones que cruzan viñetas o en layouts atípicos.
- El holdout de test ya fue inspeccionado, por lo que las cifras de test no constituyen una evaluación ciega.
- Las predicciones sin emparejar no se han verificado como falsos positivos; la completitud de las anotaciones no está demostrada, lo que limita la interpretación de las métricas.
- El checkpoint nativo recuperado es una reconstrucción, no el checkpoint original de entrenamiento; las estadísticas de batch-normalization no son recuperables y deben permanecer congeladas en entrenamientos posteriores.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Las imágenes y anotaciones del dataset son privadas y no se distribuyen, lo que dificulta la reproducción completa del entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de detecciones espurias y de asignaciones erróneas de bocadillos a viñetas en páginas densas.
- No se publican cifras de latencia ni de throughput, lo que impide dimensionar despliegues de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-readernet
- Candidato YOLO 800 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/yolo800
- Candidato YOLO 1024 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/yolo1024
- Candidato legacy head 800 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/legacy-head800
- Código de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/training_source
- Protocolos de métricas: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/metrics
- Reconocedor OCR asociado (PP-OCRv6 SmallRec francés): https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr
- Sitio del proyecto Poneglyph: https://poneglyph.fr
