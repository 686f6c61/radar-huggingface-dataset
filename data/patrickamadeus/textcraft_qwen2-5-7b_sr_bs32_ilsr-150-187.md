# patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.150.187

## Resumen

textcraft_Qwen2.5-7B_SR_bs32_ILSR.150.187 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en el entorno TextCraft, un benchmark de agentes basado en texto en el que el agente debe fabricar objetos combinando ingredientes mediante comandos de crafting. El objetivo del entrenamiento es dotar al modelo base de capacidades de agencia multi-paso en este dominio concreto.

El entrenamiento sigue la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y utiliza los datos publicados en osunlp/early-experience. La variante SR (self-reflection) combina las trayectorias expertas liberadas con filas de autorreflexión generadas por el propio modelo, mezcladas con las filas expertas. El checkpoint publicado corresponde a la actualización 150 de un calendario de 187 actualizaciones, es decir, aproximadamente 0,80 épocas sobre 5.967 filas de entrenamiento.

Se trata de un modelo de pesos únicamente (no incluye el estado del optimizador), con licencia Apache 2.0 y un total de 7.615.616.512 parámetros según los safetensors del repositorio. Su relevancia es acotada: es una pieza de investigación sobre aprendizaje de agentes en entornos textuales, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune completo del base |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base Qwen2.5-7B no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el multilingüismo del base Qwen2.5, no verificado en esta ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615 millones de parámetros. El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing, usando LlamaFactory para supervisión fina (SFT). El entrenamiento se ejecutó sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 5e-06, calendario coseno con 3% de warmup, semilla 0 y lote de 32 filas por actualización (8 por GPU). La pérdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos provienen del conjunto osunlp/early-experience (directorio textcraft/): 374 trayectorias expertas de AgentTraj-L de AgentGym, una fila de entrenamiento por paso, lo que suma 2.992 pasos expertos liberados y 2.975 filas de reflexión liberadas. La variante SR mezcla las filas de autorreflexión con las expertas. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, un episodio por objetivo, máximo 20 rondas, temperatura 0,4 y top-p 1,0. No hay conjunto de validación separado: los checkpoints se comparan sobre el mismo test, por lo que la mejor puntuación es optimista.

## Capacidades

- Ejecución de tareas de agencia multi-paso en el entorno TextCraft: interpretar objetivos, planificar la secuencia de comandos y combinar ingredientes hasta fabricar el objeto solicitado.
- Generación de texto y razonamiento conversacional heredados de Qwen2.5-7B-Instruct.
- Autorreflexión sobre trayectorias propias, ya que el entrenamiento incluye filas de reflexión generadas por el modelo.
- Soporte de tool calling y function calling: no verificado específicamente en este fine-tune; se hereda potencialmente del base, pero no está documentado en la model card.
- Capacidades multilingües: no documentadas para este checkpoint.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir y comparar la metodología Early Experience con self-reflection sobre TextCraft, usando este checkpoint como referencia de la variante SR en la actualización 150.
- Evaluación de agentes en entornos textuales: servir como baseline entrenado para medir tasas de éxito en los 170 objetivos de test definidos por el autor (55,3% en este checkpoint).
- Estudio de autorreflexión: analizar cómo la mezcla de filas de reflexión con filas expertas afecta al comportamiento del agente en tareas de crafting.
- Ablaciones de datos: comparar esta variante SR frente a otras variantes del mismo autor (distintos brazos, lotes o etiquetas de datos) para aislar el efecto de la composición del dataset.
- Fine-tuning posterior sobre dominios de agencia: partir de este checkpoint como inicialización para entornos de agentes similares, dado que ya ha sido expuesto a trayectorias multi-paso.
- Docencia y demostraciones: ilustrar en un curso o tutorial cómo se entrena un agente textual con SFT completo y DeepSpeed ZeRO-3 sobre hardware modesto (4 x A100 40 GB).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de éxito en TextCraft (170 objetivos held-out, 20 rondas, temp. 0,4, top-p 1,0) | 55,3% en este checkpoint |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La cifra de 55,3% es optimista según el propio autor, porque el checkpoint se seleccionó sobre el mismo conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB según longitud de contexto y lote.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; el entrenamiento se realizó con 4 x A100 40 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización (no publicada en el repo, pero convertible a GGUF/AWQ por el usuario).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; transformers con accelerate para pruebas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SR_bs32_ILSR.150.187 | 7,6 B | 4.096 (entrenamiento) | Agente TextCraft (SR) | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | contexto nativo del base | Propósito general, instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras variantes del mismo autor (otros brazos/lotes) | 7,6 B | 4.096 | Agente TextCraft | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en TextCraft en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para TextCraft; su rendimiento en tareas generales puede degradarse respecto al base.
- Puntuación optimista: el checkpoint se eligió sobre el mismo conjunto de test, sin validación separada, por lo que el 55,3% sobreestima el rendimiento real.
- Pesos únicamente: no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento desde este punto.
- Contexto limitado a 4.096 tokens en entrenamiento; no se documenta el contexto nativo del base en esta ficha.
- Idiomas y sesgos: no documentados; hereda los sesgos de Qwen2.5-7B-Instruct y de los datos de AgentGym.
- Riesgo de alucinación en comandos de crafting fuera de distribución; no hay evaluación de robustez publicada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de producción.
- Sin pipeline declarado ni idiomas declarados en la model card; descargas muy bajas (36), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.150.187
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de la metodología: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558 — https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory — https://github.com/hiyouga/LLaMA-Factory
- AgentGym (origen de AgentTraj-L): https://github.com/WooooDyy/AgentGym
