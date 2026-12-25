# Thox-ai/ThoxMOPD-Proof0-SmolLM3-3B

## Resumen

ThoxMOPD-Proof0-SmolLM3-3B es un artefacto de investigación publicado por Thox-ai que documenta una ejecución de destilación on-policy multi-profesor (MOPD, por sus siglas en inglés) sobre el modelo SmolLM3-3B. El modelo parte del checkpoint MixtSFT de la familia Open-MOPD (BytedTsinghua-SIA) y se somete a 60 pasos de optimización con `AsyncDistillationTrainer` de TRL, usando tres profesores especializados (matemáticas, código e instruction-following) entrenados por Open-MOPD desde el mismo checkpoint.

El objetivo declarado no es el despliegue, sino la verificación de infraestructura: comprobar que Thox puede servir, enrutar, entrenar y evaluar un pipeline MOPD completo, y reproducir dentro del margen de ruido el resultado publicado de 60 pasos del blog de Hugging Face. El modelo tiene 3.075.098.624 parámetros, ventana de contexto de 19.456 tokens y licencia Apache 2.0, y solo soporta inglés según los metadatos.

Resulta relevante para investigadores que quieran reproducir recetas de destilación on-policy con profesores múltiples y para equipos que evalúen si un modelo derivado de SmolLM3-3B puede servir como base en tareas de matemáticas e instrucciones estructuradas, aunque las mejoras observadas (AIME24 de 15,00 a 19,17; IFEval estricto de 66,54 a 73,20) son modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM3-3B; derivado de Open-MOPD-SmolLM3-3B-MixSFT) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 19.456 tokens (según `max_model_len` del servidor estudiante) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre `BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT`, que a su vez deriva de SmolLM3-3B. La receta es una destilación on-policy multi-profesor (MOPD) usando TRL `AsyncDistillationTrainer` (`trl.experimental.async_distillation`), con función de pérdida reverse KL (`beta = 1.0`), `teacher_top_k = 1`, `max_completion_length = 16384`, batch por dispositivo de 4 × acumulación de gradientes 16, tasa de aprendizaje 1,5e-6 constante y `max_staleness = 8`. Se realizaron exactamente 60 pasos de optimización.

Los profesores son `Open-MOPD-SmolLM3-3B-RL-Math`, `Open-MOPD-SmolLM3-3B-RL-Code` y `Open-MOPD-SmolLM3-3B-RL-IF`, todos entrenados por Open-MOPD desde el mismo checkpoint MixSFT y con el mismo tokenizador que el estudiante. El enrutamiento por dominio asigna cada prompt (matemáticas, código o instruction-following) a su profesor correspondiente. Los datos provienen de `BytedTsinghua-SIA/Open-MOPD-Data`, archivo `rl_prompt_mix/train.parquet`, con mezcla de prompts en proporción 40/40/20 (math/code/IF, semilla 42); la model card indica explícitamente que esta mezcla naive no se corrigió, reproduciendo el desequilibrio conocido en la proporción de tokens.

El despliegue se organizó en 4 GPU H200: GPU 0 con servidor vLLM del estudiante, GPU 1 con profesores de matemáticas e IF secuenciales (0,42 de memoria cada uno), GPU 2 con el profesor de código (0,85) y GPU 3 para entrenamiento. Los profesores emplean `--logprobs-mode processed_logprobs --max-logprobs -1` con `--max-model-len` fijado 64 tokens por encima de los 19.456 del estudiante. Thox documenta cuatro desviaciones respecto al ejemplo original: checkpointing cada 10 pasos, eliminación de Trackio por motivos de exposición de prompts, `logging_steps = 1` y fijación/vendoring del tooling.

## Capacidades

- Generación de texto en inglés y razonamiento de nivel intermedio en problemas matemáticos de tipo AIME.
- Resolución de problemas matemáticos competitivos (AIME24 y AIME25 evaluados en el artefacto).
- Seguimiento de instrucciones formativas evaluado con ifeval en modo estricto.
- Generación y comprensión de código (evaluación no bloqueante; no se reportan métricas de código en el artefacto).
- Razonamiento multi-paso con etiquetas think heredadas de SmolLM3 (la model card indica que el prompt de sistema de IF las exige en el preámbulo).
- Capacidad multilingüe: solo inglés declarado en los metadatos; capacidades en otros idiomas no disponibles.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de agente y razonamiento de múltiples pasos con invocación a herramientas: no disponible.

## Casos de uso

- Reproducción de investigación en destilación on-policy multi-profesor: como artefacto de referencia para validar pipelines TRL `AsyncDistillationTrainer`, sirve para comparar recetas, métricas por profesor (`teacher_jsd/<id>`) y el desequilibrio de proporción de tokens entre profesores.
- Evaluación de infraestructura de entrenamiento: el modelo documenta el diseño de servicios vLLM por GPU y el enrutamiento por dominio; útil para equipos que despliegan arquitecturas similares de estudiante con varios profesores.
- Benchmarking de matemáticas en modelos de 3B: con AIME24 = 19,17 y AIME25 = 23,33, el artefacto se puede usar como punto de partida para comparar aproximaciones de destilación sobre el mismo SmolLM3-3B.
- Seguimiento de instrucciones formateadas: con ifeval estricto de 73,20 tras el ajuste, el modelo es adecuado como base experimental para tareas de instrucciones precisas en inglés (por ejemplo, generación de correos o respuestas con formato estricto).
- Línea base para experimentos de RL o SFT posteriores: al estar en safetensors y con licencia Apache 2.0, se puede cargar como checkpoint inicial en pipelines de continuación de entrenamiento.
- Estudio del efecto de desviaciones de reproducción: sirve para comparar métricas cuando se introducen cambios como checkpointing intermedio o eliminación de logging externo frente al recipe original.
- Conjunto de validación de implementaciones de decodificación y servido vLLM: el modelo permite comprobar el comportamiento de un servidor vLLM con 19.456 tokens de contexto en evaluación de matemáticas e IF.

## Benchmarks y rendimiento

| Modelo | AIME24 (mean accuracy, 4 muestras) | AIME25 (mean accuracy, 4 muestras) | IFEval (estricto) |
|---|---|---|---|
| MixSFT (punto de partida, en esta ejecución) | 15,00 | 20,83 | 66,54 |
| **Este artefacto: MOPD con TRL, 60 pasos** | **19,17** | **23,33** | **73,20** |
| Blog de Hugging Face: MixSFT / 60 pasos (contexto) | 17,5 / 24,2 | 19,2 / 22,5 | no disponible |

Notas del método de evaluación según la model card: se usan los conjuntos y scorers liberados de Open-MOPD, con un único harness aplicado a dos checkpoints (inicio MixSFT y paso 60). AIME se evalúa con 4 muestras por problema (media de exactitud). IFEval se puntúa con el scorer oficial de Google Research en modo estricto prompt-level, eliminando el preámbulo `<think></think>` exigido por el prompt de sistema de IF antes del cálculo (sin eliminar, las mismas respuestas puntúan 52,7, lo que la model card atribuye a un artefacto de formato, no a una propiedad del modelo). El código no se usa como métrica bloqueante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 3.075.098.624 parámetros, en fp16/bf16 se necesita aproximadamente 6 GB de VRAM solo para pesos, más overhead de atención y KV-cache. En cuantización de 8 bits (no publicada en el repo) cabría en tarjetas consumer de 8-12 GB, pero conviene tratar cualquier cifra como estimación, no como dato publicado.
- GPU recomendadas (inferencia): no disponible; no se reportan recomendaciones en la model card. En contexto de entrenamiento, la receta se ejecutó en 4 × H200 en un único contenedor HF Jobs.
- Cabe en consumer GPU: previsiblemente en GPUs con 12 GB o más en bf16 y en 8 GB con cuantización, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el modelo se sirvió con vLLM durante el entrenamiento (servidor estudiante en GPU 0 con `VLLM_SERVER_DEV_MODE=1` y transferencia de pesos por NCCL). Al estar en safetensors y derivar de SmolLM3-3B, otros motores (llama.cpp, Ollama, TGI) serían posibles previa conversión, aunque no están documentados en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | AIME24 | AIME25 | IFEval estricto |
|---|---|---|---|---|---|---|
| ThoxMOPD-Proof0-SmolLM3-3B | 3.075.098.624 | 19.456 | apache-2.0 | 19,17 | 23,33 | 73,20 |
| BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT | no disponible (familia SmolLM3-3B) | no disponible | no disponible en esta ficha | 15,00 (rein-run) / 17,5 (blog) | 20,83 (rein-run) / 19,2 (blog) | 66,54 (rein-run) |
| Profesores RL-Math, RL-Code, RL-IF de Open-MOPD | familia SmolLM3-3B | no disponible | no disponible en esta ficha | no disponible | no disponible | no disponible |
| SmolLM3-3B (base de la familia) | 3B | no disponible | depende del repositorio original | no disponible | no disponible | no disponible |

Nota: las cifras del blog de Hugging Face corresponden a la ejecución de referencia y presentan ligeras diferencias respecto al rein-run de Thox; la model card las considera contexto.

## Limitaciones y advertencias

- El artefacto es una verificación interna de pipeline, no un modelo de producto; la propia model card indica que no tiene ruta de promoción y que no se debe usar en despliegue, distribución ni reclamaciones de capacidades.
- Solo inglés declarado en metadatos; no hay datos de rendimiento en otros idiomas.
- Mejoras pequeñas y dentro de rangos limitados: AIME24 sube 4,17 puntos, AIME25 2,50 puntos, IFEval 6,66 puntos respecto al checkpoint de partida. No hay datos de código (bloqueantes) ni de otras tareas.
- La mezcla de datos es naive (40/40/20 sin corrección), lo que genera desequilibrio de proporción de tokens entre profesores; la model card lo documenta como limitación conocida.
- El contexto de 19.456 tokens es amplio para un 3B, pero no se han publicado pruebas de degradación por posición.
- IFEval está evaluado tras eliminar el preámbulo think del prompt de sistema; sin ese stripping, IFEval estricto se reduce a 52,7, lo que refleja una dependencia fuerte del formato de prompt.
- Licencia Apache 2.0 permite uso comercial del artefacto en sí, pero las restricciones de uso derivadas de la model card (no despliegue/producto) deben respetarse en la medida en que el autor las declare.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; no hay evaluación de sesgo ni de seguridad.
- No se reportan estabilidad numérica, precisión en cuantizaciones ni comportamiento bajo temperatura/sampling; los parámetros de muestreo usados en la evaluación provienen de las filas del dataset de Open-MOPD, no de una guía de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Proof0-SmolLM3-3B
- Checkpoint base: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT
- Profesor RL-Math: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Math
- Profesor RL-Code: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Code
- Profesor RL-IF: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-IF
- Dataset Open-MOPD: https://huggingface.co/datasets/BytedTsinghua-SIA/Open-MOPD-Data
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
