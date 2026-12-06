# PHANES-AI/TouchWAM-UniVTAC

## Resumen

TouchWAM UniVTAC es una colección de ocho checkpoints de modelos world-action orientados a manipulación robótica visuotáctil, desarrollados por PHANES-AI. Cada checkpoint está especializado en una tarea concreta del simulador UniVTAC (inserción de HDMI, inserción de tubo, levantamiento de botella, etc.) y combina tres componentes: un DiT de vídeo Wan2.2-TI2V-5B, un Action DiT de 1024 dimensiones y un flujo táctil regional de 6 capas, todo ello conectado mediante un codificador táctil unificado congelado (UniVTACSim).

El modelo parte del checkpoint base TouchWAM-Pretrain y se afina por tarea sobre demostraciones simuladas con observaciones RGB multivista (384x448), imágenes táctiles ópticas simuladas y acciones delta de efector final de un Franka Panda con horizonte de 32 pasos. La relevancia actual radica en que unifica percepción visual y táctil dentro de un mismo world-action model, un enfoque poco común frente a los VLA puramente visuales.

El repositorio completo ocupa 199.9 GB, con cada checkpoint individual de aproximadamente 23.26 GiB. Se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para evaluación e investigación en los benchmarks de simulación de UniVTAC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model híbrido: DiT de vídeo Wan2.2-TI2V-5B + Action DiT (1024-d) + flujo táctil regional de 6 capas + codificador táctil unificado congelado |
| Parametros totales | no disponible (pesos por checkpoint: 23.26 GiB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizer UMT5-XXL incluido) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), config.yaml, manifests JSON, tokenizer y encoder táctil empaquetados |

## Arquitectura y entrenamiento

Cada checkpoint es un bundle autocontenido (`touchwam-checkpoint-dir-v1`) que integra un DiT de vídeo Wan2.2-TI2V-5B (con VAE y encoder de texto UMT5-XXL empaquetados en el propio `model.safetensors`), un Action DiT de 1024 dimensiones que genera acciones delta del efector final, y un flujo táctil regional de 6 capas que procesa imágenes táctiles ópticas simuladas mediante un codificador táctil unificado congelado (`UniVTACSim`). Las acciones se expresan como `eef_base_delta` relativas al inicio del chunk con horizonte de 32 pasos.

El entrenamiento parte del modelo fundacional TouchWAM-Pretrain y se afina por tarea sobre demostraciones de simulación UniVTAC en modalidad `video_action_tactile`, con observaciones RGB multivista de 384x448, imágenes táctiles ópticas simuladas y acciones de Franka Panda. Cada checkpoint incluye estadísticas de normalización por cuantiles del EEF (`normalization_stats.json`) y estadísticas latentes táctiles (`touchwam_latent_statistics_phase2_delta_frames_v1.safetensors`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación robótica (chunks de 32 pasos) condicionadas por observaciones visuales y táctiles.
- Percepción visuotáctil conjunta: integra RGB multivista (384x448) con imágenes táctiles ópticas simuladas.
- Modelado world-action: el DiT de vídeo permite razonar sobre la dinámica visual del entorno además de predecir acciones.
- Especialización por tarea: ocho checkpoints independientes para `grasp_classify`, `insert_HDMI`, `insert_hole`, `insert_tube`, `lift_bottle`, `lift_can`, `pull_out_key_clean` y `put_bottle_in_shelf`.
- Control de efector final tipo Franka Panda mediante acciones delta relativas al inicio del chunk.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto libre, matemáticas ni visión general fuera del ámbito robótico.

## Casos de uso

- Benchmark de investigación en manipulación visuotáctil: evaluar el modelo en las ocho tareas de UniVTAC para comparar arquitecturas world-action frente a políticas puramente visuales.
- Inserción de precisión en simulación: usar el checkpoint `insert_HDMI` o `insert_tube` para estudiar cómo la señal táctil mejora el alineamiento fino en tareas de ensamblaje.
- Estudio de representaciones táctiles: aprovechar el codificador táctil congelado y las estadísticas latentes para analizar qué información codifica la modalidad táctil en tareas de agarre (`grasp_classify`, `lift_can`).
- Base para fine-tuning en nuevos entornos simulados: partir de `TouchWAM-Pretrain` y adaptar a otras tareas o layouts de cámara con datos propios.
- Investigación en sim-to-real: usar los checkpoints como punto de partida para experimentos de transferencia, sabiendo que requiere fine-tuning adicional y precauciones de seguridad en hardware.
- Ablaciones de arquitectura: comparar el rendimiento con y sin el flujo táctil regional de 6 capas para cuantificar la contribución de la modalidad táctil.
- Generación de datos sintéticos de manipulación: el DiT de vídeo puede emplearse para estudiar la dinámica visual de las tareas junto con las acciones predichas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada checkpoint pesa 23.26 GiB en safetensors; en precisión nativa (probablemente bf16/fp16) requiere del orden de 24 GB o más de VRAM solo para pesos, más memoria para activaciones del DiT de vídeo y del codificador táctil.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con 48 GB o más (L40S, RTX 6000 Ada). Una RTX 4090 de 24 GB queda al límite y probablemente no permite cargar el modelo completo sin cuantización.
- Cabe en GPU consumer: solo con cuantización agresiva (no documentada en la información disponible) o mediante offloading; no se garantiza.
- Opciones de despliegue: el repositorio proporciona `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Almacenamiento: descarga completa de 199.9 GB; descarga por tarea de aproximadamente 23.3 GiB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Modalidad táctil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM UniVTAC | World-action model visuotáctil | Horizonte de 32 pasos | Sí (codificador táctil unificado) | Apache 2.0 | Hugging Face (PHANES-AI) |
| Políticas VLA visuales (p. ej. RT-2, OpenVLA) | Vision-language-action | Variable | No | Variable | Pública |
| Políticas de imitación por tarea (p. ej. Diffusion Policy) | Política de difusión | Variable | Opcional | MIT / variable | Pública |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Cada checkpoint está especializado en una única tarea de UniVTAC, con layout de cámara y estadísticas de normalización fijas; no es un modelo generalista.
- La transferencia cruzada entre tareas o sim-to-real requiere fine-tuning adicional y precauciones de seguridad en hardware real.
- El modelo está entrenado exclusivamente sobre datos simulados (`UniVTACSim`); el gap de sim-to-real no está cuantificado en la información disponible.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un modelo de acciones, el riesgo principal es la ejecución de acciones incorrectas en hardware real.
- Sin datos publicados de benchmarks, no es posible validar el rendimiento frente a alternativas.
- El tamaño del repositorio (199.9 GB) y de cada checkpoint (23.26 GiB) impone requisitos de almacenamiento y VRAM significativos.
- Licencia Apache 2.0 permite uso comercial, pero el uso previsto declarado por el autor es exclusivamente investigación y evaluación en los benchmarks UniVTAC.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-UniVTAC
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Colección de modelos TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección de datasets TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
