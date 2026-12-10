# PHANES-AI/TouchWAM-HandsOn

## Resumen

TouchWAM HandsOn es un checkpoint de investigación del modelo TouchWAM, desarrollado por PHANES-AI, especializado en manipulación diestra con retroalimentación táctil dentro del benchmark de simulación HandsOn. Se trata de un modelo de mundo-acción (world-action model) que combina un backbone de vídeo DiT `Wan2.2-TI2V-5B`, un Action DiT de 1024 dimensiones y una arquitectura de flujo táctil de 6 capas, todo unificado en un espacio de acción/propiocepción de 80 dimensiones.

El modelo parte del checkpoint fundacional TouchWAM-Pretrain y se ha ajustado fino sobre demostraciones de simulación de la fase 2 de HandsOn, con observaciones visuales en formato letterbox de 384x320 y trayectorias de acción expresadas como delta relativo del efector final respecto al inicio del chunk. Su interfaz de acción emplea un horizonte de 32 pasos y normalización por cuantiles por pasos.

Es relevante porque aborda la unificación de señales táctiles y visuales en un único modelo de mundo-acción para manipulación robótica, un área donde los modelos puramente visuales tienen dificultades con tareas de contacto fino. El checkpoint, de 12.461.175.348 parámetros y 25,1 GB de repositorio, se distribuye como un bundle autocontenido bajo licencia Apache 2.0, lo que facilita su reproducción en entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-system regional TouchWAM: video DiT `Wan2.2-TI2V-5B` + Action DiT de 1024-d + arquitectura de flujo táctil de 6 capas en espacio unificado de acción/propiocepción de 80-d |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 23,26 GiB), bundle `touchwam-checkpoint-dir-v1` |
| Horizonte de accion | 32 pasos |
| Espacio de accion | Delta relativo del efector final (`eef_base_delta`), rotacion `base_left_mul`, marco `simulation_world`, 58-D crudo mapeado a 80-D unificado |
| Resolucion de observacion | 384x320 (letterbox) |
| Modelo base | PHANES-AI/TouchWAM-Pretrain |

## Arquitectura y entrenamiento

TouchWAM HandsOn es un sistema dual: por un lado, un backbone de vídeo DiT basado en `Wan2.2-TI2V-5B` con su VAE y codificador de texto UMT5-XXL; por otro, un Action DiT de 1024 dimensiones que genera trayectorias de acción. A esto se suma una arquitectura de flujo táctil de 6 capas que integra señales táctiles en el mismo espacio latente que las acciones y la propiocepción, unificadas en 80 dimensiones. El checkpoint incluye además un codificador táctil unificado preentrenado y congelado (`encoder_target.safetensors`) junto con estadísticas latentes.

El ajuste fino se realizó sobre demostraciones de simulación de la fase 2 de HandsOn, con observaciones visuales redimensionadas a 384x320 mediante letterbox y acciones expresadas como delta relativo del efector final respecto al inicio del chunk. La normalización usa cuantiles por pasos (`raw_58_stepwise`) mapeados a los slots unificados de 80 dimensiones, con estadísticas empaquetadas en JSON sin pickle. El bundle es autocontenido: incluye el DiT de vídeo, VAE, codificador de texto UMT5, tokenizador y codificador táctil, por lo que no requiere descargas externas para inferencia. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación diestra en un horizonte de 32 pasos.
- Integración de percepción visual y táctil en un espacio unificado de acción/propiocepción de 80 dimensiones.
- Modelado de mundo-acción: predicción conjunta de dinámica visual y acciones.
- Procesamiento de observaciones visuales en 384x320 con formato letterbox.
- Codificación de instrucciones mediante texto UMT5-XXL (tokenizador incluido).
- Rotación del efector final mediante `base_left_mul` y marcos de pose `simulation_world`.
- Normalización por cuantiles por pasos para el layout de 58-D crudo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible (la visión es específica del dominio robótico).

## Casos de uso

- Investigación en manipulación diestra simulada: el modelo sirve como referencia para evaluar políticas táctiles-visuales en el benchmark HandsOn, con horizonte de 32 pasos y acciones en delta relativo.
- Ablación de señal táctil: al incluir un codificador táctil congelado y bloques de flujo táctil, permite aislar la contribución de la modalidad táctil frente a la puramente visual en tareas de contacto.
- Generación de datos sintéticos de trayectorias: el componente de world-action model puede usarse para predecir dinámica visual y acciones, útil para aumentar datasets de manipulación en simulación.
- Transferencia a entornos reales previa verificación: el checkpoint puede servir de inicialización para ajuste fino en robots reales, aunque requiere recalibración de cámara y layout de acciones.
- Estudio de espacios de acción unificados: el mapeo de 58-D crudo a 80-D unificado con normalización por cuantiles es un caso de estudio para diseñar interfaces de acción comunes entre tareas.
- Reproducción de resultados del paper: el bundle autocontenido y la normalización en JSON permiten reproducir la evaluación del benchmark sin dependencias externas.
- Desarrollo de políticas con entrada de texto: el tokenizador UMT5-XXL incluido permite condicionar acciones mediante instrucciones en lenguaje natural, útil para experimentos de generalización por instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el `model.safetensors` pesa 23,26 GiB en precisión nativa; se requiere al menos ~24 GB de VRAM para cargar los pesos en FP16/BF16, más memoria para activaciones y el VAE de vídeo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o GPUs consumer de 24 GB o más (RTX 3090, RTX 4090) para cargar el checkpoint completo; GPUs de 16 GB requerirían cuantización, no documentada.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) siempre que se disponga de memoria suficiente para activaciones; en GPUs de 16 GB no está garantizado.
- Opciones de despliegue: el cargador oficial `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el pipeline es `robotics`, no generación de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TouchWAM HandsOn | 12,46 B | no disponible | Vídeo + táctil + acción | Apache 2.0 | Hugging Face (bundle autocontenido) |
| TouchWAM-Pretrain | no disponible | no disponible | Vídeo + táctil + acción | no disponible | Hugging Face (modelo base) |
| Alternativas de manipulación diestra táctil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Calibrado específicamente al encuadre de cámara de la simulación HandsOn (letterbox, 384x320); el rendimiento no está garantizado fuera de ese entorno sin ajuste fino.
- El layout de acción/propiocepción de 58-D crudo está declarado en `normalization_sources.json`; desviarse de él invalida la normalización.
- Uso previsto limitado a evaluación e investigación en el benchmark HandsOn; no se declara aptitud para producción ni para robots reales sin verificación de seguridad.
- Riesgo de alucinación en la predicción de dinámica visual y acciones: no se documentan métricas de calibración ni de incertidumbre.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: no disponibles; el condicionamiento textual usa UMT5-XXL, pero no se especifican idiomas evaluados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a investigación y evaluación del benchmark.
- El checkpoint depende del código del repositorio `PhanesAI/TouchWAM` para la carga; no es un formato estándar de transformers.
- El `model_path: /path/to/Wan2.2-TI2V-5B` de `config.yaml` es un placeholder no usado cuando `video_backbone.components` está presente; modificarlo sin cuidado puede romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-HandsOn
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Colección TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Colección TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Código: https://github.com/PhanesAI/TouchWAM
- Página del proyecto: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
