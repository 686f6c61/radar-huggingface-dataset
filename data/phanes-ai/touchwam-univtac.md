# PHANES-AI/TouchWAM-UniVTAC

## Resumen

TouchWAM UniVTAC es un conjunto de ocho checkpoints de la familia TouchWAM, un world-action model (WAM) para manipulación robótica visuotáctil desarrollado por PHANES-AI. Cada checkpoint está especializado en una tarea de simulación del benchmark UniVTAC (grasp_classify, insert_HDMI, insert_hole, insert_tube, lift_bottle, lift_can, pull_out_key_clean, put_bottle_in_shelf) y une un DiT de vídeo Wan2.2-TI2V-5B, un Action DiT de 1024 dimensiones y un flujo táctil regional de 6 capas junto con un encoder táctil unificado congelado que procesa imágenes táctiles ópticas simuladas (UniVTACSim).

El modelo parte del foundation model TouchWAM-Pretrain y se afina por tarea sobre demostraciones simuladas con observaciones RGB multivista de 384x448 y acciones delta de efector final de un Franka Panda con horizonte de 32 pasos. Su relevancia radica en la unificación de modalidades (vídeo, acción y tacto) en una única arquitectura que escala a tareas de manipulación de precisión, un campo donde los modelos puramente visuales tienen dificultades para cerrar el lazo de contacto.

La ficha corresponde a la versión publicada en diciembre de 2026; el repositorio pesa 199,9 GB porque agrupa los ocho checkpoints (unos 23,26 GiB cada uno). La licencia es CC BY-NC 4.0, por lo que su uso es de investigación y no comercial sin permiso expreso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model híbrido: DiT de vídeo Wan2.2-TI2V-5B + Action DiT (1024-d) + flujo táctil regional de 6 capas + encoder táctil unificado congelado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador UMT5-XXL incluido) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`, `model.safetensors` de 23,26 GiB por tarea) |

## Arquitectura y entrenamiento

TouchWAM combina un backbone de generación de vídeo (Wan2.2-TI2V-5B, un DiT de 5B) con un Action DiT de dimensión 1024 dedicado a predecir acciones, y un flujo táctil regional de 6 capas que incorpora información de contacto. La entrada táctil se procesa mediante un encoder unificado congelado (UniVTACSim) entrenado previamente, cuyas estadísticas latentes se distribuyen junto al checkpoint. Las acciones se representan como deltas de efector final (`eef_base_delta`) relativos al inicio del chunk, con un horizonte de 32 pasos.

El entrenamiento parte del modelo base TouchWAM-Pretrain y aplica fine-tuning supervisado por tarea sobre demostraciones de simulación UniVTAC en la modalidad `video_action_tactile`, con observaciones RGB multivista a 384x448, imágenes táctiles ópticas simuladas y cinemática de Franka Panda. La model card no detalla el número de tokens, la composición exacta del dataset ni si se usó RLHF o DPO. Cada checkpoint es autocontenido: incluye pesos, tokenizador UMT5-XXL, encoder táctil y estadísticas de normalización cuantílica por paso.

## Capacidades

- Generación de acciones de manipulación robótica en el espacio de efector final (`eef_base_delta`) con horizonte de 32 pasos.
- Predicción de vídeo y acción condicionada conjuntamente (world-action model).
- Integración de percepción visuotáctil: procesa RGB multivista y tacto óptico simulado para tareas de contacto e inserción.
- Condicionamiento textual mediante el tokenizador UMT5-XXL incluido.
- Especialización en 8 tareas UniVTAC: clasificación de agarre, inserción de HDMI, agujero, tubo, levantar botella, levantar lata, sacar llave y colocar botella en estantería.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni generación de código: es un modelo específico de robótica.

## Casos de uso

- Evaluación de benchmarks de manipulación visuotáctil: usar cada checkpoint como referencia para comparar métodos en las 8 tareas UniVTAC con métricas de éxito reproducibles.
- Investigación en control de inserción de precisión (insert_HDMI, insert_tube, insert_hole): el flujo táctil aporta señal de contacto crítica para cerrar el lazo en tareas de tolerancia estrecha.
- Estudio de world-action models para planificación: el componente de vídeo permite generar rollouts visuales junto a las acciones, útil para análisis de predictibilidad en simulación.
- Base para fine-tuning en nuevas tareas: partir de TouchWAM-Pretrain o de un checkpoint afinado y adaptar a configuraciones de cámara o objetos distintos.
- Benchmarking de encoders táctiles: el encoder unificado congelado actúa como componente reutilizable para comparar representaciones táctiles en manipulación.
- Docencia e investigación en robótica de contacto: el paquete autocontenido (pesos, tokenizador, y normalización) facilita reproducibilidad en laboratorio.
- Estudio de transferencia sim-to-real como línea de trabajo: los checkpoints sirven de punto de partida para experimentos de adaptación, siempre con medidas de seguridad hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño por checkpoint: 23,26 GiB en `model.safetensors` (8 checkpoints del repositorio suman unos 187 GiB; tamaño total del repo 199,9 GB).
- Inferencia en precisión completa requiere en torno a los 46-48 GB de VRAM; con cuantización (no documentada) podría reducirse.
- GPU recomendadas: A100 80 GB, H100 80 GB o A6000 48 GB. Con 23,26 GiB en BF16 no cabe en GPUs de 24 GB sin cuantización.
- Con cuantización a 8 bits (no documentada) podría encajar en GPUs de 32-40 GB; no hay cuantizaciones oficiales publicadas.
- Despliegue: la model card indica `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos dentro de la información proporcionada. Cabe mencionar únicamente que TouchWAM se apoya en Wan2.2-TI2V-5B como backbone de vídeo, y que su propuesta se diferencia por el flujo táctil regional y el encoder unificado de tacto, pero sin cifras publicadas para contrastar.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso no comercial; cualquier uso comercial requiere permiso de PHANES-AI. Los componentes Wan2.2-TI2V-5B y UMT5-XXL conservan sus licencias originales (ver `THIRD_PARTY_LICENSE.txt`).
- Cada checkpoint está especializado en una tarea concreta, con configuración de cámaras y estadísticas de normalización propias; el uso fuera de esa tarea requiere fine-tuning.
- La transferencia sim-to-real no está demostrada y exige fine-tuning y precauciones de seguridad en robot físico.
- El encoder táctil está congelado y entrenado sobre tacto óptico simulado (`UniVTACSim`); puede generalizar mal a sensores reales de otra naturaleza.
- No hay idiomas, benchmarks ni datos de cuantización publicados; la evaluación de robustez queda pendiente.
- Riesgo de alucinación en la generación de vídeo del backbone de mundo; las acciones dependen de la calidad de la representación visual y táctil.
- El repositorio pesa 199,9 GB; la descarga por tarea (`--include`) es necesaria para evitar descargar todo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-UniVTAC
- Paper: https://arxiv.org/abs/2612.09653
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
- Colección de modelos TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección de datasets TouchWAM: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Componente upstream Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Componente upstream UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Licencia: https://huggingface.co/PHANES-AI/TouchWAM-UniVTAC/blob/main/LICENSE
- Licencias de terceros: https://huggingface.co/PHANES-AI/TouchWAM-UniVTAC/blob/main/THIRD_PARTY_LICENSE.txt
