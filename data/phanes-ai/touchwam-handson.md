# PHANES-AI/TouchWAM-HandsOn

## Resumen

TouchWAM HandsOn es un checkpoint de un modelo mundo-acción (world-action model) para manipulación robótica diestra, desarrollado por PHANES-AI. Se trata de un ajuste fino del modelo fundacional TouchWAM-Pretrain sobre el benchmark de simulación HandsOn, orientado a generar trayectorias de acción de efector final a partir de observaciones visuales y señales táctiles. El modelo combina un backbone de vídeo DiT basado en Wan2.2-TI2V-5B con un Action DiT de 1024 dimensiones y una arquitectura de flujo táctil de 6 capas, todo ello en un espacio unificado de acción y propiocepción de 80 dimensiones.

Con 12.461.175.348 parámetros totales (pesos en safetensors de 23,26 GiB), el modelo se distribuye como un bundle autocontenido que incluye el DiT de vídeo, el VAE, el codificador de texto UMT5-XXL, el Action DiT, los bloques táctiles y los puentes entre componentes. Su interfaz de acción emplea deltas relativos del efector final respecto al inicio del chunk, con un horizonte de 32 pasos y normalización por cuantiles por pasos.

Es relevante ahora porque aborda la unificación de modalidades táctiles y visuales en un único modelo de mundo-acción para manipulación diestra, un área donde la mayoría de propuestas separan percepción y control. Su licencia Apache 2.0 y su empaquetado autocontenido facilitan la reproducibilidad en investigación, aunque su uso está acotado al benchmark de simulación HandsOn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dual TouchWAM regional: vídeo DiT (Wan2.2-TI2V-5B) + Action DiT 1024-d + arquitectura de flujo táctil de 6 capas en espacio unificado 80-D |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`) |
| Modelo base | PHANES-AI/TouchWAM-Pretrain |
| Horizonte de accion | 32 pasos |
| Espacio de accion | 80-D unificado (raw_58_stepwise, normalización por cuantiles) |
| Resolucion de observacion | 384x320 (letterbox) |
| Tamano del repo | 25,1 GB |

## Arquitectura y entrenamiento

TouchWAM HandsOn sigue una arquitectura de sistema dual. Por un lado, un backbone de vídeo DiT derivado de Wan2.2-TI2V-5B que procesa observaciones visuales y actúa como modelo de mundo generativo. Por otro, un Action DiT de 1024 dimensiones que produce las trayectorias de acción. Ambos se conectan mediante puentes y se complementan con una arquitectura de flujo táctil de 6 capas que integra señales de tacto en el mismo espacio latente. Todo el sistema opera en un espacio unificado de acción y propiocepción de 80 dimensiones, donde las acciones crudas de 58 dimensiones se mapean mediante normalización por cuantiles por pasos (`raw_58_stepwise`).

El ajuste fino se realizó sobre el modelo fundacional TouchWAM-Pretrain usando demostraciones de simulación de la fase 2 de HandsOn, con observaciones visuales letterboxed a 384x320 y trayectorias de acción de delta relativo del efector final respecto al inicio del chunk (`eef_base_delta`, rotación `base_left_mul`, marco de pose `simulation_world`). El checkpoint incluye el codificador táctil unificado preentrenado congelado y estadísticas latentes específicas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de trayectorias de acción de efector final para manipulación diestra en entornos simulados, con horizonte de 32 pasos.
- Procesamiento conjunto de observaciones visuales (384x320) y señales táctiles mediante el codificador táctil unificado.
- Modelado de mundo: el backbone de vídeo DiT permite generar predicciones visuales futuras como parte del proceso de decisión.
- Representación unificada de acción y propiocepción en 80 dimensiones, con normalización por cuantiles por pasos.
- Integración de codificador de texto UMT5-XXL y tokenizer incluidos, lo que sugiere condicionamiento por lenguaje (no detallado en la model card).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de lenguaje.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación en el benchmark HandsOn: el modelo está calibrado para el encuadre de cámara y el layout de acciones de esta simulación, por lo que su uso principal es la comparación de métodos de manipulación diestra en condiciones controladas.
- Investigación en modelos mundo-acción: sirve como referencia para estudiar la unificación de modalidades táctiles y visuales en un único espacio latente de acción.
- Estudio de integración táctil: el codificador táctil congelado y las estadísticas latentes permiten analizar cómo influye la señal táctil en la generación de trayectorias.
- Base para ajuste fino en nuevas tareas de manipulación: al ser un checkpoint post-entrenado sobre un modelo fundacional, puede reutilizarse como punto de partida para otras simulaciones, previa recalibración del encuadre y del layout de acciones.
- Reproducción de experimentos: el bundle autocontenido (pesos, tokenizer, normalización en JSON sin pickle) facilita la reproducibilidad en entornos de investigación.
- Prototipado de pipelines de control diestro en simulación: la interfaz de delta relativo del efector final con horizonte de 32 pasos encaja en bucles de planificación por chunks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 23,26 GiB en safetensors (precisión original), por lo que se requiere al menos ~24 GB de VRAM solo para cargar los pesos, más memoria para activaciones y el VAE.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con 24 GB o más para carga ajustada.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (por ejemplo RTX 3090/4090) si se dispone de margen para activaciones; en 16 GB no es viable sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: el cargador oficial es `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world-action models táctiles para manipulación diestra) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Calibrado específicamente para el encuadre de cámara de la simulación HandsOn (letterbox, 384x320) y el layout crudo de 58 dimensiones declarado en `normalization_sources.json`; el rendimiento no está garantizado fuera de ese entorno sin ajuste fino y verificación de seguridad.
- Uso previsto limitado a evaluación e investigación en el benchmark HandsOn; no se documenta validación en robots reales.
- No se documentan sesgos conocidos, pero al entrenarse sobre demostraciones de simulación puede heredar sesgos de la distribución de datos y del simulador.
- Riesgo de alucinación en las predicciones visuales del modelo de mundo: las trayectorias generadas deben validarse antes de cualquier despliegue físico.
- Limitaciones de idioma y contexto no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de verificación de seguridad en entornos reales desaconseja su uso directo en producción robótica sin evaluación adicional.
- El checkpoint depende del código del repositorio `PhanesAI/TouchWAM` para su carga; no es un formato estándar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-HandsOn
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Colección TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
