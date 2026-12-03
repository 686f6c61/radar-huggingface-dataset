# prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4

## Resumen

Qwen3.8-27B-think-pi-adapted-NVFP4 es una compilación cuantizada en NVFP4 del checkpoint Qwen3.8-27B-think-pi-adapted, publicado por el usuario prithivMLmods. El modelo original se construye fusionando el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` sobre el modelo base `Qwen/Qwen3.8-27B`. Ese adaptador se entrenó con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv para mejorar el rendimiento en tareas de ingeniería de software y de terminal, actuando como columna vertebral del agente de programación pi.

La versión que nos ocupa aplica cuantización post-entrenamiento (PTQ) con NVIDIA Model Optimizer usando el preset `mlp_only`, 512 muestras de calibración de `mlabonne/open-perfectblend`, longitud de secuencia 2048 y semilla 42. La cuantización excluye `lm_head`, los componentes visuales, los tensores MTP y la atención lineal, de modo que los tensores MTP se conservan en BF16. El resultado es un checkpoint unificado en formato ModelOpt de Hugging Face.

El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) y un repositorio de 31 GB distribuido en cuatro shards safetensors más un fichero MTP auxiliar. Es relevante porque combina un modelo multimodal de 27B con decodificación especulativa mediante Multi-Token Prediction y cuantización FP4 optimizada para hardware NVIDIA Blackwell, lo que reduce los requisitos de memoria frente a una ejecución en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con atención lineal, MTP y componentes visuales; no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA) con preset `mlp_only`; tensores MTP, visuales, `lm_head` y atención lineal en BF16; existe variante GGUF publicada aparte |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt, 4 shards) + `model-mtp.safetensors`; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y es multimodal de tipo image-text-to-text, con un procesador de visión configurado en `processor_config.json`. Incluye atención lineal y un módulo auxiliar de Multi-Token Prediction (MTP) que acelera la generación mediante decodificación especulativa. El checkpoint original incorpora un adaptador LoRA entrenado con AsyncGRPO sobre entornos Harbor/OpenEnv, orientado a tareas de ingeniería de software y de terminal; los datasets citados son `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`.

La cuantización se realizó con NVIDIA Model Optimizer en modo PTQ, preset `mlp_only`, con 512 muestras de calibración de `mlabonne/open-perfectblend`, longitud de secuencia 2048 y semilla 42. Se excluyeron de la cuantización `lm_head`, los componentes visuales, los tensores MTP y la atención lineal, que permanecen en BF16. El resultado es un checkpoint unificado ModelOpt compatible con `transformers`. No se detalla el número de tokens de entrenamiento del modelo base ni la composición completa del dataset de preentrenamiento.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), según el tag `thinking` y el nombre del checkpoint.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con procesador visual configurado.
- Ingeniería de software y tareas de terminal: el adaptador se entrenó específicamente para ello y actúa como columna vertebral del agente pi.
- Soporte de agentes y razonamiento multi-paso en entornos tipo Harbor/OpenEnv.
- Tool calling y function calling implícitos en el diseño de agente, aunque no se documenta el esquema exacto en la model card.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Capacidades multilingües limitadas: solo se declara inglés.

## Casos de uso

- Agente de programación automatizado: el modelo puede resolver tareas de edición de repositorios y ejecución de comandos en terminal, dado que el adaptador se entrenó con AsyncGRPO sobre entornos Harbor/OpenEnv y reporta resultados en SWE-bench Pro y Terminal-Bench 2.1.
- Automatización de CI/CD: integrado como agente que interpreta fallos de tests, propone parches y ejecuta comandos de terminal en un pipeline, aprovechando su entrenamiento específico en tareas de terminal.
- Asistente de desarrollo en IDE: generación y revisión de código con razonamiento multi-paso, adecuado por su modo de pensamiento y su ventana de contexto (no documentada, conviene verificarla antes de usarla con repositorios grandes).
- Análisis de capturas y diagramas técnicos: al ser multimodal image-text-to-text, puede procesar imágenes junto a texto, por ejemplo capturas de errores o diagramas de arquitectura.
- Evaluación automática de entornos de agente: sirve como modelo de referencia para comparar políticas en entornos Harbor/OpenEnv, ya que los datasets de entrenamiento están publicados.
- Despliegue en hardware Blackwell con requisitos de memoria reducidos: la cuantización NVFP4 permite ejecutar un modelo de 27,8B en GPUs con menos VRAM que una versión BF16, útil para prototipos en estaciones RTX Pro 6000 o servidores B200/B300.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B-think-pi-adapted (original) | Esta compilación NVFP4 |
|---|---|---|
| SWE-bench Pro (Hard 51) | 76,5% | no reevaluado |
| Terminal-Bench 2.1 | 57,5% | no reevaluado |

Los resultados corresponden únicamente al checkpoint original y no se han vuelto a medir sobre esta compilación NVFP4, según indica la propia model card. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 31 GB en total; los pesos cuantizados en FP4 suman aproximadamente 30 GB entre los cuatro shards, más 849 MB del módulo MTP en BF16. La VRAM necesaria para inferencia será superior a esa cifra por el estado de activaciones y caché KV.
- GPU recomendadas: hardware NVIDIA Blackwell, según los tags (RTX Pro 6000, GB202, B200, B300, SM120). La cuantización NVFP4 depende de estas arquitecturas.
- GPU de consumo: no se garantiza compatibilidad con GPUs consumer anteriores a Blackwell; no disponible confirmación para RTX 40xx o 50xx.
- Opciones de despliegue: `transformers` con ModelOpt, text-generation-inference (tag `text-generation-inference`) y la variante GGUF publicada en repositorio separado para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; el módulo MTP está pensado para acelerar la generación mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-NVFP4 (este) | 27,8B | no disponible | NVFP4 + BF16 parcial | apache-2.0 | Orientado a agentes de código y terminal, multimodal, MTP |
| Qwen3.8-27B-think-pi-adapted (original) | 27,8B | no disponible | BF16 | apache-2.0 | Checkpoint sin cuantizar; benchmarks reportados aquí |
| Qwen3.8-27B (base) | 27,8B | no disponible | BF16 | apache-2.0 | Modelo base sin el adaptador de agente |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está validado.
- Los benchmarks reportados (76,5% en SWE-bench Pro, 57,5% en Terminal-Bench 2.1) corresponden al checkpoint original y no se han reevaluado sobre esta compilación NVFP4; la cuantización puede degradar el rendimiento.
- La cuantización NVFP4 requiere hardware NVIDIA Blackwell; no funcionará en GPUs anteriores sin conversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código y terminal conviene validar los comandos y parches generados antes de ejecutarlos en producción.
- No se documentan sesgos conocidos ni la composición completa del dataset de entrenamiento del modelo base.
- El modelo tiene solo 34 descargas y 1 like en el momento de la consulta; es una compilación reciente y poco validada por la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B y de los datasets de entrenamiento antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4
- Variante GGUF: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint adaptado: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
