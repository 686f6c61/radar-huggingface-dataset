# patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.187.187

## Resumen

textcraft_Qwen2.5-7B_SR_bs32_ILSR.187.187 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario patrickamadeus, orientado a tareas de agente en el entorno TextCraft. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parametros, y se entrena sobre trayectorias expertas y filas de autorreflexion del dataset osunlp/early-experience para aprender a resolver objetivos de crafteo dentro de un mundo basado en texto.

El modelo se enmarca en la linea de investigacion "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que estudia como los agentes pueden mejorar a partir de su propia experiencia y reflexion, no solo de demostraciones expertas. Este checkpoint concreto corresponde a la actualizacion 187 de un calendario de 187 actualizaciones (1,00 epocas sobre 5.967 filas de entrenamiento), es decir, el modelo ha completado su schedule de entrenamiento.

Es relevante para investigadores que trabajan en agentes basados en modelos de lenguaje, aprendizaje por experiencia temprana y evaluacion en entornos de texto, ya que publica los pesos finales junto con un resultado medido de tasa de exito del 54,1% en un conjunto de prueba retenido de 170 objetivos de TextCraft. No es un modelo de proposito general: es un artefacto de investigacion especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa una longitud maxima de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; admite cuantizacion posterior con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | no disponibles (heredados de Qwen2.5-7B-Instruct, no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros. El entrenamiento se realizo con LlamaFactory en modo supervised fine-tuning con todos los parametros, precision bf16 y gradient checkpointing, sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits con learning rate 5e-06, schedule coseno con 3% de warmup y semilla 0. El tamano de lote fue de 32 filas por actualizacion (8 por GPU) con una longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multiturno.

Los datos de entrenamiento provienen del release TextCraft de osunlp/early-experience: 374 trayectorias expertas de AgentGym AgentTraj-L, un total de 2.992 pasos expertos publicados y 2.975 filas de reflexion publicadas, lo que suma 5.967 filas de entrenamiento. La variante "SR" del nombre indica self-reflection: se combinan las filas de reflexion del propio release con las filas expertas. El checkpoint publicado corresponde a la actualizacion 187 de 187, es decir, 1,00 epocas completas; no se incluye el estado del optimizador. No se documento ninguna innovacion arquitectonica adicional sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el dominio del entorno TextCraft.
- Ejecucion de acciones de agente paso a paso para resolver objetivos de crafteo en un mundo de texto.
- Aprendizaje por experiencia temprana: el ajuste incorpora filas de autorreflexion, lo que orienta al modelo a razonar sobre sus propias trayectorias.
- Soporte de tool calling / function calling: no documentado especificamente para este checkpoint, aunque el modelo base Qwen2.5-7B-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: si, es su proposito principal, con episodios de hasta 20 rondas en la evaluacion.
- Capacidades multilingues: no declaradas en la model card; heredadas del modelo base pero no verificadas por el autor.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio para este checkpoint.

## Casos de uso

- Investigacion en agentes de texto: el modelo sirve como punto de partida reproducible para estudiar aprendizaje por experiencia temprana, comparando el ajuste con filas de reflexion frente a solo expertos en el entorno TextCraft.
- Evaluacion de agentes en entornos de crafteo: permite medir tasas de exito en objetivos retenidos y analizar curvas de aprendizaje entre checkpoints del mismo schedule.
- Generacion de trayectorias sinteticas: puede producir episodios de agente que, tras filtrado, alimenten pipelines de destilacion o data augmentation para otros modelos.
- Baseline en experimentos de self-reflection: al estar entrenado con filas de reflexion del propio release, es un control adecuado para comparar metodos de reflexion alternativos.
- Estudio de sensibilidad a hiperparametros: el nombre del checkpoint codifica batch, learning rate y schedule, lo que facilita reproducir y comparar configuraciones en una misma infraestructura de 4 x A100 40 GB.
- Prototipado de bucles de agente con contexto de 4.096 tokens: util para validar integraciones de planificacion y ejecucion de acciones en entornos de texto antes de escalar a modelos mayores.
- Analisis de fallos y alucinacion en agentes: con una tasa de exito del 54,1%, aproximadamente la mitad de los episodios fallan, lo que lo convierte en un corpus util para estudiar modos de error en planificacion de acciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de exito | 54,1% | 1 episodio por objetivo, maximo 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8 GB de pesos; en 4 bits, en torno a 4-5 GB de pesos, mas overhead.
- GPU recomendadas: A100 40 GB u 80 GB, H100 para despliegue de produccion; el entrenamiento original uso 4 x A100 40 GB con ZeRO-3.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado, y en RTX 3090/4080 (16-24 GB) con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con accelerate; el autor no documenta ninguna configuracion de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SR_bs32_ILSR.187.187 | 7,62 B | no disponible (entrenamiento a 4.096) | 54,1% de exito en TextCraft (170 objetivos) | apache-2.0 | Hugging Face, 28 descargas |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,62 B | 32.768 tokens (segun el modelo base) | No evaluado en TextCraft en la informacion disponible | apache-2.0 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma familia textcraft_Qwen2.5-7B | 7,62 B | no disponible | No disponible | apache-2.0 | Repositorio del mismo autor |

La comparacion con el modelo base en TextCraft no esta publicada en la informacion disponible, por lo que no puede cuantificarse la mejora atribuible al ajuste.

## Limitaciones y advertencias

- Es un modelo especializado en TextCraft; su comportamiento fuera de ese entorno no esta evaluado y probablemente degrade respecto al modelo base.
- La tasa de exito del 54,1% implica que cerca de la mitad de los episodios fallan; no es adecuado para tareas de produccion sin verificacion humana.
- El conjunto de prueba se uso tambien para seleccionar checkpoint, sin validacion separada, por lo que la metrica es optimista y no debe interpretarse como estimacion insesgada.
- El protocolo de evaluacion (temperatura 0,4, top-p 1,0, 20 rondas) no proviene de un paper de referencia para TextCraft, lo que dificulta la comparacion directa con otros trabajos.
- No se documentan sesgos, idiomas soportados ni evaluaciones de robustez; se heredan los del modelo base Qwen2.5-7B-Instruct sin analisis adicional.
- La licencia apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad en dominios generales.
- Solo se publican pesos, no el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.187.187
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- AgentGym (origen de AgentTraj-L): https://github.com/WooooDyy/AgentGym
