# PHANES-AI/TouchWAM-HandsOn

## Resumen

TouchWAM HandsOn es un checkpoint de un modelo de accion y mundo visual (`video_action`) desarrollado por PHANES-AI, afinado a partir del modelo base TouchWAM-Pretrain para la simulacion de manipulacion diestra HandsOn. No es un modelo de lenguaje generativo al uso, sino un world-action model orientado a robotica: predice trayectorias de accion de efector final a partir de observaciones visuales y senales tactiles, con un horizonte de 32 pasos en un espacio unificado de accion y propiocepcion de 80 dimensiones.

La arquitectura es un sistema dual que combina un DiT de video `Wan2.2-TI2V-5B`, un Action DiT de 1024 dimensiones y una arquitectura de flujo tactil de 6 capas, con un total de 12.461.175.348 parametros en los pesos. El checkpoint es autocontenido (25,1 GB en el repositorio) e incluye el DiT de video, el VAE, el codificador de texto UMT5-XXL, los bloques tactiles y los puentes entre componentes.

Su relevancia radica en que unifica modalidades visuales, tactiles y de accion en un unico espacio para manipulacion diestra, un problema donde la mayoria de los modelos previos tratan la vision, el tacto y la accion de forma separada. La licencia CC BY-NC 4.0 restringe el uso comercial sin permiso expreso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TouchWAM dual-system regional: DiT de video Wan2.2-TI2V-5B + Action DiT de 1024-d + flujo tactil de 6 capas |
| Parametros totales | 12.461.175.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; horizonte de accion de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (uso comercial requiere permiso separado) |
| Formato de pesos | safetensors (bundle `touchwam-checkpoint-dir-v1`, `model.safetensors` de 23,26 GiB) |

## Arquitectura y entrenamiento

TouchWAM HandsOn es un sistema dual con tres componentes principales: un DiT de video basado en `Wan2.2-TI2V-5B`, un Action DiT de 1024 dimensiones y una arquitectura de flujo tactil de 6 capas, todo ello operando en un espacio unificado de accion y propiocepcion de 80 dimensiones. La interfaz de accion usa delta relativo de efector final respecto al inicio del chunk (`eef_base_delta`), rotacion `base_left_mul` y marco de pose `simulation_world`, con un horizonte de 32 pasos y normalizacion por cuantiles `raw_58_stepwise` mapeada a los 80 slots unificados.

El modelo se ha afinado a partir de TouchWAM-Pretrain sobre demostraciones de simulacion de la fase 2 de HandsOn, con observaciones visuales con letterbox de 384x320 y trayectorias de accion de tipo `eef_base_delta` en modalidad `video_action`. El repositorio incluye un codificador tactil preentrenado congelado (`encoder_target.safetensors`) y estadisticas latentes (`touchwam_latent_statistics_phase2_delta_frames_v1.safetensors`), ademas de un paquete de normalizacion JSON sin pickle y el tokenizador UMT5-XXL. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de trayectorias de accion de efector final en un horizonte de 32 pasos para manipulacion diestra en simulacion.
- Procesamiento conjunto de observaciones visuales (384x320 con letterbox) y senales tactiles mediante el flujo tactil de 6 capas.
- Representacion unificada de accion y propiocepcion en 80 dimensiones a partir de un layout bruto de 58 dimensiones (`raw_58_stepwise`).
- Integracion de un backbone de video generativo (`Wan2.2-TI2V-5B`) con un Action DiT de 1024 dimensiones para modelado de mundo y accion.
- Codificador de texto UMT5-XXL incluido en el bundle, aunque no se documentan capacidades de generacion de texto ni de dialogo.
- No se documentan tool calling, function calling, capacidades de agente multi-paso ni soporte multilingue.

## Casos de uso

- Evaluacion en el benchmark HandsOn: el checkpoint esta calibrado para el encuadre de camara de la simulacion HandsOn (`letterbox`, 384x320) y el layout de 58 dimensiones declarado en `normalization_sources.json`, por lo que su uso principal es la evaluacion comparativa de manipulacion diestra en ese entorno.
- Investigacion en world-action models: sirve como referencia para estudiar la unificacion de vision, tacto y accion en un unico espacio de 80 dimensiones y comparar con arquitecturas separadas.
- Desarrollo de politicas de manipulacion diestra: el horizonte de 32 pasos y la interfaz `eef_base_delta` permiten generar chunks de accion que pueden integrarse en bucles de control de robots simulados.
- Experimentos de transferencia desde el modelo base: al derivar de TouchWAM-Pretrain, permite estudiar tecnicas de post-entrenamiento sobre demostraciones de simulacion en fase 2.
- Investigacion sobre fusion tactil: el flujo tactil de 6 capas y el codificador tactil congelado permiten analizar como las senales tactiles influyen en la prediccion de acciones.
- Reproduccion de resultados del paper: con el bundle autocontenido y el codigo de `PhanesAI/TouchWAM` se pueden reproducir las evaluaciones publicadas en arXiv:2612.09653.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso `model.safetensors` ocupa 23,26 GiB, por lo que se requiere al menos esa cantidad de memoria en precision de almacenamiento, mas el overhead de activaciones del DiT de video y del Action DiT.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del checkpoint (25,1 GB de repositorio) encaja en GPU de centro de datos con 40-80 GB (A100, H100), pero no se confirma en la documentacion.
- Cabe en GPU de consumo: no disponible; el tamano de pesos supera la VRAM de las GPU de consumo habituales en precision completa.
- Opciones de despliegue: carga mediante `touchwam.serving.model_loader.load_from_checkpoint_dir` con `device="cuda"`; descarga con `hf download PHANES-AI/TouchWAM-HandsOn --local-dir ./TouchWAM-HandsOn`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| TouchWAM HandsOn | 12.461.175.348 | horizonte de accion de 32 pasos | CC BY-NC 4.0 | Hugging Face (PHANES-AI) |
| TouchWAM-Pretrain | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face (modelo base) |
| Wan2.2-TI2V-5B | 5B (componente de video) | no disponible | licencia upstream | Hugging Face (Wan-AI) |
| UMT5-XXL | no disponible | no disponible | licencia upstream | Hugging Face (google) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Calibrado exclusivamente para el encuadre de camara de la simulacion HandsOn (`letterbox`, 384x320) y el layout de 58 dimensiones de accion y propiocepcion; el rendimiento no esta garantizado fuera de ese entorno sin reentrenamiento y verificacion de seguridad.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin permiso separado de los titulares de derechos; los componentes de terceros (Wan2.2-TI2V-5B y UMT5-XXL) mantienen sus licencias originales.
- El modelo esta orientado a investigacion y evaluacion en simulacion, no a despliegue en robots reales sin validacion adicional.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma porque el modelo no es de lenguaje generativo.
- El checkpoint depende de codigo especifico (`touchwam.serving.model_loader`) y de un formato de bundle propio (`touchwam-checkpoint-dir-v1`), lo que limita su portabilidad a otros frameworks de inferencia.
- El placeholder `model_path: /path/to/Wan2.2-TI2V-5B` en `config.yaml` no se usa cuando `video_backbone.components` esta presente; confundirlo puede provocar errores de carga.

## Enlaces

- Hugging Face: https://huggingface.co/PHANES-AI/TouchWAM-HandsOn
- Coleccion TouchWAM Models: https://huggingface.co/collections/PHANES-AI/touchwam-models-6b14d2541caa2fabe363554b
- Coleccion TouchWAM Datasets: https://huggingface.co/collections/PHANES-AI/touchwam-datasets-6b14d259033bd05fdde3c6ca
- Codigo: https://github.com/PhanesAI/TouchWAM
- Project Page: https://touchwam.phanes-ai.com/
- Paper: https://arxiv.org/abs/2612.09653
- Modelo base: https://huggingface.co/PHANES-AI/TouchWAM-Pretrain
- Componente upstream Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Componente upstream UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Licencia: https://huggingface.co/PHANES-AI/TouchWAM-HandsOn/blob/main/LICENSE
- Licencias de terceros: https://huggingface.co/PHANES-AI/TouchWAM-HandsOn/blob/main/THIRD_PARTY_LICENSE.txt
