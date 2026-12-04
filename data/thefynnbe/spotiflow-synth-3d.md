# thefynnbe/spotiflow-synth-3d

## Resumen

Spotiflow synthetic 3D es un modelo de detección de puntos (spots) en volúmenes de microscopía de fluorescencia, empaquetado para el ecosistema bioimage.io. Los pesos originales provienen de la release oficial 0.6.0 de Spotiflow, desarrollada por el grupo de Martin Weigert en el EPFL y publicada en Nature Methods en 2025. Este repositorio concreto no lo han empaquetado los autores originales, sino Fynn Beuttenmueller con asistencia de un modelo de lenguaje (Claude, de Anthropic), y no ha sido revisado por los autores del método.

El modelo resuelve la localización subpíxel de spots en imágenes 3D de fluorescencia mediante una U-Net que combina regresión de flujo estereográfico con una cabeza de mapa de calor. Está entrenado sobre datos sintéticos con aberraciones ópticas y artefactos en el eje Z, lo que lo hace útil como punto de partida para experimentos donde no se dispone de anotaciones reales. Su tamaño es reducido (113,76 MB), lo que facilita el despliegue en estaciones de trabajo de laboratorio.

Es relevante ahora porque el ecosistema bioimage.io estandariza el empaquetado de modelos de bioimagen con especificaciones de entrada y salida verificables, y este paquete permite cargar los pesos oficiales de Spotiflow directamente desde Hugging Face mediante `bioimageio.core`, sin necesidad de gestionar manualmente la normalización ni el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con regresión de flujo estereográfico (Spotiflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict y ONNX) |
| Idiomas soportados | en (solo documentación en inglés; el modelo no procesa texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch state dict, ONNX, empaquetado bioimageio |
| Tamano del modelo | 113,76 MB |
| Entrada | volumen 3D `batch × 1 × z × y × x`, float32, z mínimo 32 (paso 32), y/x mínimo 96 (paso 32) |
| Salida | mapa de calor de probabilidad de spot (sigmoide), float32 en [0, 1], mismas dimensiones espaciales que la entrada |
| Librería | bioimageio.spec >= 0.5.12.0, bioimageio.core >= 0.11.0 |

## Arquitectura y entrenamiento

La arquitectura es una U-Net que predice, para cada vóxel, un flujo estereográfico que apunta hacia el centro del spot más cercano, junto con un mapa de calor de probabilidad. La decodificación combina ambos para obtener coordenadas subpíxel. El modelo opera sobre volúmenes 3D de un solo canal y produce un mapa de calor con un halo menor que el contexto de tile de Spotiflow, según indica la model card.

Los detalles de entrenamiento (número de tokens equivalentes, composición exacta del dataset, número de épocas, función de pérdida) no están disponibles en la información proporcionada: la sección de datos de entrenamiento aparece como "missing". La model card sí indica que el entrenamiento se realizó sobre datos sintéticos con spots aberrados y artefactos en Z, y que el framework es PyTorch. No se documenta RLHF, DPO ni procesos de alineación, algo esperable en un modelo de visión puro.

## Capacidades

- Detección de spots en volúmenes 3D de microscopía de fluorescencia con precisión subpíxel.
- Generación de un mapa de calor de probabilidad de spot por vóxel.
- Salida de coordenadas de spots detectados con desplazamientos subpíxel.
- Robustez ante aberraciones ópticas y artefactos en el eje Z, gracias al entrenamiento sintético.
- Entrada de un solo canal; no soporta imágenes mult canal en esta configuración.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- Capacidades multilingües: no aplica; el modelo no procesa texto.
- No dispone de modo de razonamiento ni de visión general: es específicamente un detector de spots.

## Casos de uso

- Conteo y localización de moléculas individuales en experimentos de SMLM: el modelo puede procesar volúmenes de fluorescencia y devolver coordenadas subpíxel para reconstruir trayectorias y densidades.
- Análisis de imágenes de FISH (hibridación in situ fluorescente): detección de puntos de ARN en volúmenes Z-stack, aprovechando la tolerancia a artefactos en Z del entrenamiento sintético.
- Preprocesado en pipelines de segmentación celular: los spots detectados pueden servir como semillas o marcadores para algoritmos posteriores de segmentación y tracking.
- Validación rápida de protocolos de adquisición: al ser un modelo pequeño, se puede ejecutar sobre volúmenes de prueba para comprobar si el protocolo de imagen produce spots detectables antes de lanzar un experimento completo.
- Docencia y prototipado en bioimagen: el paquete bioimage.io permite cargar el modelo con una sola llamada a `predict`, lo que reduce la barrera para experimentar con detección de spots en cursos y talleres.
- Análisis de imágenes de microscopía en laboratorios sin GPU dedicada: con 113,76 MB y entrada por tiles de 32×96×96, puede ejecutarse en CPU o en GPU de consumo, integrándose en scripts de análisis por lotes.
- Benchmarking de métodos de detección: sirve como línea base sintética para comparar con detectores entrenados con datos reales del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas (F1, precisión, recall, error de localización) para este paquete concreto; el paper de Spotiflow sí reporta evaluaciones, pero no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 113,76 MB de pesos y entradas por tiles de 32×96×96, la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente para procesar tiles.
- Cabe en GPU de consumo: sí, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: `bioimageio.core` (Python) y CLI de `bioimageio`; los pesos también están en formato ONNX y PyTorch state dict, por lo que se pueden ejecutar con ONNX Runtime o PyTorch directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotiflow synthetic 3D (este) | no disponible (113,76 MB) | Volumen 3D, tiles z≥32, y/x≥96 | Detección de spots 3D | BSD 3-Clause | Hugging Face, bioimage.io |
| Spotiflow original (release 0.6.0) | mismos pesos | misma entrada | Detección de spots 2D/3D | BSD 3-Clause | GitHub weigertlab/spotiflow-models |
| TrackMate / Detectron2-based detectors | variable | 2D/3D según configuración | Detección y tracking | variable (GPL/MIT) | Fiji, Python |
| DeepSpot / otros detectores deep learning | variable | 2D/3D | Detección de spots | variable | Repositorios académicos |

La comparativa se limita a alternativas del mismo dominio; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El paquete lo generó un asistente de IA y no ha sido revisado por los autores originales de Spotiflow; conviene validar la integridad de los pesos y del pipeline antes de usarlo en producción.
- Entrenado con datos sintéticos: puede no generalizar a modalidades de imagen, tipos celulares o especies distintas de las simuladas.
- No apto para uso diagnóstico.
- Requiere validación sobre los datos específicos del usuario antes de extraer conclusiones biológicas.
- Riesgo de sobreconfianza en las salidas: el mapa de calor es una probabilidad del modelo, no una medida calibrada de certeza.
- Sesgos potenciales por protocolo de imagen, tipo celular y especie, tal como advierte la model card.
- La licencia BSD 3-Clause permite uso comercial, pero exige conservar el aviso de copyright y no avalar derivados con el nombre de los autores.
- El modelo solo acepta un canal de entrada; imágenes mult canal deben procesarse por separado.
- No hay información sobre el dataset de entrenamiento ni sobre hiperparámetros, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/spotiflow-synth-3d
- Repositorio Spotiflow: https://github.com/weigertlab/spotiflow
- Release de pesos originales 0.6.0: https://github.com/weigertlab/spotiflow-models/releases/tag/0.6.0
- Paper (Nature Methods, 2025): https://www.doi.org/10.1038/s41592-025-02662-x
- Datos del manuscrito (Zenodo): https://www.doi.org/10.5281/zenodo.14914082
- Documentación de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Licencia BSD 3-Clause: https://spdx.org/licenses/BSD-3-Clause.html
