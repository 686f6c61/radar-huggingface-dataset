# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.150.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.150.187 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a comportamiento de agente en el entorno TextCraft, un banco de tareas basado en recetas y crafting descrito en el trabajo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). Lo publica el usuario patrickamadeus como un checkpoint intermedio de una receta de aprendizaje por experiencia temprana, combinando trayectorias expertas con filas de autorreflexion generadas por el propio modelo.

El modelo no es un lanzamiento de proposito general: es un artefacto de investigacion que documenta un punto concreto del entrenamiento (actualizacion 150 de 187) y su tasa de exito medida en 170 objetivos de test retenidos, que alcanza el 51,2%. Su interes es metodologico, para quienes replican recetas de agentes con Llama 3.2, mas que como modelo listo para produccion.

Arquitectonicamente hereda el transformer denso de Llama 3.2 3B Instruct, con 3.606.752.256 parametros, contexto nativo de 128.000 tokens y licencia Llama 3.2. El repositorio contiene unicamente pesos en safetensors (7,2 GB), sin estado del optimizador ni codigo de inferencia especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2 3B Instruct, ajustado) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base); entrenamiento con maximo de 4.096 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en bf16); compatible con cuantizacion posterior al ser safetensors de Llama |
| Idiomas soportados | no disponible (heredado del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | actualizacion 150 de 187 (0,80 epocas sobre 5.967 filas) |
| Framework de entrenamiento | LlamaFactory, ajuste fino completo, bf16, gradient checkpointing |
| Hardware de entrenamiento | 4 x A100 40 GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 5e-06, cosine con 3% warmup, seed 0 |
| Batch | 32 filas por actualizacion (8 por GPU), longitud maxima 4.096 tokens |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y tokenizador Llama 3. No se modifica la arquitectura: el trabajo es un ajuste fino supervisado de todos los parametros (full fine-tune) en precision bf16 con gradient checkpointing, distribuido en 4 GPU A100 40 GB con DeepSpeed ZeRO-2 en paralelo de datos.

Los datos provienen del conjunto osunlp/early-experience, carpeta textcraft/: 374 trayectorias expertas de AgentTraj-L (AgentGym), descompuestas en una fila por paso. En total se usan 2.992 pasos expertos liberados y 2.975 filas de autorreflexion generadas por el propio modelo (la rama "SR" del nombre). El entrenamiento cubre 0,80 epocas sobre 5.967 filas, con la perdida calculada sobre cada turno del asistente en filas multiturno. El checkpoint publicado corresponde a la actualizacion 150 de 187; se guardaron checkpoints cada 50 actualizaciones y el ultimo, y todos se evaluaron con el mismo protocolo. No se aplico RLHF ni DPO adicional; la innovacion metodologica es el uso de experiencia temprana (autorreflexion mezclada con datos expertos) para inducir comportamiento de agente.

## Capacidades

- Generacion de texto y razonamiento general heredados de Llama 3.2 3B Instruct.
- Comportamiento de agente en el entorno TextCraft: interpretar el estado del juego, elegir acciones de crafting y encadenar pasos multi-turno.
- Autorreflexion: el modelo fue entrenado con filas de reflexion propias, por lo que tiende a verbalizar correcciones tras acciones fallidas.
- Seguimiento de instrucciones multiturno con perdida supervisada en cada respuesta del asistente.
- Soporte de tool calling y function calling: heredado del modelo base, no validado especificamente en este checkpoint.
- Capacidades multilingues: no evaluadas en este ajuste; las del modelo base no se documentan aqui.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en aprendizaje de agentes: replicar o comparar la receta de experiencia temprana (expertos + autorreflexion) frente a ajustes solo con datos expertos, usando este checkpoint como referencia intermedia.
- Entornos de crafting y planificacion: ejecutar episodios en TextCraft con hasta 20 rondas, evaluando la tasa de exito con temperatura 0,4 y top-p 1,0 como en la model card.
- Generacion de trayectorias sinteticas: producir pasos y reflexiones para aumentar datasets de agentes en dominios con acciones discretas y estado estructurado.
- Estudio de autorreflexion: analizar como el modelo corrige acciones fallidas y si la mezcla de filas de reflexion mejora la robustez frente a errores.
- Base para ajustes posteriores: punto de partida para continuar el entrenamiento hasta la actualizacion 187 o para fine-tuning en tareas de agente relacionadas.
- Evaluacion de checkpoints intermedios: comparar el rendimiento en la actualizacion 150 frente a los checkpoints de 50 y 100 para estudiar curvas de aprendizaje en agentes.
- Prototipado de asistentes de recetas o planificacion de recursos: usar el modelo como generador de planes paso a paso en dominios con inventario y acciones acotadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de exito | 51,2% (checkpoint 150/187) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El protocolo de test no proviene del paper original, que no incluye TextCraft, y no existe conjunto de validacion separado, por lo que la cifra debe considerarse optimista.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones segun el tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia en bf16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) e incluso GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers, al ser pesos safetensors de Llama 3.2; requiere conversion a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.150.187 | 3,6 B | 128.000 (entrenado a 4.096) | Agente TextCraft con autorreflexion | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instruccion general | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (checkpoints de referencia) | variable | no disponible | Agentes con experiencia temprana | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en TextCraft dentro de la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion con 32 descargas y 0 likes: sin validacion comunitaria ni mantenimiento conocido.
- La tasa de exito del 51,2% se mide sobre el mismo conjunto usado para seleccionar checkpoint, sin validacion separada, por lo que esta sesgada al alza.
- El checkpoint es intermedio (150 de 187 actualizaciones): no representa el resultado final de la receta.
- Solo se publican pesos; no hay estado del optimizador ni codigo de evaluacion, lo que dificulta la reproduccion exacta.
- Entrenado especificamente para TextCraft; su comportamiento fuera de ese entorno no esta evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion y de acciones invalidas en entornos con reglas estrictas, comun en modelos de 3B.
- Idiomas soportados no documentados; el ajuste se realizo sobre datos en ingles presumiblemente, sin evaluacion multilingue.
- Licencia llama3.2: uso comercial permitido con condiciones (politica de uso aceptable y obligaciones de atribucion); revisar los terminos antes de produccion.
- No apto como sustituto directo de un asistente general: el ajuste puede haber reducido capacidades conversacionales generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.150.187
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- AgentGym / AgentTraj-L: https://github.com/WooooDyy/AgentGym
