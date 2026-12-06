# richmondsin/grpo-posterior-pool-run-qwen3.5-4b

## Resumen

grpo-posterior-pool-run-qwen3.5-4b es un modelo multimodal image-text-to-text publicado por el usuario richmondsin (Richmond Sin Jing Xuan) como parte del trabajo de investigacion RLVB (Reinforcement Learning with Verifiable Beliefs), asociado al paper arXiv:2611.32884 "Lazy Agents Answer Against Their Own Beliefs". No es un modelo entrenado desde cero: es el modelo base Qwen/Qwen3.5-4B con un adaptador LoRA del propio run de entrenamiento fusionado directamente en los pesos (merge rule W <- W + (lora_alpha/r) * B @ A, escala 2.0, calculado en fp32 y almacenado en bf16).

El modelo resuelve el problema de los "agentes perezosos" en entornos de razonamiento multi-paso: agentes que responden en contra de sus propias creencias internas. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con recompensas verificables, sin termino de longitud y sin belief score, en la fase 5 del run (phase_set 240, set_keep 160, update 25). El resultado es un checkpoint de investigacion de aproximadamente 4.660 millones de parametros, con arquitectura Qwen3.5 y pipeline image-text-to-text.

Es relevante por su caracter experimental: demuestra una receta de RL con recompensas verificables aplicada a un modelo de 4B con capacidad de vision, y publica el adaptador fusionado de forma reproducible (hash sha256 del adaptador, MERGE-REPORT.json con verificaciones de fusión). Su uso previsto es la investigacion, no producción directa: la model card no documenta licencia, idiomas ni evaluaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, pipeline image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), repo de 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-4B, un transformer multimodal que acepta imagen y texto como entrada (image-text-to-text). Sobre esa base se aplico un adaptador LoRA de rango r=16 y lora_alpha=32, que se fusiono en 200 modulos del modelo; el resto de tensores (538) son byte-identicos al base, y los ficheros no de pesos (config, tokenizer, chat template, processor, generation config) se mantienen sin cambios. La fusion se realizo en fp32 y se almaceno en bf16, por lo que las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador por separado.

El entrenamiento es un run de GRPO (RLVB, Reinforcement Learning with Verifiable Beliefs) sin belief score, en la fase 5 (phase_set 240, set_keep 160, sin termino de longitud), en el update 25. La innovacion tecnica central del paper es usar recompensas verificables para ensenar al agente a actuar conforme a lo que cree, corrigiendo el comportamiento de agentes que responden en contra de sus propias creencias. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (tag conversational en el repo).
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del base Qwen3.5-4B.
- Razonamiento multi-paso orientado a agentes, reforzado mediante GRPO con recompensas verificables.
- Alineacion entre creencias internas y acciones/respuestas (objetivo explicito del paper RLVB).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible salvo la entrada de imagen implícita en el pipeline.

## Casos de uso

- Investigacion en RL para agentes: reproducir o extender el experimento RLVB comparando este checkpoint (update 25, fase 5) con el modelo base para medir el efecto de las recompensas verificables sobre la coherencia creencia-accion.
- Evaluacion de coherencia en agentes multi-paso: usar el modelo en tareas donde el agente debe actuar segun su estado interno (por ejemplo, planificacion con herramientas) y analizar si responde en contra de sus propias creencias.
- Experimentos de vision-lenguaje a escala 4B: al ser image-text-to-text, sirve como punto de partida para tareas de descripcion de imagenes o VQA en entornos de laboratorio con recursos limitados.
- Base para ablaciones de LoRA: el repo documenta rango, alpha, escala de fusion y hash del adaptador, lo que permite reproducir la fusion y comparar base + adaptador frente al modelo fusionado.
- Prototipado de asistentes conversacionales en investigación: conversaciones multi-turno con el chat template del base, util para estudiar degradaciones o mejoras introducidas por el RL.
- Estudio de tecnicas de merge: el MERGE-REPORT.json y las comprobaciones de byte-identidad permiten validar pipelines de fusion de adaptadores en bf16 frente a fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 B parametros x 2 bytes), mas overhead de activaciones, KV cache y procesador de imagen; en la practica se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs de 16 GB pueden requerir cuantizacion, que no esta documentada en el repo.
- Cabe en GPU consumer: si, en RTX 4090 / RTX 3090 (24 GB) en bf16; en GPUs de 16 GB probablemente solo con cuantizacion no publicada.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint y requeririan conversion o validacion propia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-pool-run-qwen3.5-4b | ~4,66 B | no disponible | imagen-texto | no disponible | Hugging Face (69 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible | imagen-texto | la del base (consultar repo) | Hugging Face |
| Alternativas de ~4B con vision | no disponible | no disponible | imagen-texto | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a parametros, modalidad y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantia de uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier despliegue.
- Modelo de investigacion en un update intermedio (update 25, fase 5): no es un checkpoint final ni esta validado para produccion.
- Diferencias numericas por la fusion en bf16: las salidas pueden no coincidir exactamente con base + adaptador en tiempo de ejecucion.
- Riesgo de alucinacion inherente a modelos de 4B, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base y no esta verificado.
- Sesgos: no se documentan evaluaciones de sesgo, seguridad o toxicidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en tareas estandar.
- Contexto maximo no disponible: no se puede planificar el uso con documentos o conversaciones largas sin verificarlo en el config del base.
- Repo con muy baja adopcion (69 descargas, 2 likes): soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-pool-run-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
