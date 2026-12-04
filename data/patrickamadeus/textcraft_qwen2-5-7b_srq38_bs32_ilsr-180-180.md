# patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.180.180

## Resumen

textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.180.180 es un ajuste fino completo del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario patrickamadeus en Hugging Face, especializado en actuar como agente sobre el entorno TextCraft. El modelo no es un modelo de propósito general nuevo, sino un derivado de Qwen2.5-7B-Instruct entrenado con supervisión (SFT) para resolver tareas de fabricación de objetos en el mundo de texto de TextCraft, un benchmark de agentes incluido en el ecosistema early-experience de osunlp.

El entrenamiento combina 2.992 pasos de trayectorias expertas liberadas del dataset textcraft de osunlp/early-experience con 2.752 filas de "reflexión" generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base, filtradas con el propio modelo base. Se trata de una implementación de la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que busca mejorar el comportamiento de agentes mediante reflexión sobre experiencias propias.

El resultado reportado por el autor es una tasa de éxito del 50,0% en un conjunto de 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, con un máximo de 20 rondas por episodio. El modelo tiene 7.615.616.512 parámetros, se distribuye en safetensors con licencia Apache 2.0 y ocupa 15,2 GB en el repositorio. Es relevante ahora como ejemplo reproducible de ajuste fino de agentes con datos de reflexión sintética y como artefacto de investigación para quien trabaje en entornos de texto y aprendizaje por experiencia temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más, pero no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, pero no se declaran en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros, y se somete a un ajuste fino completo (todos los parámetros, bf16, con gradient checkpointing) mediante LlamaFactory en modo supervisado. El entrenamiento se ejecutó sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate de 5e-06 con schedule coseno y 3% de warmup, semilla 0, batch de 32 filas por actualización (8 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente en las filas multiturno. El schedule consta de 180 actualizaciones, equivalentes a 1,00 época sobre 5.744 filas de entrenamiento, y los pesos publicados corresponden a la actualización 180 (sin estado del optimizador).

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del dataset textcraft de osunlp/early-experience (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) con 2.752 filas de reflexión escritas por Qwen3.8-27B (con el modo de razonamiento desactivado) a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexión se conservó solo si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la acción experta; se usó la primera válida y se descartó el estado si ninguna lo era. La innovación técnica principal es, por tanto, la metodología de "early experience": el agente aprende de la reflexión sobre sus propias alternativas ejecutadas, no solo de la imitación de trayectorias expertas. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Qwen2.5-7B-Instruct, aunque el ajuste está orientado a TextCraft.
- Ejecución de agentes en entornos de texto: el modelo está entrenado para emitir acciones dentro del bucle de TextCraft (recetas, crafting, comandos del entorno).
- Razonamiento multi-paso dentro de un episodio: hasta 20 rondas por episodio en la evaluación reportada.
- Aprendizaje por reflexión: el ajuste incorpora filas donde el modelo razona sobre resultados de acciones alternativas, lo que refuerza la corrección de decisiones.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; se hereda del modelo base, pero no se documenta para este ajuste.
- Capacidades multilingües: no documentadas para este ajuste; dependen del modelo base.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el ajuste es solo de texto y no declara modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el pipeline de "early experience" sobre TextCraft usando este checkpoint como referencia de tasa de éxito (50,0%) y comparar con el modelo base sin ajustar.
- Evaluación de agentes en entornos de texto: usar el modelo como política de referencia en TextCraft para medir generalización a objetivos no vistos, dado que el test se compone de 170 metas sin trayectoria de entrenamiento.
- Generación de datos de reflexión: emplear el modelo como generador de alternativas y reflexiones en nuevos entornos de texto, siguiendo el esquema descrito en la model card.
- Ajuste fino posterior (continual learning): partir de estos pesos para experimentar con nuevas rondas de SFT o con RL sobre TextCraft u otros benchmarks de AgentGym.
- Docencia y divulgación: ejemplo concreto y reproducible de ajuste fino completo con LlamaFactory y DeepSpeed ZeRO-3 en 4×A100 40GB, útil para explicar pipelines de SFT para agentes.
- Análisis de robustez: estudiar cómo se comporta un agente de 7B entrenado con reflexión sintética frente a variaciones de prompt, temperatura y número de rondas en TextCraft.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos held-out) | Tasa de éxito | 50,0% | Checkpoint 180/180; máximo 20 rondas; temperatura 0,4; top-p 1,0; sin conjunto de validación separado, por lo que la puntuación del mejor checkpoint es optimista |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este ajuste. El autor advierte que la comparación de checkpoints se hizo sobre el mismo conjunto de test, sin validación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 18-22 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40GB u 80GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16 con contextos moderados.
- GPU de consumo: cabe en RTX 4090/3090 en bf16; en GPUs de 16 GB o menos sería necesario cuantizar, lo que requiere convertir los pesos a GGUF o AWQ por cuenta del usuario.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF), Transformers con accelerate. El autor no documenta ninguna integración específica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.180.180 | 7,62B | 4.096 (entrenamiento) | Agente TextCraft vía early experience | Apache 2.0 | Hugging Face (30 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 (según modelo base) | Propósito general, instrucciones | Apache 2.0 | Hugging Face (ampliamente disponible) |
| Modelos de agente sobre AgentGym/TextCraft | no disponible | no disponible | Agentes de texto | variable | no disponible |

La comparación directa con otros ajustes de agente sobre TextCraft no está disponible en la información proporcionada. El modelo base Qwen2.5-7B-Instruct es la referencia natural, pero no se ofrece su tasa de éxito en TextCraft en esta ficha.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a TextCraft; su rendimiento en tareas generales puede degradarse respecto al modelo base y no se documenta.
- Evaluación optimista: no hay conjunto de validación separado; los checkpoints se compararon sobre el mismo test, por lo que el 50,0% es una cota optimista.
- Protocolo de test no estándar: la model card indica que no es un protocolo del paper (que no incluye TextCraft), sino uno propio con temperatura 0,4 y top-p 1,0.
- Datos de reflexión sintéticos: las reflexiones fueron generadas por Qwen3.8-27B y filtradas con el modelo base; pueden introducir sesgos o artefactos del generador.
- Riesgo de alucinación: como todo modelo de lenguaje, puede emitir acciones o recetas inválidas; en TextCraft esto se traduce en episodios fallidos.
- Idiomas: no se declaran idiomas soportados para este ajuste; el uso en castellano no está validado.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datasets de entrenamiento (osunlp/early-experience y AgentGym).
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin reconstruir el estado.
- Baja adopción: 30 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRq38_bs32_ILSR.180.180
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Repositorio AgentGym: no disponible en la información proporcionada
- Repositorio LlamaFactory: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
