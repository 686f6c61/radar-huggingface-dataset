# Remidesbois/Poneglyph-ReaderNet

## Resumen

Poneglyph-ReaderNet es un modelo de visión por computador orientado a la comprensión de la estructura de páginas de manga. Detecta bocadillos (bubbles) y viñetas (panels), asigna cada bocadillo a su viñeta correspondiente y establece un orden de lectura tanto de viñetas como de bocadillos dentro de cada viñeta. Forma parte de la etapa de "page-understanding" del proyecto Poneglyph, cuyo objetivo es alimentar reconocedores OCR como PP-OCRv6 SmallRec para digitalizar y traducir manga de forma automática.

El modelo lo desarrolla Remidesbois y se distribuye en formato ONNX para su uso con onnxruntime. No es un modelo de lenguaje: es un pipeline compuesto por dos detectores YOLO (uno para bocadillos, YOLO26n, y otro para viñetas, YOLO11n-seg) más dos cabezas MLP independientes que puntúan el orden de lectura. El repositorio ocupa aproximadamente 0,1 GB y la licencia es AGPL-3.0.

La relevancia actual reside en que la versión de entrenamiento del 3 de noviembre de 2026 recalibra el umbral de confianza del detector de bocadillos de 0,45 a 0,25, reduciendo las anotaciones no detectadas en validación de 16 a 7 sin aumentar las predicciones no emparejadas. Es un modelo muy específico de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para integración dentro de un pipeline propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos detectores YOLO (YOLO26n para bocadillos, YOLO11n-seg para viñetas) + cabezas MLP de ordenación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es manga en francés, One Piece) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (inferencia) y PyTorch `.pt` (checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro piezas. El detector de bocadillos es un YOLO26n con entrada `[1,3,800,800]` y salida `[1,300,6]`, con letterbox RGB sobre fondo gris. El detector de viñetas es un YOLO11n-seg con entrada `[1,3,1504,1504]`; la aplicación representa sus cajas detectadas como polígonos rectangulares de cuatro puntos para la ordenación. La ordenación se realiza mediante cabezas MLP independientes: `panel_features[*,96] -> panel_logits[*]` y `bubble_features[*,102] -> bubble_logits[*]`. El algoritmo de lectura detecta viñetas y bocadillos, ordena las viñetas sumando probabilidades sigmoideas por pares dirigidos, asigna cada bocadillo por contención de centro (la viñeta contenedora más pequeña, o en su defecto la frontera más cercana) y ordena los bocadillos de forma independiente dentro de cada viñeta. No existe un ordenador global de bocadillos.

El reentrenamiento del 3 de noviembre de 2026 se ejecutó en una RTX 4090 en RunPod con semilla 42, preservando los splits históricos de páginas: 1.065 páginas de entrenamiento y 127 de validación para el detector, tras excluir 5 páginas con anotaciones no validadas y recortar 2 cajas fuera de límites. Los umbrales y la selección de candidatos se congelaron antes del test final. Se generaron tres candidatos: YOLO26n a 800 px, un refinamiento a 1024 px y un candidato con cabeza entrenada a partir del checkpoint nativo recuperado (Ultralytics 8.4.48). El checkpoint nativo recuperado usa Ultralytics 8.4.48 y PyTorch 2.8.0; se recuperaron las 366 tensores de parámetros, copiando las cabezas de entrenamiento faltantes desde la cabeza exportada, y las estadísticas de batch-normalization originales no pudieron recuperarse, por lo que se usan estadísticas neutras congeladas. La paridad medida en 4 páginas reales y 39 detecciones arroja una diferencia máxima de caja de 0,00003052 px y de score de 0,00000303. Los candidatos reentrenados no mejoraron el criterio de selección, por lo que ninguno sustituye a los pesos activos.

## Capacidades

- Detección de bocadillos de diálogo en páginas de manga, con umbral de confianza calibrado a 0,25 en validación.
- Detección y segmentación de viñetas mediante YOLO11n-seg a resolución 1504 px.
- Asignación de cada bocadillo a su viñeta por contención del centro, con fallback a la frontera más cercana.
- Ordenación de viñetas mediante ranking por suma de probabilidades sigmoideas por pares dirigidos.
- Ordenación independiente de bocadillos dentro de cada viñeta (no hay ordenador global).
- Integración como etapa previa a OCR (PP-OCRv6 SmallRec) en el pipeline Poneglyph.
- Manejo de ejemplos de efectos de sonido (SFX) en el entrenamiento, sin omisión por clase.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Digitalización de manga para traducción automática: ReaderNet identifica qué texto pertenece a cada viñeta y en qué orden debe leerse, lo que permite enviar los recortes de bocadillos al OCR en la secuencia correcta y reconstruir diálogos coherentes tras la traducción.
- Pipeline de escaneo y archivado de colecciones: al detectar viñetas y bocadillos de forma estructurada, se pueden generar metadatos por página (número de viñetas, número de bocadillos, orden de lectura) útiles para indexación y búsqueda en bibliotecas digitales.
- Preprocesado para OCR en producción: la calibración a 0,25 reduce los bocadillos no detectados de 16 a 7 sobre 1.193 bocadillos de validación, lo que disminuye las líneas de texto perdidas antes de la fase de reconocimiento.
- Extracción de texto para accesibilidad: la ordenación por viñeta y bocadillo permite generar una transcripción secuencial legible por lectores de pantalla o motores de texto a voz, respetando el flujo de lectura del manga.
- Análisis de layout para investigación en cómic computacional: el modelo sirve como componente reproducible para estudiar detección de paneles, segmentación y ordenación de lectura sobre el corpus histórico de Poneglyph.
- Automatización de control de calidad en escaneos: la comparación entre bocadillos detectados y predicciones no emparejadas permite marcar páginas con anotaciones incompletas o layouts atípicos para revisión manual.
- Integración en herramientas de edición de manga: los polígonos de viñeta y las cajas de bocadillo pueden alimentar interfaces de recorte, rotulación o limpieza (inpainting) de texto original.

## Benchmarks y rendimiento

Selección del detector de bocadillos en validación (2026-11-03), con emparejamiento uno a uno por IoU ≥ 0,5 sobre 1.193 bocadillos de validación:

| Detector | Confianza | Anotaciones no detectadas | Predicciones no emparejadas |
|---|---:|---:|---:|
| Producción existente (baseline) | 0,45 | 16 | 2 |
| **Producción existente, seleccionada** | **0,25** | **7** | **2** |
| YOLO26n reentrenado, 800 px | 0,25 | 8 | 14 |
| Detector recuperado, cabeza entrenada, 800 px | 0,25 | 7 | 5 |
| YOLO26n reentrenado, refinamiento 1024 px | 0,25 | 7 | 8 |

Ningún candidato mejoró el criterio de selección, por lo que se mantienen los pesos activos. Las predicciones no emparejadas no están verificadas como falsos positivos, ya que la completitud de las anotaciones no está demostrada. Las métricas nativas de mAP y las mediciones en el punto de operación de producción usan preprocesados y protocolos distintos y no son intercambiables. El holdout histórico de test ya fue inspeccionado, por lo que no es ciego. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB, lo que sugiere un consumo muy bajo, pero no se documenta la huella en memoria en ejecución.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; para inferencia, cualquier GPU con soporte ONNX Runtime debería bastar, aunque no se especifican mínimos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio y que los detectores son variantes "n" (nano) de YOLO, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: ONNX Runtime (librería declarada), con los pesos en formato ONNX. Para los checkpoints `.pt` recuperados se requiere una instalación aislada de Ultralytics 8.4.48, ya que la versión 8.4.201 cambia la arquitectura de YOLO26.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph-ReaderNet | Detección + ordenación de lectura | 800 px (bocadillos) / 1504 px (viñetas) | Cajas, polígonos, orden | AGPL-3.0 | Hugging Face, ONNX |
| YOLO26n (Ultralytics) | Detección de objetos genérica | Configurable | Cajas + clases | AGPL-3.0 (Ultralytics) | Público |
| YOLO11n-seg (Ultralytics) | Detección + segmentación genérica | Configurable | Máscaras + cajas | AGPL-3.0 (Ultralytics) | Público |

No se dispone de información sobre modelos directamente comparables de detección de layout de manga con ordenación de lectura en la documentación proporcionada. ReaderNet se diferencia de los detectores genéricos en que incorpora cabezas MLP de ordenación y un algoritmo de asignación bocadillo-viñeta, capacidades que los YOLO base no ofrecen.

## Limitaciones y advertencias

- El dataset de entrenamiento es manga en francés (One Piece), por lo que el rendimiento en otros idiomas o estilos de manga no está validado.
- Las imágenes y anotaciones de las páginas son privadas y no se distribuyen, lo que impide reproducir el entrenamiento o auditar los datos.
- El checkpoint nativo recuperado es una reconstrucción, no el checkpoint original: las estadísticas de batch-normalization originales no pudieron recuperarse y las estadísticas en ejecución deben permanecer congeladas durante cualquier entrenamiento adicional.
- Las predicciones no emparejadas no están verificadas como falsos positivos; la completitud de las anotaciones no está demostrada.
- El holdout histórico de test ya fue inspeccionado, por lo que las métricas de test no son ciegas.
- Las métricas nativas de mAP y las del punto de operación de producción no son intercambiables.
- No existe un ordenador global de bocadillos: la ordenación es independiente dentro de cada viñeta, lo que puede fallar en layouts con lectura no convencional.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el software que integre el modelo, lo que puede ser restrictivo para uso comercial propietario.
- El modelo no es un LLM: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de detecciones espurias (predicciones no emparejadas) y de asignaciones erróneas de bocadillos a viñetas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/Poneglyph-ReaderNet
- Repositorio del proyecto en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-readernet
- Candidato YOLO26n 800 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/yolo800
- Candidato YOLO26n 1024 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/yolo1024
- Candidato con cabeza recuperada 800 px: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/retraining/2026-11-03/legacy-head800
- Código de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/training_source
- Protocolos de métricas: https://huggingface.co/Remidesbois/poneglyph-readernet/tree/main/metrics
- Reconocedor OCR asociado: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr
- Sitio del proyecto: https://poneglyph.fr
