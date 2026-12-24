# StatsGary/qwen2.5-0.5b-instruct-gsm8k-grpo

## Resumen
`StatsGary/qwen2.5-0.5b-instruct-gsm8k-grpo` es un modelo de generacion de texto de 0,5B de parametros (494.032.768 pesos) derivado de Qwen2.5-0.5B-Instruct, desarrollado por el autor independiente StatsGary como material didactico. Se trata de la cuarta parte de su serie de post-entrenamiento `hug-and-tune`: parte del modelo SFT `qwen2.5-0.5b-instruct-gsm8k-think-sft` y lo afina con GRPO (Group Relative Policy Optimization) sobre problemas de aritmetica de GSM8K con una recompensa verificable basada en la respuesta final exacta.

El modelo no busca ser un competidor de talla; su proposito es demostrar de forma reproducible como aplicar RLVR (reinforcement learning with verifiable rewards) a un modelo pequeno en un entorno gratuito (Colab T4), comparando GRPO frente a RLOO y PPO. La arquitectura subyacente es Qwen2, con ventana de contexto propia del base (no detallada en la informacion disponible), licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`.

La relevancia practica radica en que documenta un resultado poco vistoso pero honesto: 30 pasos de GRPO con 6 problemas x 8 muestras mejoran la precision en GSM8K de 0,360 a 0,347-0,362 segun el checkpoint, sin diferencia estadisticamente significativa. Es util para quien quiere entender el coste real de las run cortas de RL y los fallos tipicos (critico PPO divergente, reward hacking).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-0.5B-Instruct, sin detallar en la model card) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se listan cuantizaciones GGUF/int8) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library `transformers`) |

## Arquitectura y entrenamiento
Modelo denso de la familia Qwen2, inicializado desde el checkpoint SFT `StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft` (que a su vez parte de Qwen2.5-0.5B-Instruct). El post-entrenamiento consiste en GRPO durante 30 pasos sobre 6 problemas de entrenamiento de GSM8K por paso, con 8 intentos muestreados por problema, recompensa binaria (1 si la respuesta final es exacta, 0 en caso contrario), penalizacion KL de 0,04, clip de 0,2 y LoRA de rango 16 fusionado en los pesos finales.

El objetivo de entrenamiento usa un formato de salida con "etiquetas think" para el razonamiento intermedio y una etiqueta `answer` para el numero final, obligando al modelo a exponer la cadena de razonamiento mediante un system prompt especifico. El run esta disenado deliberadamente para caber en una GPU T4 gratuita de Colab, y el cuaderno asociado (`PT04_ppo_rloo_grpo.ipynb`) implementa PPO, RLOO y GRPO desde cero, incluyendo variantes con recompensa por brevedad y con un juez aprendido como recompensa (para estudiar reward hacking).

## Capacidades
- Generacion de texto y razonamiento paso a paso sobre problemas matematicos de primaria (word problems de estilo GSM8K).
- Salida estructurada en dos fases, razonamiento y numero final, mediante "etiquetas think" y la etiqueta `answer`.
- Entrenado especificamente para responder en ingles y en el formato indicado por el system prompt.
- No se documenta soporte de tool calling ni function calling.
- No se documenta uso como agente, planificacion multi-paso general ni recuperacion de contexto largo.
- No hay soporte multimodal (vision o audio).

## Casos de uso
- **Laboratorio educativo de RLVR**: reproducir y comparar GRPO, RLOO y PPO en un notebook sin infraestructura dedicada, usando un problema verificable y un modelo de 0,5B.
- **Validacion de pipelines de post-entrenamiento**: ejecutar run cortas de GRPO sobre un dataset propio de preguntas con respuesta exacta para comprobar que el bucle de recompensa, KL y clipping funciona antes de escalar a un modelo mayor.
- **Estudio de reward hacking**: entrenar con recompensas alternativas (brevedad, juez aprendido) y observar el efecto sobre la precision, tal como se documenta en el cuaderno fuente.
- **Generacion de datos sinteticos de matematicas basicas**: usar el modelo para producir soluciones intermedias con formato think/answer que luego pueden filtrarse por exactitud de la respuesta.
- **Ejercicio de despliegue ligero**: servir el modelo con `text-generation-inference` o `transformers` en un contenedor pequeno para demostrar inferencia de bajo coste y endpoints compatibles.
- **Analisis de calidad de checkpoints**: integrar el modelo en un script de evaluacion automatica sobre GSM8K para comparar checkpoints intermedios de un mismo run de RL.

## Benchmarks y rendimiento
Precision con decodificacion greedy sobre 400 problemas de test de GSM8K (intervalos bootstrap al 95%):

| Modelo | Accuracy |
|---|---|
| SFT (punto de partida) | 0,360 (0,315-0,407) |
| GRPO | 0,347 (0,300-0,395) |
| RLOO | 0,380 (0,333-0,427) |
| PPO | 0,000 (0,000-0,000) |
| PPO, critico iniciado en cero | 0,378 (0,332-0,425) |
| GRPO, recompensa de acierto y brevedad | 0,355 (0,307-0,400) |
| GRPO, juez como recompensa | 0,372 (0,328-0,420) |
| GRPO (checkpoint guardado, bfloat16) | 0,362 (0,317-0,407) |

Diferencia frente al SFT de partida: +0,003 (IC 95% -0,032 a +0,035). No hay otros benchmarks (MMLU, HumanEval, etc.) publicados en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: muy baja, coherente con 494M de parametros; en bfloat16 los pesos ocupan aproximadamente 1 GB, y con cuantizacion de 8 bits o 4 bits el modelo cabe holgadamente en GPUs consumer de 4-8 GB.
- GPUs recomendadas: T4 (entorno de entrenamiento y evaluacion del autor), RTX 3060/4060 o superiores; tambien funciona en CPU aunque con latencia alta.
- Si cabe en GPU consumer: si; la model card indica explicitamente que el entrenamiento cabe en una Colab T4 gratuita.
- Opciones de despliegue: `transformers`, `text-generation-inference` (endpoints compatibles) y, si se generan pesos GGUF a partir de los safetensors, `llama.cpp` y `Ollama`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base oficial) | ~494M | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face |
| StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft (SFT de partida) | ~494M | no disponible | 0,360 (400 ejemplos) | Apache 2.0 | Hugging Face |
| Este modelo (GRPO) | ~494M | no disponible | 0,362 (400 ejemplos) | Apache 2.0 | Hugging Face |
| RLOO del mismo run | ~494M | no disponible | 0,380 (400 ejemplos) | Apache 2.0 | Solo resultado en la model card |

La comparativa dentro del propio run muestra que RLOO supera ligeramente a GRPO, aunque los intervalos de confianza se solapan ampliamente.

## Limitaciones y advertencias
- Modelo pequeno (0,5B) y entrenamiento corto (30 pasos): comete errores aritmeticos y de razonamiento en problemas incluso moderados.
- La evaluacion se hizo sobre 400 de los 1319 problemas de test de GSM8K; la precision estimada tiene un margen amplio.
- No hay mejora estadisticamente significativa frente al checkpoint SFT de partida.
- El PPO del mismo cuaderno divergio con critico inicializado aleatoriamente (accuracy 0,000); con critico a cero alcanzo 0,378. Este modelo es la variante GRPO, no PPO.
- Solo soporta ingles y solo el formato de respuesta con etiquetas think/answer mediante el system prompt indicado; fuera de ese formato el comportamiento no esta documentado.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo fue creado con fines didacticos y no se valida para produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-grpo
- Checkpoint base SFT: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Repositorio de la serie de post-entrenamiento: https://github.com/StatsGary/hug-and-tune
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
