# PHANES-AI/TouchWAM-UniVTAC

## Resumen

TouchWAM UniVTAC es un conjunto de ocho checkpoints especializados por tarea del modelo fundacional TouchWAM (World-Action Model visuotactil), desarrollado por PHANES-AI y publicado bajo licencia Apache 2.0. El modelo resuelve el problema de la manipulación robótica de precisión con retroalimentación táctil: combina observaciones RGB multivista, imágenes táctiles ópticas simuladas y acciones delta del efector final de un brazo Franka Panda para predecir secuencias de acción de 32 pasos.

Cada checkpoint integra un DiT de vídeo Wan2.2-TI2V-5B, un Action DiT de 1024 dimensiones y un flujo táctil regional de 6 capas, junto con el encoder táctil unificado congelado de TouchWAM (UniVTACSim). El modelo base es TouchWAM-Pretrain y cada subdirectorio se ha afinado sobre demostraciones de simulación UniVTAC en la modalidad `video_action_tactile`.

Su relevancia actual radica en que unifica modalidades táctiles y visuales en un único modelo de acción-mundo, lo que permite evaluar políticas de manipulación con contacto físico en ocho benchmarks de simulación. El repositorio ocupa 199,9 GB en total (unos 23,26 GiB por checkpoint) y no está pensado para transferencia directa a robots reales sin afinamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-Action Model multimodal: DiT de vídeo Wan2.2-TI2V-5B + Action DiT (1024-d) + flujo táctil regional de 6 capas |
| Parametros totales | no disponible (pesos de 23,26 GiB por checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.yaml`, `model_manifest.json`, `normalization_stats.json`, tokenizer UMT5-XXL y encoder táctil congelado |

## Arquitectura y entrenamiento

TouchWAM UniVTAC emplea una arquitectura híbrida de world-action model compuesta por tres flujos acoplados: un DiT de vídeo Wan2.2-TI2V-5B que modela la dinámica visual, un Action DiT de 1024 dimensiones que genera las acciones del efector final y un flujo táctil regional de 6 capas que procesa las señales de contacto. La entrada táctil se codifica mediante el encoder unificado congelado de TouchWAM (`UniVTACSim`), que convierte imágenes táctiles ópticas simuladas en representaciones latentes.

Cada checkpoint se ha afinado desde el modelo fundacional TouchWAM-Pretrain sobre demostraciones de manipulación en simulación UniVTAC con observaciones RGB multivista de 384x448 píxeles, imágenes táctiles simuladas y acciones `eef_base_delta` del brazo Franka Panda con horizonte de 32 pasos. El checkpoint es autocontenido: incluye el DiT, el VAE y el encoder de texto UMT5 en `model.safetensors`, el tokenizador UMT5-XXL y el encoder táctil congelado, por lo que no requiere descargar Wan2.2-TI2V-5B por separado para inferencia.

## Capacidades

- Predicción de secuencias de acción robótica (horizonte de 32 pasos) para un brazo Franka Panda en espacio de acciones delta del efector final.
- Percepción visuotactil: procesa observaciones RGB multivista (384x448) junto con imágenes táctiles ópticas simuladas.
- Modelado de dinámica visual y de contacto mediante el DiT de vídeo Wan2.2-TI2V-5B.
- Especialización por tarea en 8 benchmarks de simulación: `grasp_classify`, `insert_HDMI`, `insert_hole`, `insert_tube`, `lift_bottle`, `lift_can`, `pull_out_key_clean` y `put_bottle_in_shelf`.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe; es un modelo puramente robótico.

## Casos de uso

- Evaluación de políticas de manipulación con contacto en simulación: usar cada checkpoint para medir el rendimiento de una política visuotactil en su tarea UniVTAC correspondiente (por ejemplo, `insert_HDMI` o `lift_can`) bajo la misma configuración de cámara y normalización.
- Investigación en world-action models: emplear el modelo como referencia para estudiar la unificación de modalidades táctiles y visuales en la predicción de acciones.
- Benchmarking de encoders táctiles: aprovechar el encoder táctil congelado y las estadísticas latentes incluidas para comparar representaciones táctiles en tareas de inserción y agarre.
- Desarrollo de pipelines de imitación robótica: integrar el checkpoint en un bucle de control de simulación para generar trayectorias delta del efector final a partir de observaciones RGB y táctiles.
- Estudio de transferencia sim-to-real: usar los checkpoints como punto de partida para afinamiento con datos reales, sabiendo que requiere reentrenamiento y precauciones de seguridad.
- Análisis de normalización y cinemática: reutilizar `normalization_stats.json` y los metadatos de cinemática para reproducir la distribución de acciones de cada tarea en experimentos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa 23,26 GiB en safetensors, por lo que se requiere al menos ~24 GB de VRAM para cargar los pesos en precisión nativa; no se especifican requisitos de cuantización.
- GPU recomendadas: no disponible en la documentación; por tamaño de pesos, son necesarias GPUs de gama alta con 24 GB o más (por ejemplo, A100, H100 o RTX 4090).
- Cabida en GPU de consumo: posible en RTX 4090 (24 GB) en el límite, aunque no confirmado por el autor.
- Opciones de despliegue: carga mediante `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El modelo pertenece a la categoría de world-action models visuotactiles y no se dispone de datos de rendimiento de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Cada subdirectorio está especializado en una única tarea UniVTAC, con disposición de cámara y estadísticas de normalización propias; no es intercambiable entre tareas sin afinamiento.
- La transferencia directa de simulación a robot real (sim-to-real) requiere afinamiento adicional y precauciones de seguridad en el hardware.
- El modelo está diseñado para evaluación e investigación en simulación, no para despliegue en producción robótica real.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de seguridad física en entornos reales.
- El tamaño del repositorio completo (199,9 GB) y de cada checkpoint (23,26 GiB) implica requisitos de almacenamiento y VRAM elevados.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-UniVTAC
- Colección TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
