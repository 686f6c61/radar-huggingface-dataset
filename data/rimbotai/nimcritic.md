# RimbotAI/NimCritic

## Resumen

NimCritic es un modelo de recompensa (reward model) orientado a robótica que estima, fotograma a fotograma, el progreso y la finalización de una tarea a partir de un vídeo de un robot y una instrucción en lenguaje natural. Lo desarrolla RimbotAI y se construye como un fine-tuning del modelo generativo de vídeo Wan-AI/Wan2.2-TI2V-5B, al que se añade un segundo experto ("value expert") especializado en predecir el progreso. Se publica bajo licencia Apache-2.0.

El modelo resuelve un problema clásico en aprendizaje por refuerzo y evaluación de políticas robóticas: obtener una señal de recompensa densa y fiable sin supervisión humana continua. En lugar de depender de un clasificador binario de éxito, NimCritic produce una curva de progreso continua en el rango 0-1 que puede usarse para filtrar trayectorias, puntuar rollouts o guiar el entrenamiento de políticas.

La relevancia actual viene de su enfoque "action-aware" y de horizonte largo, descrito en el paper *Predictive Long-Horizon Progress Modeling with Action-Aware Quantification* (arXiv:2610.32776), y de que se acompaña de un benchmark propio, LOOM, para evaluar modelos de progreso en robótica. El checkpoint publicado corresponde al paso 128000, con un experto de vídeo de 5,00B parámetros y un experto de valor de 1,02B en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de vídeo con experto de valor adicional; VAE y encoder de texto UMT5-XXL |
| Parametros totales | 6,02B (5,00B experto de vídeo + 1,02B experto de valor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante sobre fotogramas; sin longitud de contexto en tokens publicada) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) para el checkpoint; `.safetensors` para VAE y encoder UMT5-XXL en `base/` |

## Arquitectura y entrenamiento

NimCritic parte de Wan2.2-TI2V-5B, un diffusion transformer de generación de vídeo texto-imagen-vídeo. Sobre esa base se añade un "value expert" de 1,02B parámetros que comparte el VAE y el encoder de texto UMT5-XXL del modelo original y produce una estimación de progreso por fotograma. La inferencia procesa el vídeo con una ventana deslizante: el progreso se calcula como un delta relativo al fotograma de condición de la ventana actual y luego se reasigna al rango 0-1. El muestreo por defecto es a 2 Hz y los fotogramas se redimensionan a 256×448.

El entrenamiento se realiza sobre el dataset RimbotAI/LOOM y el paper introduce el concepto de "action-aware quantification" y modelado predictivo de progreso en horizontes largos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El checkpoint liberado es el paso 128000, en bfloat16, con pesos del experto de vídeo ya incluidos en el `.pt` (no se distribuye por separado el DiT de Wan2.2).

## Capacidades

- Estimación de progreso por fotograma de una tarea robótica, en el rango 0-1, a partir de vídeo e instrucción textual.
- Predicción de éxito/completación de la tarea por fotograma (`success` en la salida JSON).
- Procesamiento de secuencias de vídeo con ventana deslizante y muestreo configurable (`--sample-hz`, por defecto 2 Hz).
- Aceptación tanto de vídeo en contenedor (`.mp4`) como de directorios de fotogramas ya muestreados a 2 Hz (`--frames`).
- Agregación configurable de la señal (`distance` por defecto) y control del `rollout_stride`.
- Modo de verificación sin carga de pesos (`--self-check`) para validar el muestreo y los argumentos.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Filtrado de trayectorias para RL: usar la curva de progreso por fotograma como recompensa densa para descartar rollouts que no avanzan y conservar los que progresan de forma monotónica hacia el éxito.
- Evaluación automática de políticas robóticas: puntuar episodios de un robot real o simulado con la señal de `success` y `progress` sin anotación humana, reduciendo el coste de la evaluación.
- Recompensa en aprendizaje por refuerzo offline: emplear el modelo como crítico para reetiquetar demostraciones del dataset LOOM u otros datos propios y entrenar políticas con recompensa aprendida.
- Detección temprana de fallos: monitorizar en producción si el progreso se estanca por debajo de un umbral durante N fotogramas y disparar una intervención o reinicio de la tarea.
- Segmentación temporal de episodios: localizar el fotograma en que la tarea alcanza el éxito para recortar clips útiles en pipelines de curación de datos.
- Investigación en modelos de recompensa: comparar variantes de agregación (`distance`, etc.) y de `rollout_stride` sobre el benchmark LOOM para estudiar la calibración de la señal de progreso.
- Supervisión de tareas de manipulación de horizonte largo: gracias al diseño de ventana deslizante, seguir tareas de varios minutos muestreando a 2 Hz sin perder la referencia de progreso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2610.32776) y al dataset RimbotAI/LOOM para las cifras, pero no incluye tablas de resultados en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: al menos 24 GB de memoria de GPU según la model card; el checkpoint en bfloat16 ocupa aproximadamente 12 GB de pesos, más VAE y encoder UMT5-XXL.
- GPU recomendadas: no especificadas; por el requisito de 24 GB encajan A100 40/80 GB, H100, L40S y RTX 4090 (24 GB, al límite).
- Consumer GPU: posible en RTX 4090 (24 GB) y GPUs con 24 GB o más; no cabe en tarjetas de 16 GB o menos sin cuantización, que no está documentada.
- Despliegue: script propio `infer_nimcritic.py` con PyTorch, `transformers` 4.57 (< 4.58), `safetensors`, `einops`, `opencv-python-headless`, `Pillow`, `numpy` y `tqdm`, gestionado con `uv`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Inferencia en CPU: soportada con `--device cpu`, más lenta que en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reward models para robótica basados en vídeo) ni sus métricas, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado en robótica: no es un LLM de propósito general ni un modelo de visión general; su salida se limita a progreso y éxito por fotograma.
- Dependencia del muestreo: el progreso se calcula como delta relativo al fotograma de condición de la ventana; cambios en `--sample-hz`, `rollout_stride` o la agregación alteran la señal y deben documentarse al comparar resultados.
- Resolución fija de 256×448 con estiramiento (`stretch`): vídeos con relaciones de aspecto muy distintas pueden degradar la estimación.
- Sensibilidad a la instrucción textual: la calidad depende de que la tarea se describa de forma consistente con el estilo de entrenamiento; no se documenta el multilingüismo.
- Riesgo de alucinación de progreso: al ser un modelo aprendido, puede sobreestimar el avance en escenas ambiguas u oclusiones; conviene calibrar umbrales por tarea.
- Sesgos: no se documentan análisis de sesgo por tipo de robot, objeto, iluminación o demografía de escena.
- Licencia Apache-2.0: permite uso comercial, pero se debe citar el paper y el benchmark LOOM al reportar resultados; verificar además las licencias de los componentes base (Wan2.2, UMT5-XXL) redistribuidos en `base/`.
- Repositorio de 48,9 GB: requiere espacio en disco y descarga considerable antes de la primera inferencia.
- Sin datos publicados de benchmarks en la información disponible: no se puede validar el rendimiento frente a alternativas sin consultar el paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RimbotAI/NimCritic
- Página del proyecto: https://rimbot.com/en/research/nimcritic/
- Paper: https://arxiv.org/abs/2610.32776
- Benchmark LOOM: https://huggingface.co/datasets/RimbotAI/LOOM
- Demo: https://critic.rimbot.com/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
