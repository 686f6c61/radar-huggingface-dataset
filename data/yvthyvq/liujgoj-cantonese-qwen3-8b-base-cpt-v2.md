# Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2

## Resumen

Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2 es un modelo de lenguaje de 8.190 millones de parametros desarrollado por el usuario Yvthyvq, consistente en un ajuste por preentrenamiento continuado (Continued Pre-Training, CPT) del modelo base Qwen3-8B-Base de Alibaba. Su objetivo especifico es internalizar la ortografia latina del cantonés denominada Liujgoj (溜歌), un sistema de escritura romanizado derivado del Jyutping que busca ser una ortografia independiente y determinista para el cantonés. El modelo no es un modelo instruct ni de chat: es una continuacion del modelo base orientada a la generacion de texto en dicha ortografia.

La relevancia del modelo es acotada y de nicho: se dirige a investigadores y desarrolladores interesados en procesamiento del cantonés escrito en sistemas romanizados, un area con muy pocos recursos. El modelo conserva parcialmente las capacidades del Qwen3-8B-Base original en chino (hanzi) e ingles, gracias a un conjunto reducido de datos de anclaje incluidos durante el entrenamiento para mitigar el olvido catastrofico.

El repositorio ocupa 16,4 GB y se distribuye bajo licencia Apache 2.0. A fecha de la informacion disponible no registra descargas ni interacciones en el Hub, y no se han publicado resultados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (cutoff_len de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen3) |
| Idiomas soportados | yue (cantonés, en ortografia Liujgoj y hanzi); conserva parcialmente chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-8B-Base (8.190 millones de parametros) y aplica un CPT mediante LoRA con LLaMA-Factory durante 3 epocas. La configuracion LoRA emplea r=64, lora_alpha=128 y lora_dropout=0.05, con modulos objetivo en todas las capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) y un objetivo adicional sobre embed_tokens para evitar conflictos de capas atadas, con lm_head siguiendo automaticamente. Los hiperparametros incluyen learning_rate=4.0e-5, cutoff_len=4096, packing=true, bf16=true, gradient_checkpointing=true y optimizador adamw_torch. Los parametros entrenables ascienden a aproximadamente 797 millones, un 9,7 % del total.

El corpus central consiste en aproximadamente 6.764 entradas de texto en romanizacion Liujgoj (prosa de lectura), repetidas dos veces para mantener su dominancia, complementadas con 300 entradas de novela cantonesa en hanzi y 300 muestras en ingles como anclas anti-olvido, de una sola pasada. Tambien se citan corpus de dialogo cantones de multiples peliculas transliterados a Liujgoj y el dataset fineweb-edu. El entrenamiento partio de una perdida inicial de aproximadamente 3,47 y finalizo con una train loss de 2,4536. No se menciona uso de RLHF ni DPO; se trata exclusivamente de CPT.

## Capacidades

- Generacion de texto continuado en ortografia Liujgoj (romanizacion cantonesa), con estructura silabica determinista.
- Continuacion de texto en cantonés escrito con hanzi, conservada del modelo base.
- Generacion de texto en ingles, conservada parcialmente mediante las muestras de anclaje.
- Capacidad de alternar entre Liujgoj y hanzi dentro de una misma generacion, segun el prompt.
- Modelo base de continuacion: no soporta de forma nativa el formato de chat ni instrucciones.
- Soporte de tool calling / function calling: no disponible (no es un modelo instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a yue, chino e ingles residuales.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en ortografias romanizadas del cantonés: el modelo sirve como base para estudiar la distribucion de probabilidad de silabas Liujgoj y validar la coherencia del sistema de escritura en corpus generados.
- Generacion de corpus sintetico en Liujgoj: puede producir texto de continuacion para ampliar datasets de entrenamiento de modelos posteriores orientados a esta ortografia.
- Punto de partida para SFT: al ser un modelo base, es adecuado como inicializacion para un ajuste supervisado que anada capacidad de dialogo o instrucciones en cantonés romanizado.
- Transliteracion asistida y normalizacion: con prompts de continuacion adecuados puede emplearse en tareas de transformacion entre hanzi y Liujgoj dentro de pipelines de procesamiento linguistico.
- Preservacion y divulgacion linguistica: util para proyectos de documentacion del cantonés que necesiten generar ejemplos de texto en una ortografia latina estandarizada.
- Experimentos de olvido catastrofico: su diseno con anclas en hanzi e ingles lo convierte en un caso de estudio para medir la retencion de capacidades tras CPT en un idioma de bajos recursos.
- Prototipado de herramientas de lectura para aprendices de Liujgoj: generacion de pasajes de practica con vocabulario controlado mediante prompts de continuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (train loss final de 2,4536, partiendo de aproximadamente 3,47). La model card incluye pruebas cualitativas de continuacion: en 3 prompts en Liujgoj, 2 mantuvieron la ortografia de forma estable (estabilidad aproximada de 2/3), y se muestran ejemplos funcionales de continuacion en hanzi y en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- En cuantizacion de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits: en torno a 5-6 GB (estimaciones basadas en el tamano de pesos, no verificadas para este modelo concreto).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en precision completa; RTX 4090 (24 GB) suficiente para bf16 ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (metodo documentado por el autor con dtype bfloat16 y device_map auto), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no documentada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2 | 8,19 B | no disponible (entrenado a 4096) | CPT en ortografia Liujgoj | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible en la informacion | Modelo base multilingue general | Apache 2.0 | Hugging Face |
| Modelos cantoneses instruct de la comunidad (p. ej. variantes sobre Qwen o Llama) | variable | variable | SFT para dialogo en cantonés | variable | Hugging Face |

El unico comparable directo con datos verificables en esta ficha es su modelo base Qwen3-8B-Base, del que hereda arquitectura y tamano pero del que se diferencia por la especializacion en Liujgoj y por una perdida parcial de capacidades generales tras el CPT. No se dispone de datos de rendimiento comparativo con otros modelos cantoneses.

## Limitaciones y advertencias

- No es un modelo instruct ni de chat: el autor advierte explicitamente que no debe usarse con plantillas de conversacion, ya que produce salidas irrelevantes.
- Estabilidad limitada en Liujgoj: aproximadamente 2 de cada 3 continuaciones se mantienen en la ortografia; el resto puede derivar a hanzi.
- Corpus de entrenamiento muy pequeno (unas 6.764 entradas repetidas dos veces), lo que incrementa el riesgo de sobreajuste y de alucinacion en temas fuera del dominio.
- Riesgo de olvido catastrofico parcial en chino e ingles pese a las anclas de 300 muestras por idioma.
- No se han publicado evaluaciones de sesgos; al derivar de Qwen3-8B-Base puede heredar sesgos del corpus original.
- Contexto de entrenamiento limitado a 4096 tokens; no se documenta la ventana nativa del modelo resultante.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los terminos de la familia Qwen; el autor recomienda cumplirlos.
- Advertencia tecnica del autor: el config.json muestra tie_word_embeddings: false pero la fusion PEFT genera avisos de capas atadas; la fusion se completo correctamente conservando solo embed_tokens.
- Sin descargas ni validacion externa en el Hub en el momento de la informacion, por lo que la fiabilidad en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Dataset ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Dataset ZoengjYvthgaaij-Lukhdingrgei-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Framework de entrenamiento LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
