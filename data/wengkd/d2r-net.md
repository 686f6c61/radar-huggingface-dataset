# wengkd/D2R-Net

## Resumen

D2R-Net (Depth, Detection and Re-identification Network) es un modelo de visión por computador multitarea desarrollado por el usuario wengkd que resuelve en una sola pasada de inferencia tres tareas relacionadas con el seguimiento de personas: estimación de profundidad monocular, detección de personas con distancia al eje óptico y extracción de descriptores de reidentificación (ReID) por persona y por partes del cuerpo. Un único codificador de imagen alimenta un decodificador de profundidad y una cabeza densa de personas, de modo que una sola imagen RGB produce mapa de profundidad, cajas de persona, distancias en metros, colores por parte del cuerpo, visibilidad y características ReID.

El modelo por defecto tiene 26,54 millones de parámetros y se distribuye con pesos FP32 en Safetensors, un grafo ONNX de forma fija para inferencia en CPU con ONNX Runtime y ocho checkpoints (variantes) en el repositorio. La salida de profundidad es Z óptico en metros, escalado a la resolución de entrada, y las características ReID tienen dimensiones fijas: 256 para el descriptor global y 128 por cada una de las ocho partes del cuerpo (cabeza, torso, brazos, piernas y pies).

Es relevante porque unifica tareas que habitualmente requieren varios modelos independientes (detector, estimador de profundidad y extractor ReID), reduciendo el coste computacional en pipelines de análisis de vídeo con personas. La licencia es personalizada (`d2r-research-notice`), orientada a uso de investigación, lo que condiciona su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multitarea con codificador de imagen compartido, decodificador de profundidad y cabeza densa de personas (detalle interno en el directorio `d2r/`) |
| Parametros totales | 26,54 millones (modelo por defecto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos FP32 y grafo ONNX |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | `d2r-research-notice` (licencia personalizada, uso de investigación) |
| Formato de pesos | Safetensors (FP32), ONNX (forma fija), PyTorch |

## Arquitectura y entrenamiento

D2R-Net es una red multitarea de visión por computador: un codificador de imagen compartido extrae características que alimentan simultáneamente un decodificador de profundidad monocular y una cabeza densa de personas que predice cajas, distancia al eje óptico, visibilidad por parte del cuerpo, colores por parte y descriptores ReID globales y por parte. La salida de profundidad es Z óptico en metros, redimensionado a la resolución de entrada. El modelo trabaja con entradas de forma fija de 288x512 en el ejemplo de PyTorch nativo y en el exportador ONNX.

El repositorio incluye ocho checkpoints con pesos de estudiante FP32 completos. La model card menciona un ejemplo opcional de ajuste fino con supervisión de profundidad H+ o láser proyectado y destilación de salidas de persona, que entrena al estudiante completo pero no replica el experimento original de preentrenamiento multi-etapa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO (no aplica a un modelo discriminativo). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, por lo que se indican como no disponibles.

## Capacidades

- Estimación de profundidad monocular: produce un mapa de profundidad Z óptico en metros por píxel, con saturación de color a 10 m en la visualización de ejemplo.
- Detección de personas: devuelve cajas `xyxy` en píxeles con puntuación de confianza e índice de candidato de origen.
- Distancia al eje óptico: calcula `distance_m` por persona a partir de la escala de cámara o de la longitud focal horizontal `--fx` proporcionada en píxeles de la imagen original.
- Reidentificación (ReID): extrae descriptores globales de 256 dimensiones y descriptores por parte de 128 dimensiones para ocho partes del cuerpo (cabeza, torso, brazo derecho, brazo izquierdo, pierna derecha, pierna izquierda, pie derecho, pie izquierdo).
- Visibilidad y colores por parte: predice máscaras de parte, visibilidad por parte y color RGB/hex por parte (el color JSON es nulo si la visibilidad es inferior a 0,5).
- Procesamiento de vídeo: procesa fotogramas de forma independiente; no asigna identidad persistente ni asociación entre fotogramas.
- Backends: ONNX Runtime en CPU (demo sin otras dependencias) y PyTorch con soporte CUDA (`--device cuda`).
- Exportación ONNX: el exportador comprueba el grafo ONNX de forma fija contra PyTorch sobre el fotograma incluido.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no disponible (no aplica).

## Casos de uso

- Análisis de afluencia peatonal en vídeo: el modelo procesa cada fotograma y devuelve cajas de persona con `distance_m` y mapa de profundidad, lo que permite contar personas y estimar su distancia a la cámara en escenas de calle sin un pipeline separado de detección y profundidad.
- Seguimiento de personas con reidentificación: los descriptores `global_feat` (256) y `part_feat` (8x128) permiten asociar detecciones entre fotogramas mediante similitud de características en un módulo externo de tracking, ya que el modelo no asigna identidad persistente por sí mismo.
- Estimación de distancias con cámara calibrada: proporcionando la longitud focal horizontal en píxeles originales (`--fx`), las distancias en metros son utilizables en aplicaciones de medición de proximidad peatonal, control de aforo o seguridad.
- Análisis de apariencia por partes del cuerpo: los colores por parte y la visibilidad permiten describir la vestimenta de cada persona (útil en búsqueda de personas o análisis de atributos) y marcar partes ocultas cuando la visibilidad es baja.
- Despliegue en CPU sin GPU: el grafo ONNX de forma fija con ONNX Runtime permite ejecutar la inferencia en entornos sin acelerador, adecuado para prototipos, estaciones de trabajo o dispositivos edge con CPU.
- Investigación en visión multitarea: el código de arquitectura en `d2r/`, el ejemplo de ajuste fino con supervisión de profundidad H+ o láser y la destilación de salidas de persona sirven como base para experimentos de aprendizaje multitarea.
- Procesamiento por lotes de vídeo: `infer.py` acepta clips MP4 con `--max-frames` y guarda `depth_000000.npy`, `features_000000.npz` y `people.jsonl` por fotograma, útil para generar datasets de profundidad y características ReID.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26,54 millones de parámetros en FP32, los pesos ocupan aproximadamente 106 MB, por lo que la inferencia cabe holgadamente en GPU de consumo, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible; la model card menciona soporte CUDA en el backend PyTorch (`--device cuda`) sin listar modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (26,54 M), aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime en CPU (demo por defecto), PyTorch en CPU o CUDA, exportación a ONNX con `export_onnx.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos en la información disponible, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría (detección de personas, profundidad monocular o ReID). Los datos disponibles se limitan a las especificaciones propias del modelo.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `d2r-research-notice` está orientada a uso de investigación; es necesario revisar `NOTICE.md` antes de cualquier uso comercial.
- Sin asociación entre fotogramas: cada fotograma de vídeo se procesa de forma independiente y no se asigna identidad persistente de persona ni asociación entre fotogramas; el tracking debe implementarse externamente.
- Dependencia de calibración: las distancias en metros son ilustrativas si no se proporciona la longitud focal horizontal real (`--fx`); omitirla asume la relación de cámara estándar usada en entrenamiento.
- Profundidad saturada en la visualización: los colores de profundidad saturan a 10 m en la vista previa, lo que limita la interpretación visual más allá de esa distancia.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero las predicciones de detección, profundidad y visibilidad pueden ser erróneas en escenas no representadas en el entrenamiento; no se documentan métricas de error.
- Sesgos conocidos: no disponible; la model card no documenta sesgos ni composición del dataset de entrenamiento.
- Limitaciones de idioma: no aplica (modelo de visión); no hay información sobre sesgos por apariencia, iluminación o tipo de escena.
- Caveat de producción: el modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta y con el recuento de parámetros sin verificar; conviene validar el rendimiento en el dominio objetivo antes de desplegarlo.
- El ejemplo de ajuste fino no replica el preentrenamiento multi-etapa original, por lo que los resultados de un ajuste propio pueden diferir del modelo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/wengkd/D2R-Net
- Licencia y créditos de investigación (NOTICE.md): https://huggingface.co/wengkd/D2R-Net/blob/main/NOTICE.md
- Guía de operación en chino (README.zh-TW.md): https://huggingface.co/wengkd/D2R-Net/blob/main/README.zh-TW.md
- Fotograma de ejemplo CC0 (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Video_Codec_Test_pedestrian_area_1080p25.y4m.webm
