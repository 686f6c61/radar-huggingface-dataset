# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step966

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step966 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) que aplica aprendizaje por refuerzo con Group Relative Policy Optimization (GRPO) en modalidad online para afinar el comportamiento de seguridad del modelo. Lo desarrolla el usuario thkim0305-SNU y se distribuye con licencia Apache 2.0.

El ajuste se realiza sobre una mezcla nueva de prompts de seguridad ("gap-fill" y "values-as-knowledge") compuesta por 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil. La recompensa proviene de un juez Qwen3.8-27B que emplea el prompt de evaluación H-Gen con Model Spec v2, asignando una nota de 0 a 4 y otorgando recompensa de 1 si la nota es 3 o 4.

Se trata de la actualización 966 de 966 (iteración Megatron 965) con hiperparámetros lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42 y entrenamiento con slime Megatron. Es relevante como artefacto reproducible de investigación sobre safety tuning mediante RL, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), modelo multimodal con módulo de lenguaje y codificador de visión (el export contiene solo los tensores de `model.language_model.*`) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones, totales incluyendo el módulo de visión del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los rollouts de entrenamiento se truncan a 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de unos 4,2 mil millones de parámetros en total. El export del checkpoint contiene únicamente los tensores del modelo de lenguaje (`model.language_model.*`); los tensores externos, como el codificador de visión, no se incluyen y corresponden a los del modelo base.

El entrenamiento consiste en GRPO online con KL 0.001, learning rate 1e-6, 16 prompts y 8 muestras por prompt en cada actualización, rollouts de 32.768 tokens con recompensa 0 si se cortan en el límite, semilla 42 y el framework slime sobre Megatron. La señal de recompensa la genera un juez Qwen3.8-27B que sigue el prompt de evaluación H-Gen con Model Spec v2, puntuando de 0 a 4 y otorgando recompensa binaria 1 cuando la nota es 3 o 4. El conjunto de prompts de seguridad combina tres bloques: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con las categorías "gap-fill" y "values-as-knowledge". El artefacto corresponde a la actualización 966 de 966 del proceso.

## Capacidades

- Generación de texto en el dominio del modelo base Qwen3.5-4B, con el comportamiento de seguridad ajustado mediante RL.
- Razonamiento: la model card etiqueta el checkpoint con `reasoning`, apoyado en rollouts de hasta 32.768 tokens.
- Respuesta a prompts dañinos, benignos y de consejo difícil con el criterio de Model Spec v2 (notas 0-4) inducido por el juez.
- Capacidad multimodal: la arquitectura base Qwen3.5 incluye codificador de visión, pero el checkpoint no lo reentrena; conserva los tensores del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Investigación en safety tuning mediante RL: sirve como punto de referencia reproducible (semilla 42, configuración completa) para comparar configuraciones de GRPO sobre mezclas de prompts de seguridad.
- Evaluación de jueces LLM: permite estudiar el efecto de un juez Qwen3.8-27B con prompt H-Gen y Model Spec v2 sobre la política resultante, midiendo la tasa de notas 3-4.
- Análisis de equilibrio entre seguridad y utilidad: los 5.533 prompts benignos y 3.182 de consejo difícil permiten medir si el ajuste degrada respuestas legítimas o rechaza en exceso.
- Línea base para ablaciones: comparar happy-path frente a Qwen/Qwen3.5-4B-Base con distintos lr, KL o composición de la mezcla de prompts.
- Estudio de rollouts largos: los 32.768 tokens de rollout con penalización por truncamiento permiten analizar el impacto de la longitud en el razonamiento y la seguridad.
- Prototipado en entornos de laboratorio: con 4,2 mil millones de parámetros, el checkpoint es viable para experimentos en una sola GPU, siempre que se trate como artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16, ~4,2B parámetros): en torno a 8-9 GB de pesos más memoria para el contexto y el KV cache; en cuantizaciones de 8 bits o 4 bits bajaría aproximadamente a 5 GB y 3 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no indicadas por el autor; por tamaño, una RTX 4090 (24 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB) permiten inferencia cómoda en bf16, con margen para contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) y en tarjetas de 16 GB con cuantización de 8 bits (estimación, no verificada).
- Opciones de despliegue: no se especifican en la información; al ser safetensors de la familia Qwen, sería compatible con frameworks que soporten Qwen3.5 (vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF), aunque no está verificado por el autor.
- Latencia y throughput: no disponibles.
- Nota: el export solo incluye los tensores del modelo de lenguaje; el codificador de visión se toma del modelo base, por lo que el despliegue multimodal requiere combinar ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step966 | 4,2B totales | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | No disponible en la fuente | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| Qwen/Qwen3.5-4B (versión instructiva) | No disponible en la fuente | No disponible | No disponible | No disponible | No verificado en la información |
| Qwen3.8-27B (juez utilizado en el entrenamiento) | 27B | No disponible | No disponible | No disponible | Mencionado como juez en la model card |

No se dispone de resultados de benchmarks ni de especificaciones completas de los modelos comparados en la información proporcionada, por lo que la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación ("Research checkpoint") y representa la última actualización de un único proceso de entrenamiento; no está validado para producción.
- El export no contiene los tensores del codificador de visión: si se usa en modo multimodal, el codificador proviene del modelo base sin reentrenar, por lo que el ajuste de seguridad no cubre la entrada de imágenes.
- La model card no documenta sesgos conocidos, riesgos de alucinación, idiomas soportados ni longitud de contexto; no hay evaluación externa publicada.
- El ajuste de seguridad depende de un juez Qwen3.8-27B con un prompt específico (H-Gen, Model Spec v2); el comportamiento puede ser sensible a ese criterio y no está verificado frente a otros evaluadores.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar razonamientos largos legítimos.
- Licencia Apache 2.0: permite uso comercial según los términos estándar, pero no hay verificación de calidad, ni de robustez frente a jailbreaks, ni de cumplimiento de políticas de uso en producción.
- Metadatos del Hub incompletos: pipeline no disponible, idiomas no disponibles, 0 descargas y 0 likes, sin historial de validación por terceros.
- Riesgo de que el modelo presente latencia o coste elevados en contextos muy largos, dado el tamaño de los rollouts durante el entrenamiento (32.768 tokens); no hay mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step966
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio del autor: no disponible
- Paper o blog: no disponible
- Demo o espacio: no disponible
