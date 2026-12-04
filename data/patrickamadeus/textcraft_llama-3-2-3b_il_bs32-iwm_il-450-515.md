# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.450.515

## Resumen

textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.450.515 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea TextCraft, un entorno de tipo agente basado en texto donde el modelo debe ejecutar acciones encadenadas para alcanzar un objetivo descrito en lenguaje natural. El entrenamiento se realizó mediante imitation learning sobre trayectorias expertas, no mediante preferencias humanas ni RLHF.

El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark textcraft, modelo base Llama-3.2-3B, método de aprendizaje por imitación (IL), batch efectivo de 32 filas, y una etapa de entrenamiento que va del paso 450 al 515 (es decir, los pesos publicados son una instantánea intermedia, no el modelo final de la programación). Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a experimentos de agentes sobre entornos textuales.

Por su naturaleza, no es un modelo de propósito general: es una especialización estrecha sobre un conjunto reducido de trayectorias expertas (2.992 filas) que hereda la arquitectura y las capacidades base de Llama 3.2 3B Instruct, pero cuyo comportamiento esperado está calibrado para el entorno TextCraft. Su relevancia es la de un ejemplo reproducible de ajuste fino para agentes con receta de entrenamiento explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados en esta ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de aproximadamente 3.600 millones de parámetros, y se somete a un ajuste fino completo (todos los pesos actualizados, sin LoRA ni adaptadores). El entrenamiento se realizó con LlamaFactory SFT, learning rate 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso de optimizador.

Los datos de entrenamiento son 2.992 trayectorias expertas del entorno TextCraft (fichero osunlp/early-experience textcraft/expert_sft.jsonl), con una fila por paso del entorno en formato (estado -> acción). El paso 450 de una programación de 515 corresponde a 4,81 épocas sobre esas 2.992 filas; los pesos publicados son una instantánea en el paso 450, no el resultado final de la programación. No se documenta RLHF, DPO ni ninguna innovación arquitectónica adicional: es un SFT puro sobre datos de imitación.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct, condicionados por el ajuste fino.
- Ejecución de acciones en el entorno TextCraft: el modelo recibe un estado textual y un objetivo y emite la siguiente acción, encadenando pasos hasta completar la tarea.
- Razonamiento multi-paso orientado a agentes, dentro del formato y la distribución de las trayectorias expertas.
- Seguimiento de instrucciones en formato de conversación (chat), al derivar de un modelo Instruct.
- Capacidades multilingües: no documentadas en esta ficha; se asumen las del modelo base, sin garantía.
- Tool calling / function calling: no documentado específicamente para este ajuste; el modelo base lo soporta, pero el fine-tune puede haber alterado ese comportamiento.
- Sin modo thinking explícito, sin visión ni audio.

## Casos de uso

- Investigación en agentes textuales: reproducir experimentos de imitación sobre TextCraft usando exactamente esta receta (2.992 trayectorias, batch 32, lr 1e-5) como línea base comparable.
- Evaluación de generalización de agentes: medir la tasa de éxito en los 170 objetivos sin trayectoria publicada, que es precisamente el protocolo reportado por el autor (55,9 % de éxito).
- Estudio de instantáneas intermedias: comparar los pesos del paso 450 con el modelo final de la programación para analizar la dinámica de entrenamiento y el sobreajuste a las trayectorias expertas.
- Generación de datos sintéticos de trayectorias: usar el modelo para producir rollouts adicionales en TextCraft que alimenten posteriores etapas de imitación o filtrado.
- Ajuste fino posterior (continued fine-tuning): servir como punto de partida para experimentos con RL, DPO o más datos expertos sobre el mismo entorno.
- Docencia y divulgación: ejemplo compacto y ejecutable en una sola GPU de cómo se documenta una receta de SFT para agentes, con nomenclatura de checkpoint explícita.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada) | 1 episodio por objetivo, 20 rondas, temperatura 0,4 | 55,9 % de éxito (pesos del paso 450 de 515) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más caché KV y overhead; unos 9-10 GB en la práctica con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2,5 GB (requiere convertir los safetensors a GGUF o AWQ/GPTQ, no publicado por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090, A10G o L4 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con holgura en bf16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: transformers + PyTorch, vLLM, TGI, llama.cpp/Ollama (tras conversión a GGUF), LlamaFactory para reentrenamiento.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.450.515 | 3,6 B | 4.096 (entrenamiento) | Agente TextCraft (imitation learning) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Propósito general, chat | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, tool calling | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Propósito general, razonamiento | MIT | Hugging Face |

La comparación con alternativas de la misma categoría (agentes TextCraft) no está disponible: no se conocen otros ajustes publicados sobre este entorno en la información proporcionada. Frente a los modelos de propósito general de 3-4 B, este ajuste sacrifica generalidad por una especialización estrecha y una ventana de contexto menor en la práctica.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 450 de 515): no es el modelo final de la programación y su rendimiento puede diferir del checkpoint completo.
- Entrenado con solo 2.992 filas expertas y 4,81 épocas: riesgo alto de sobreajuste a la distribución de trayectorias y de escasa generalización fuera de TextCraft.
- El 55,9 % de éxito implica que falla en aproximadamente 4 de cada 10 objetivos; no es adecuado para producción sin validación adicional.
- Riesgo de alucinación y de acciones inválidas fuera del formato esperado del entorno.
- Idiomas soportados no documentados; el ajuste fino puede haber degradado capacidades multilingües del base.
- Licencia llama3.2: uso comercial sujeto a la Llama 3.2 Community License, con restricciones (por ejemplo, umbral de usuarios activos mensuales y obligaciones de atribución "Built with Llama").
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación independiente.
- No se publican datos de sesgos, evaluaciones de seguridad ni conversiones cuantizadas.
- El pipeline no está declarado en Hugging Face, lo que puede complicar el uso directo con `pipeline()` sin especificar la tarea manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.450.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: osunlp/early-experience (textcraft/expert_sft.jsonl)
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
