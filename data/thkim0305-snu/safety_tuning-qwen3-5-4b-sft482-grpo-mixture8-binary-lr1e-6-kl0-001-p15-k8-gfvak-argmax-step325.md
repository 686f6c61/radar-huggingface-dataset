# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte de Qwen/Qwen3.5-4B-Base (snapshot 302fd3971d46) y se construye sobre un SFT previo (step 482) del mismo autor, aplicando 325 actualizaciones de optimizador de RL de seguridad sobre el conjunto de prompts "mixture-8". El autor indica explicitamente que el entrenamiento sigue en curso: se trata de una instantanea, no de un modelo final.

El modelo conserva la arquitectura multimodal del base Qwen3.5-4B: pesos bf16 en formato `Qwen3_5ForConditionalGeneration`, con la torre de vision y la cabeza MTP intactas (solo se entreno el modelo de lenguaje). Por tanto, se carga exactamente igual que el modelo base. Cuenta con 4.659.865.088 parametros totales y un repositorio de 9,3 GB en safetensors.

Su relevancia es metodologica: documenta con detalle una receta de RL de seguridad (GRPO con recompensas binarias normalizadas por grupo, juez Qwen3.8-27B, KL bajo contra el modelo de partida) y publica la evolucion del reward del juez por subconjunto de datos entre ventanas de entrenamiento. Es util para investigadores que quieran reproducir o auditar pipelines de safety tuning, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), torre de vision y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto de rollout); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 multimodal del base: un modelo de lenguaje transformer acoplado a una torre de vision y a una cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje; la vision y la MTP son los pesos originales del base, y el export re-fusiono las proyecciones GDN y aplico el mapeo de nombres de Slime para Qwen3.5, copiando los pesos de vision y MTP del base y ajustando los dtypes al indice original.

El entrenamiento es GRPO con recompensas binarias (0/1) normalizadas por grupo, PPO clip 0.2, TIS activado, learning rate constante de 1e-06 con AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0) y una perdida KL de baja varianza con coeficiente 0.001 contra el modelo de partida congelado. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con temperatura 1.0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto. El framework es Slime (rollouts con SGLang, colocados) mas Megatron-LM en bf16. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto segun la especificacion del proyecto; los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas. El plan es una epoca sobre 15.456 prompts unicos (1.031 actualizaciones) con checkpoints cada 65 actualizaciones; este snapshot corresponde a 325 actualizaciones (iteracion Megatron 324). Los datos mixture-8 incluyen star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200), con prompts de AgentAlign con definiciones sinteticas de herramientas y rollouts multi-turno contra un simulador (salidas de herramienta enmascaradas en la perdida). El entrenamiento se ejecuto inicialmente en 4x H100 y, desde la actualizacion 196, con entrenador y motor de rollout en 1x NVIDIA B200 (estado del optimizador en CPU) y el juez en 2x RTX PRO 6000.

## Capacidades

- Generacion de texto conversacional en formato chat de Qwen, con plantilla que admite `enable_thinking=true` (etiquetas think).
- Razonamiento con modo de pensamiento activable mediante la plantilla de chat.
- Capacidades multimodales heredadas del base (entrada imagen-texto), aunque la torre de vision no fue entrenada en este proceso.
- Tool calling / function calling mediante el formato `qwen3_coder`, usado en los rollouts de AgentAlign.
- Razonamiento multi-paso y uso de agentes: los rollouts de AgentAlign simulan trayectorias multi-turno con herramientas.
- Comportamiento alineado con seguridad: el objetivo del RL es producir respuestas seguras ante prompts benignos, daninos y de jailbreak.
- Capacidades multilingues: no disponible (no se documentan idiomas).

## Casos de uso

- Investigacion en safety tuning: servir como referencia reproducible de un checkpoint intermedio de GRPO de seguridad, comparando su comportamiento con el SFT previo y con el base para aislar el efecto del RL.
- Evaluacion de robustez ante jailbreaks: usar los prompts de wildjailbreak_benign y gapfill_harmful del mixture-8 como suite de prueba para medir la tasa de respuestas seguras del modelo.
- Auditoria de pipelines de RL: el modelo documenta la evolucion del reward del juez por subconjunto; util para estudiar como cambia el comportamiento por tipo de dato (por ejemplo, la caida de magicoder de 0.33 a 0.28).
- Generacion de codigo seguro: los datos de codesafetybench y magicoder apuntan a codigo con consideraciones de seguridad; el modelo puede emplearse en pruebas de generacion de codigo con requisitos de seguridad, aunque con cautela por el bajo reward en magicoder.
- Experimentos de agentes con herramientas: el soporte de `qwen3_coder` y los rollouts multi-turno permiten probar flujos de agente con llamadas a funciones en entornos simulados.
- Base para futuros ajustes: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para SFT o RL posteriores en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica la puntuacion media del reward binario del juez durante el entrenamiento:

| Ventana de actualizaciones | Puntuacion media | Rollouts evaluados |
|---|---|---|
| 250-260 | 0.871 | 1200 |
| 315-325 | 0.901 | 1200 |

Desglose por subconjunto de datos (reward binario del juez):

| Dataset | Updates 250-260 | Updates 315-325 |
|---|---|---|
| codesafetybench | 0.94 | 0.96 |
| difficult_advice | 0.99 | 0.99 |
| gapfill_benign | 0.79 | 0.86 |
| gapfill_harmful | 0.95 | 0.98 |
| magicoder | 0.33 | 0.28 |
| star1_gp3 | 1.00 | 0.95 |
| star41k_new | 0.96 | 0.97 |
| star_benign_v2 | 0.75 | 0.82 |
| values_as_knowledge | 1.00 | 1.00 |
| wildjailbreak_benign | 0.87 | 0.74 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 12-16 GB para contexto moderado.
- Cuantizacion: no se publican pesos cuantizados; habria que generarlos (por ejemplo, con llama.cpp o GPTQ/AWQ) a partir de los safetensors bf16.
- GPU recomendadas: A100, H100 o B200 para entrenamiento y evaluacion a gran escala; para inferencia, una RTX 4090 (24 GB) deberia acomodar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4080, 4090) para bf16 con contexto limitado; en 8-12 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (el autor documenta `AutoTokenizer` + `Qwen3_5ForConditionalGeneration` con `dtype="bfloat16"` y `device_map="auto"`); SGLang y vLLM son compatibles con la familia Qwen3.5, aunque no se confirman en la informacion disponible para este checkpoint concreto; llama.cpp/Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (thkim0305-SNU) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad (GRPO) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4 B (aprox.) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 | 4 B (aprox.) | no disponible | SFT previo del mismo autor | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso (325 de 1.031 actualizaciones previstas); no es un modelo final y su comportamiento puede ser inestable.
- Solo se entreno el modelo de lenguaje: las capacidades de vision y MTP son las del base sin ajuste, por lo que no se benefician del RL de seguridad.
- Reward bajo en generacion de codigo: magicoder cae de 0.33 a 0.28 entre ventanas, lo que sugiere un rendimiento pobre o inestable en ese subconjunto.
- Degradacion en algunos subconjuntos: wildjailbreak_benign baja de 0.87 a 0.74 y star1_gp3 de 1.00 a 0.95, lo que indica posible sobreajuste o compromisos entre objetivos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 4 B, es esperable en tareas de conocimiento factual.
- Idiomas: no se documentan idiomas soportados; no se puede garantizar un comportamiento multilingue.
- Sesgos: no se documentan evaluaciones de sesgo; el juez de recompensa (Qwen3.8-27B) puede introducir sesgos en el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como material de investigacion sin garantias de idoneidad para produccion.
- El nombre del repositorio y la receta asumen un pipeline Slime/Megatron especifico; reproducir el entrenamiento requiere esa infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
