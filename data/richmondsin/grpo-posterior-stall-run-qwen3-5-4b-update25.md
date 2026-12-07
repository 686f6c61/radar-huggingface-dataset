# richmondsin/grpo-posterior-stall-run-qwen3.5-4b-update25

## Resumen

grpo-posterior-stall-run-qwen3.5-4b-update25 es un modelo multimodal (image-text-to-text) publicado por el usuario richmondsin en Hugging Face, construido como un merge completo del modelo base Qwen/Qwen3.5-4B con un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) dentro del marco RLVB (Reinforcement Learning with Verifiable Beliefs). El modelo forma parte del trabajo de investigacion "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), cuyos autores incluyen a Richmond Sin Jing Xuan, Peilin Feng, Wenbin Wang y Soujanya Poria.

El checkpoint corresponde al update 25 de una "stall run" (una configuracion concreta del entrenamiento sin termino de longitud y con parametros especificos de fase y retencion). El merge se realizo en fp32 y se almaceno en bf16, afectando a 200 modulos LoRA con rango 16 y alpha 32, mientras que el resto de tensores del modelo permanecen identicos byte a byte al modelo base.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion: no hay model card con datos de entrenamiento detallados, benchmarks publicados ni informacion sobre licencia o idiomas. Su interes radica en ser un ejemplo reproducible del efecto de RLVB sobre un modelo de 4B con capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizacion posterior, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA merged (r 16, alpha 32, escala 2.0) |
| Metodo de entrenamiento | GRPO / RLVB, stall run, update 25 |
| Modulos fusionados | 200 |
| Tensor bytes totales | 9.319.737.856 (identico al base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto (pipeline image-text-to-text). Sobre esa base se aplico un adaptador LoRA de rango 16 y alpha 32, entrenado con GRPO en el marco RLVB descrito en el paper arXiv:2611.32884. La regla de merge aplicada a cada modulo LoRA es W <- W + (lora_alpha / r) * B @ A, es decir, una escala de 2.0, calculada en fp32 y almacenada en bf16.

La configuracion concreta del run ("stall run", sin belief score, fase 5, phase_set 240, set_keep 160, sin termino de longitud, rho_exact 1, teacher_row 1, stall_cap 3.5, stall_play 1) sugiere un ajuste fino orientado a que el agente actue conforme a sus creencias verificables en lugar de respuestas "perezosas". No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del propio GRPO.

El autor documenta verificaciones de integridad (MERGE-REPORT.json): 3 modulos aleatorios dentro del redondeo bf16 de W + s*B@A y 538 tensores restantes identicos byte a byte al base. Los ficheros no de pesos (config, tokenizer, chat template, processor configs, generation config) son los del modelo base sin cambios.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento orientado a la accion segun creencias verificables, segun la motivacion del paper RLVB.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el marco RLVB se orienta a comportamiento agentico.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre aprendizaje por refuerzo: reproduccion y analisis del efecto de RLVB/GRPO sobre un modelo de 4B, comparando el checkpoint fusionado con el base para estudiar cambios de comportamiento.
- Evaluacion de agentes que actuan segun sus creencias: uso del modelo en entornos simulados donde se mide si el agente ejecuta la accion coherente con su estado interno, aprovechando el entrenamiento especifico del run.
- Experimentos de vision-lenguaje: tareas de pregunta-respuesta sobre imagenes y descripcion de contenido visual en laboratorio, gracias a la pipeline image-text-to-text.
- Prototipado de asistentes conversacionales multimodales: conversaciones multi-turno con soporte de imagenes en entornos de desarrollo, sin garantias de produccion.
- Base para fine-tuning posterior: al ser un merge limpio sobre Qwen3.5-4B con pesos en safetensors, sirve como punto de partida para nuevos adaptadores LoRA.
- Estudio de tecnicas de merge de LoRA: analisis de la fidelidad del merge (escala 2.0, fp32 a bf16) y de su impacto en las salidas frente a base + adaptador en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue comodo en bf16; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantizacion; en 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI si el modelo base Qwen3.5-4B esta soportado; llama.cpp/Ollama requeririan conversion a GGUF no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| grpo-posterior-stall-run-qwen3.5-4b-update25 | 4,66 B | no disponible | imagen-texto | no disponible | Merge LoRA GRPO/RLVB, artefacto de investigacion |
| Qwen/Qwen3.5-4B | 4 B aprox. | no disponible | imagen-texto | no disponible | Modelo base sin ajuste RLVB |
| Alternativas de 4B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Modelo de investigacion sin model card completa: no hay informacion sobre licencia, idiomas ni datos de entrenamiento, lo que impide evaluar su uso comercial.
- Al ser un merge en bf16, las salidas pueden diferir ligeramente de las de base + adaptador en tiempo de ejecucion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no pueden evaluarse sesgos especificos.
- Limitaciones de contexto e idioma: no disponibles; se heredan las del modelo base Qwen3.5-4B, no documentadas aqui.
- Restricciones de licencia para uso comercial: desconocidas, dado que la licencia figura como no disponible; debe consultarse la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier uso.
- El checkpoint corresponde a un update intermedio (update 25) de una "stall run" concreta; no representa necesariamente el mejor estado del entrenamiento.
- Solo 65 descargas y 2 likes en el momento de la consulta: baja validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-stall-run-qwen3.5-4b-update25
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
