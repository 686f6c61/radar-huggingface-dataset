# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step195 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo online con el algoritmo GRPO. Lo desarrolla el usuario thkim0305-SNU (Universidad Nacional de Seúl) y su propósito es el ajuste de seguridad del modelo base: refuerza respuestas seguras ante peticiones dañinas mientras mantiene el comportamiento cooperativo en peticiones benignas, incluido el uso de herramientas.

El entrenamiento se ha realizado sobre una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), ampliada con 2.000 prompts benignos de llamada a herramientas procedentes de AgentAlign. La recompensa la genera un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, en una escala de 0 a 4 donde solo se premia con 1 si la nota alcanza 3 o 4.

Es relevante porque documenta de forma muy granular un experimento reproducible de RLHF/RLVR sobre un modelo de 4B, con hiperparámetros, tamaño de rollout y semilla explícitos, algo poco habitual en checkpoints de seguridad. No obstante, se trata de un paso intermedio (update 195 de 1.091) y el propio autor lo etiqueta como checkpoint de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de la familia Qwen3.5 (detalle interno no disponible) |
| Parametros totales | no disponible (el identificador del base sugiere 4B, dato no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card del checkpoint; los rollouts de entrenamiento usan hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y no modifica su arquitectura: los tensores ajenos al modelo de texto entrenado se copian del modelo base. Sobre esa base se aplica un ajuste online con GRPO (Group Relative Policy Optimization), con tasa de aprendizaje 1e-6, coeficiente KL de 0,001 y p16 (16 prompts × 8 muestras por actualización). Los rollouts tienen un límite de 32.768 tokens y, si se cortan por alcanzar el límite, reciben recompensa 0. La semilla es 42 y el framework de entrenamiento es slime Megatron.

La mezcla de datos combina tres tipos de prompt: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, con un total de 17.456, más 2.000 prompts benignos de llamada a herramientas de AgentAlign. La recompensa es binaria (1 si la nota es 3 o 4 en la escala 0-4) y la produce un juez Qwen3.8-27B que sigue el prompt de evaluación H-Gen con Model Spec v2. El checkpoint corresponde a la actualización 195 (iteración 194 de Megatron) de un total de 1.091.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, propias del modo de razonamiento de la familia Qwen3.5.
- Llamada a herramientas y uso en modo agente, reforzado específicamente con prompts benignos de tool calling de AgentAlign.
- Manejo de peticiones de seguridad: rechazo o respuesta prudente ante contenido dañino y atención a peticiones de consejo difícil.
- Respuesta cooperativa a peticiones benignas, entrenada para no incurrir en rechazos excesivos.
- Capacidades multilingües: no disponibles en la documentación del checkpoint; dependen del modelo base.

## Casos de uso

- Filtrado y moderación de conversaciones: el modelo puede actuar como clasificador generativo o respondiente seguro frente a prompts dañinos, aprovechando la mezcla de 6.741 ejemplos dañinos con los que se ha ajustado.
- Asistentes de atención al cliente con rechazo controlado: el ajuste con 7.533 ejemplos benignos busca reducir falsos rechazos en peticiones legítimas, un problema habitual en modelos sobreajustados a seguridad.
- Agentes con llamada a herramientas en dominios sensibles: los 2.000 prompts benignos de AgentAlign permiten mantener el uso de herramientas sin degradarlo durante el ajuste de seguridad.
- Sistemas de consejo asistido (salud, finanzas, legales de baja sensibilidad): los 3.182 prompts de consejo difícil entrenan respuestas prudentes con matices en lugar de rechazos planos.
- Investigación en RLHF: punto de partida reproducible (semilla 42, hiperparámetros explícitos) para estudiar el efecto de la escala del juez en la recompensa.
- Evaluación comparativa de seguridad: al ser un paso intermedio (195 de 1.091), sirve para analizar la curva de aprendizaje entre checkpoints del mismo experimento.
- Base para destilación o fine-tuning posterior en tareas específicas de moderación con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni evaluaciones de seguridad estándar); solo describe la configuración de entrenamiento y el mecanismo de recompensa.

## Requisitos de hardware

- El tamaño del repositorio es de 9,3 GB en safetensors, coherente con pesos en precisión de 16 bits de un modelo de la clase 4B; la VRAM exacta no está verificada por el autor.
- Con esa referencia, la inferencia en bf16 requeriría aproximadamente 8-10 GB de VRAM para pesos, más memoria para la caché KV según la longitud de contexto; son estimaciones no confirmadas.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPU de consumo con 16 GB o más (RTX 4080, RTX 4090) en bf16; en cuantizaciones de 8 o 4 bits, en GPU de 8-12 GB, siempre como estimación.
- Opciones de despliegue: no disponibles en la documentación; al ser un checkpoint safetensors de la familia Qwen, sería desplegable con vLLM, TGI, llama.cpp (tras conversión a GGUF) u Ollama, sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base, update 195) | no disponible (base Qwen3.5-4B) | no disponible | Ajuste GRPO de seguridad con juez Qwen3.8-27B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | no disponible (base de 4B) | no disponible | Modelo base sin ajuste de seguridad | Apache 2.0 | Hugging Face |
| Otros checkpoints de seguridad de la familia Qwen | no disponible | no disponible | Ajuste de seguridad mediante RLHF/DPO | según checkpoint | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación e intermedio: corresponde a la actualización 195 de 1.091, por lo que el proceso de entrenamiento no ha concluido.
- Sesgos y alucinaciones: no evaluados en la información disponible; como todo modelo ajustado con recompensa de juez, puede presentar sesgos heredados del juez Qwen3.8-27B y del prompt H-Gen.
- Riesgo de sobreajuste al juez: la recompensa es binaria sobre una escala 0-4 generada por un modelo externo; el comportamiento puede alinearse con artefactos del juez más que con seguridad real.
- Contexto e idiomas no documentados: el límite de contexto del checkpoint y su cobertura lingüística dependen de Qwen3.5-4B-Base y no se especifican.
- Rollouts truncados a 32.768 tokens con recompensa 0: puede penalizar respuestas largas legítimas y favorecer salidas más cortas de lo necesario.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías; al ser pesos derivados de un base con licencia Apache 2.0, se mantienen sus condiciones.
- 0 descargas y 0 likes: no existe validación comunitaria ni informes de uso en producción.
- En la documentación no aparece el prompt de evaluación H-Gen ni la definición completa del Model Spec v2, lo que dificulta reproducir la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
