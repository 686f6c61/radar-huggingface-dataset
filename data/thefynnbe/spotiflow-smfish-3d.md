# thefynnbe/spotiflow-smfish-3d

## Resumen

Spotiflow smFISH 3D es un modelo de detección de puntos (spots) en volúmenes de microscopía de fluorescencia 3D, específicamente ajustado para imágenes de smFISH (single-molecule fluorescence in situ hybridization) de la especie *Platynereis dumerilii*. Lo desarrolla el grupo de Martin Weigert (EPFL) y lo publica en el repositorio oficial de Spotiflow; esta ficha concreta es un empaquetado para bioimage.io realizado por Fynn Beuttenmueller con asistencia de un modelo de lenguaje, a partir de los pesos oficiales de la release 0.6.0.

El modelo resuelve un problema clásico de bioimagen cuantitativa: localizar con precisión subpíxel y en tres dimensiones moléculas individuales marcadas, que aparecen como manchas difusas limitadas por difracción. Se basa en una U-Net que regresa un campo de flujos estereográficos (stereographic flow regression) y produce un mapa de probabilidad de spot junto con desplazamientos subpíxel, evitando el postprocesado heurístico habitual en detectores clásicos.

Es relevante porque la detección de spots en 3D es lenta y propensa a sesgos manuales, y porque el empaquetado bioimage.io permite invocarlo directamente desde Python o la CLI con un identificador de recurso. El modelo es pequeño (113,76 MB), se ejecuta en CPU o GPU modesta y está disponible bajo licencia BSD 3-Clause, lo que facilita su integración en pipelines de análisis reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con regresión de flujo estereográfico (Spotiflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3D con ejes batch, channel, z, y, x; z mínimo 32 paso 32, y y x mínimo 96 paso 32) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict; exportación ONNX incluida en el repo) |
| Idiomas soportados | en (documentación; el modelo no procesa lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch state dict (framework), empaquetado bioimage.io; ONNX en el repo |

## Arquitectura y entrenamiento

La arquitectura es una U-Net que, en lugar de predecir directamente un mapa de probabilidad, regresa un campo de flujo estereográfico que apunta hacia el centro de cada spot; el mapa de probabilidad final es la sigmoide del heatmap de mayor resolución de Spotiflow. Este enfoque permite detección subpíxel sin necesidad de umbrales manuales ni de ajuste de kernel, y es robusto a variaciones de intensidad y a spots solapados. La entrada es un volumen 3D de un solo canal con spots limitados por difracción, y la salida es un heatmap de probabilidad con el mismo eje espacial.

El modelo parte de `spotiflow-synth-3d` (entrenado con datos sintéticos 3D) y se ajusta finamente sobre volúmenes smFISH de *Platynereis dumerilii*. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en este dominio); el apartado de datos de entrenamiento figura como "missing". El tamaño del modelo es de 113,76 MB y el framework declarado es PyTorch state dict. El empaquetado incluye la normalización de Spotiflow y la lógica de detección 3D.

## Capacidades

- Detección de spots en volúmenes 3D de microscopía de fluorescencia con precisión subpíxel.
- Regresión de flujo estereográfico para localizar centros de spot sin postprocesado heurístico.
- Generación de un heatmap de probabilidad de spot (salida `heatmap`) con halo menor que el contexto de tile de Spotiflow.
- Ajuste específico a smFISH de *Platynereis dumerilii* (segmentación de moléculas individuales).
- Compatible con `bioimageio.spec >= 0.5.12.0` y `bioimageio.core >= 0.11.0`, invocable por Python o CLI.
- Exportación ONNX incluida en el repositorio para despliegue fuera de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión especializado.

## Casos de uso

- Cuantificación de transcripción en smFISH: contar moléculas individuales de ARN en volúmenes 3D de *Platynereis* para estudios de expresión génica, usando el heatmap y los offsets subpíxel como entrada a un contador.
- Análisis de imágenes de microscopía de fluorescencia en 3D: detección automática de spots en stacks z para reemplazar el conteo manual y reducir la varianza entre anotadores.
- Pipelines reproducibles de bioimagen: invocar el modelo con `bioimageio.core.predict` usando el identificador `huggingface/thefynnbe/spotiflow-smfish-3d/1.0` dentro de flujos Nextflow/Snakemake con versionado del recurso.
- Control de calidad de experimentos: comparar la densidad de spots detectados entre condiciones experimentales para detectar lotes anómalos o problemas de tinción.
- Docencia y formación en bioimagen: usar el modelo como ejemplo de detección basada en deep learning con pesos pequeños y ejecución en CPU para prácticas.
- Despliegue en entornos con recursos limitados: al pesar 113,76 MB, puede ejecutarse en estaciones de trabajo sin GPU dedicada o en contenedores ligeros para análisis por lotes.
- Preprocesado para análisis downstream: generar coordenadas de spot como entrada a herramientas de seguimiento temporal o de análisis espacial de vecindad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 113,76 MB de pesos, la inferencia cabe holgadamente en GPUs de 4-8 GB, y probablemente en CPU para volúmenes pequeños.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante, A100, H100); no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM.
- Opciones de despliegue: `bioimageio.core` (Python o CLI), PyTorch, ONNX Runtime (exportación ONNX incluida); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spotiflow smFISH 3D (este) | U-Net + flujo estereográfico | Volumen 3D, 1 canal | BSD 3-Clause | Hugging Face (bioimage.io) |
| Spotiflow synth 3D (`thefynnbe/spotiflow-synth-3d`) | U-Net + flujo estereográfico | Volumen 3D, 1 canal | BSD 3-Clause | Hugging Face |
| Spotiflow 2D (release oficial) | U-Net + flujo estereográfico | Imagen 2D | BSD 3-Clause | GitHub weigertlab/spotiflow-models |
| TrackMate / detección clásica (LoG) | Algoritmo no aprendido | Imagen 2D/3D | GPL u otras | Fiji/ImageJ |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; el paper de Spotiflow (Nature Methods, 2025) es la referencia para evaluaciones comparativas.

## Limitaciones y advertencias

- El modelo está ajustado a smFISH de *Platynereis dumerilii*; la generalización a otras especies, tejidos o modalidades de imagen no está validada.
- Dependencia del protocolo de imagen: cambios en el microscopio, la tinción o el muestreo z pueden degradar la detección.
- No validado para uso diagnóstico; los resultados requieren validación en el dataset concreto del usuario.
- Riesgo de confiar en salidas sobreconfiadas sin control de calidad; el heatmap de probabilidad debe interpretarse con umbrales validados.
- El empaquetado bioimage.io fue generado con asistencia de IA y no ha sido revisado por los autores originales del modelo, según indica la propia model card.
- La model card no documenta los datos de entrenamiento ("missing"), lo que limita la evaluación de sesgos.
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar las cláusulas de redistribución del empaquetado.
- El modelo solo procesa imágenes; no admite texto, audio ni interacción conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/spotiflow-smfish-3d
- Modelo base: https://huggingface.co/thefynnbe/spotiflow-synth-3d
- Repositorio Spotiflow: https://github.com/weigertlab/spotiflow
- Pesos oficiales (release 0.6.0): https://github.com/weigertlab/spotiflow-models/releases/tag/0.6.0
- Paper (Nature Methods, 2025): https://www.doi.org/10.1038/s41592-025-02662-x
- Datos de manuscrito (Zenodo): https://www.doi.org/10.5281/zenodo.14914082
- Documentación bioimage.io core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Referencia arquitectónica U-Net: https://arxiv.org/abs/1810.03993
