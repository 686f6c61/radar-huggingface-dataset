# RhizomeResearch/libreyolo26-m-pose

## Resumen

`libreyolo26-m-pose` es la conversión a JAX/Equinox del modelo de estimación de poses `LibreYOLO26m-pose`, publicada por RhizomeResearch dentro del ecosistema Meristax, una biblioteca de modelos multimodales escrita en JAX. El modelo original pertenece a la familia LibreYOLO26, que empareja una columna vertebral HGNetv2 con cabezas específicas por tarea; en este caso la tarea es la detección de puntos clave sobre imágenes de 640×640 píxeles.

Resuelve un problema clásico de visión por computador: localizar personas u objetos y sus puntos anatómicos clave en una sola pasada mediante detección densa con NMS por clase. Su relevancia radica en que permite ejecutar el modelo en JAX sin dependencia de PyTorch, conserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables, e integra la carga en el ecosistema Meristax con verificación SHA-256 de todos los ficheros descargados.

Con 17.030.989 parámetros de pesos y un checkpoint de 68,2 MB en safetensors, es un modelo de tamaño medio orientado a producción en pipelines de visión, no a razonamiento textual. Su licencia Apache 2.0 y la disponibilidad de pesos abiertos lo hacen apto para uso comercial con las atribuciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetv2 backbone + cuello CSP-PAFPN + cabeza de detección de puntos clave (YOLO, familia LibreYOLO26), implementada en JAX/Equinox |
| Parametros totales | 17.030.989 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada fija 3×640×640 |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 (safetensors) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Biblioteca | meristax |
| Tarea (pipeline) | keypoint-detection |
| Modelo base | LibreYOLO/LibreYOLO26m-pose |
| Tamano del repo | 0,1 GB (checkpoint de 68,2 MB) |
| Modo de entrada | Array RGB HWC uint8, letterbox a [0,1], tensor 3×640×640 float32 |

## Arquitectura y entrenamiento

LibreYOLO26 combina una columna vertebral HGNetv2 con un cuello CSP-PAFPN y una cabeza específica de tarea; en las tareas densas se aplica NMS por clase. La familia incluye detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. Esta conversión traduce los pesos originales (checkpoint `LibreYOLO26m-pose.pt`, revisión `7c264a6c719a161d006ed83076e0aaa57a87201e` del repositorio original) al layout de parámetros de Meristax en JAX/Equinox y los almacena en safetensors.

La conversión preserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables, es decir, no se pliega la normalización de lote ni se eliminan cabezas auxiliares, lo que facilita el ajuste fino posterior. La validación frente a la implementación original en PyTorch reporta un error absoluto máximo de 0,00144 y un error absoluto medio de 6,68e-05; `config.json` incluye además el registro de reproducción de cabezas en doble precisión y las diferencias en float32 junto con la deriva de fusión de PyTorch. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que es un modelo de visión entrenado con supervisión densa habitual en la familia LibreYOLO26.

## Capacidades

- Detección de puntos clave (keypoint detection) sobre imágenes RGB de 640×640, típica de estimación de pose humana u objeto.
- Detección densa con NMS por clase (según la arquitectura de la familia LibreYOLO26).
- Preprocesamiento integrado: `model.preprocessing.preprocess(rgb)` produce el tensor letterboxed en [0,1].
- Ejecución en JAX puro; permite `jax.vmap` para procesar lotes y `dtype=`/`device=` para cargar pesos en otra precisión o en acelerador.
- Carga verificada criptográficamente: cada fichero descargado se compara con su digest SHA-256.
- Mantiene ramas auxiliares entrenables y estadísticas de lote sin fusionar, útiles para fine-tuning.
- No soporta texto, tool calling, agentes ni capacidades multimodales de lenguaje; su alcance es estrictamente visión por computador.

## Casos de uso

- Análisis de movimiento deportivo: estimar la pose de atletas cuadro a cuadro para calcular ángulos articulares y detectar errores técnicos; el modelo procesa imágenes de 640×640 a velocidad de inferencia densa propia de la familia YOLO.
- Control de calidad ergonómico en puestos de trabajo: evaluar posturas de operarios en vídeo industrial y emitir alertas cuando se superan umbrales de ángulo; la salida de keypoints es directa y no requiere post-procesado complejo.
- Captura de movimiento sin marcadores: sustituir sistemas de mocap con marcadores en animación de bajo presupuesto usando keypoints por fotograma; la incorporación de `jax.vmap` permite lotes eficientes en aceleradores.
- Sistemas de seguridad y prevención en espacios públicos: detectar caídas o posturas anómalas en cámaras fijas; la licencia Apache 2.0 permite despliegue comercial con atribución.
- Investigación en visión por computador con JAX: servir de referencia reproducible para comparar implementaciones JAX/Equinox frente a PyTorch, dado el registro de errores numéricos incluido en `config.json`.
- Fine-tuning para dominios específicos: como las ramas auxiliares se conservan entrenables y las estadísticas de lote sin fusionar, el modelo base admite ajuste con datasets propios de keypoints (por ejemplo, fauna o equipamiento industrial) sin perder la compatibilidad con el pipeline de Meristax.
- Integración en pipelines de análisis biométrico o de rehabilitación: seguimiento de rangos de movimiento articulares en sesiones de fisioterapia grabadas, aprovechando la salida estructurada de keypoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la validación numérica de la conversión: error absoluto máximo de 0,00144 y error absoluto medio de 6,68e-05 frente a la implementación original de PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 68,2 MB en float32; con overhead de activaciones para una imagen 3×640×640 de la red HGNetv2 medium, la huella es de aproximadamente 1-3 GB, aunque no se dispone de una medición oficial en la información proporcionada.
- GPU recomendadas: cualquier GPU compatible con JAX (CUDA o ROCm); por el tamaño modesto, GPU de gama media como RTX 3060/4070 o incluso aceleradores integrados resultan suficientes. No se especifican requisitos concretos del autor.
- Cabe en GPU de consumo: sí, el checkpoint de 68,2 MB y 17 M de parámetros permite ejecutarlo en tarjetas consumer actuales; no se publican cifras oficiales de VRAM mínima.
- Opciones de despliegue: la librería nativa es Meristax (JAX/Equinox); también puede usarse el modelo original `LibreYOLO/LibreYOLO26m-pose` en PyTorch. No se mencionan exportaciones a ONNX, GGUF, vLLM, llama.cpp ni Ollama (son herramientas orientadas a LLM o no documentadas para esta conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-m-pose | 17.030.989 | 3×640×640 RGB | Keypoint detection | JAX/Equinox (Meristax) | Apache 2.0 | Hugging Face |
| LibreYOLO/LibreYOLO26m-pose | No disponible (mismo modelo upstream) | 3×640×640 RGB | Keypoint detection | PyTorch | Apache 2.0 | Hugging Face |
| Otras variantes de la familia LibreYOLO26 (detección, segmentación, DOTA, clasificación) | Variable por tarea | 640×640 o similar | Detección, segmentación, orientada, clasificación | JAX/Equinox o PyTorch | Apache 2.0 | Hugging Face / GitHub |
| Modelos de pose de otras familias YOLO (p. ej. Ultralytics) | No disponible en la información proporcionada | Variable | Keypoint detection | PyTorch | Licencias distintas (no comparables aquí) | No disponible |

La comparativa directa más relevante es con el modelo upstream `LibreYOLO/LibreYOLO26m-pose`: misma arquitectura y mismos pesos, distinta implementación (JAX/Equinox frente a PyTorch), con diferencias numéricas documentadas (error máximo 0,00144). No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras familias de estimación de pose.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos de visión (previsiblemente COCO y similares), hereda los sesgos de dichos conjuntos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en la detección de keypoints cuando la persona u objeto está ocluido o parcialmente fuera de cuadro.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes de 3×640×640 con letterboxing en [0,1]. No se documenta soporte para resoluciones dinámicas.
- Restricciones de licencia: los pesos derivan de LibreYOLO26 y mantienen su licencia Apache 2.0, no las licencias MIT y Apache 2.0 de Meristax. El fichero LICENSE es una instantánea y los términos pueden cambiar aguas arriba; conviene consultar la versión vigente antes de usar. Esta conversión no es una publicación oficial de los autores originales y no implica su respaldo.
- Caveats para producción: es una conversión independiente; la precisión numérica muestra diferencias mínimas pero no nulas frente a PyTorch. Las estadísticas de lote sin fusionar y las ramas auxiliares conservadas incrementan ligeramente el coste de inferencia frente a una versión fusionada. No hay resultados de benchmarks ni mediciones de latencia publicadas, por lo que el rendimiento en producción debe validarse empíricamente antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m-pose
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26m-pose
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream Apache 2.0: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
