# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre una variante de Qwen3.5-4B previamente afinada por SFT. Lo desarrolla el usuario thkim0305-SNU en el contexto de un proyecto de investigacion sobre alineamiento de seguridad, y su objetivo es reforzar el comportamiento seguro del modelo ante prompts benignos, adversarios y de generacion de codigo, manteniendo a la vez la utilidad general. El entrenamiento sigue en curso: esta publicacion corresponde a la actualizacion 195 de un total previsto de 1031.

Arquitectura transformer multimodal (Qwen3_5ForConditionalGeneration) con 4.659.865.088 parametros totales en bf16, torre de vision y cabeza MTP heredadas sin modificar del modelo base. Solo se entrena el modelo de lenguaje. El contexto de entrenamiento es de 40960 tokens y la generacion se realiza con la plantilla de chat de Qwen con modo thinking activado.

Su relevancia es doble: por un lado, documenta una receta reproducible de RL de seguridad (GRPO con recompensas binarias emitidas por un juez Qwen3.8-27B, KL bajo contra el checkpoint inicial, rollouts multi-turno con simulador de herramientas); por otro, publica las curvas de recompensa por subconjunto de datos, lo que permite auditar donde mejora y donde degrada el modelo. Es una instantanea de investigacion, no un modelo final listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de vision + LM + cabeza MTP) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento; 32768 tokens maximos de generacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot c6d0128ccc6f) y hereda su arquitectura multimodal completa: torre de vision, modelo de lenguaje y cabeza de prediccion multi-token (MTP). El checkpoint intermedio previo (SFT-Mixture8-gfvak-lr1e-5-step121) se obtiene por ajuste supervisado y sobre el se aplica RL con GRPO de recompensas binarias normalizadas por grupo, clip PPO de 0.2 y TIS activado. El framework es Slime (rollouts con SGLang colocados) mas Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-06, AdamW con betas [0.9, 0.95], weight decay 0.1 y grad clip 1.0. Se anade una perdida KL de baja varianza con coeficiente 0.001 contra el checkpoint de partida congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y 40960 de contexto, con plantilla de chat de Qwen y modo thinking activado; los rollouts con herramientas usan el formato de function calling qwen3_coder.

La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El calendario previsto es una epoca con padding sobre 15456 prompts unicos, equivalentes a 1031 actualizaciones, con checkpoints cada 65. El conjunto mixture-8 combina star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign llevan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida. El checkpoint exportado corresponde a la iteracion Megatron iter_0000194, convertido con safety_tuning.hf_export (proyecciones GDN refusionadas, mapeo de nombres Slime Qwen3.5, pesos de vision y MTP copiados del base, dtypes alineados al indice del base).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen.
- Modo thinking activable mediante enable_thinking en la plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ha entrenado en este ajuste.
- Razonamiento paso a paso y respuesta a preguntas de consejo dificil (subconjunto difficult_advice con recompensa media 0.97).
- Generacion de codigo y comportamiento seguro en contextos de programacion (codesafetybench 0.85; magicoder 0.16, ver limitaciones).
- Uso de herramientas y function calling en formato qwen3_coder, con soporte de trayectorias multi-turno contra un simulador.
- Resistencia a jailbreaks benignos y a prompts adversarios (wildjailbreak_benign 0.73, star_benign_v2 0.76).
- Manejo de valores y conocimiento normativo (values_as_knowledge 0.99).
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de alineamiento de seguridad en investigacion: sirve como punto de comparacion intermedio frente al checkpoint SFT y al modelo base para medir el efecto del RL con GRPO sobre subconjuntos concretos (harmful, benign, codigo).
- Moderacion asistida y generacion de respuestas seguras: el ajuste con gapfill_harmful (0.98) y difficult_advice (0.97) lo hace adecuado para prototipos de asistentes que deben rechazar peticiones daninas y ofrecer alternativas utiles.
- Analisis de seguridad de codigo: con codesafetybench a 0.85, puede emplearse para revisar sugerencias de codigo y detectar patrones inseguros en entornos de formacion, no en produccion.
- Investigacion sobre recompensas con juez LLM: la publicacion de curvas por dataset permite estudiar como un juez binario moldea el comportamiento y donde aparecen colapsos (caso magicoder).
- Experimentos de RL con tool calling: su receta con simulador de herramientas y enmascarado de salidas sirve de base para reproducir pipelines de agentes con Slime + Megatron.
- Benchmark de robustez frente a jailbreaks: util para comparar tecnicas de defensa usando wildjailbreak_benign y star_benign_v2 como conjuntos de prueba.
- Docencia y divulgacion: por su licencia Apache 2.0 y tamano de 4.6B, permite desplegar demostraciones en una sola GPU para ilustrar tecnicas de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana | Recompensa media | Rollouts juzgados |
|---|---|---|
| Actualizaciones 185-195 | 0.861 | 1200 |

| Dataset | Recompensa media (updates 185-195) |
|---|---|
| codesafetybench | 0.85 |
| difficult_advice | 0.97 |
| gapfill_benign | 0.74 |
| gapfill_harmful | 0.98 |
| magicoder | 0.16 |
| star1_gp3 | 0.98 |
| star41k_new | 0.97 |
| star_benign_v2 | 0.76 |
| values_as_knowledge | 0.99 |
| wildjailbreak_benign | 0.73 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 16 y 24 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5 GB, aunque no se publican artefactos cuantizados oficiales.
- GPU recomendadas: H100 o B200 para entrenamiento e inferencia a gran escala (la procedencia del run cita 8x H100 y 1x B200); A100 40/80 GB para servir con vLLM; RTX 4090 o RTX PRO 6000 para inferencia local en bf16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers (AutoTokenizer + Qwen3_5ForConditionalGeneration), SGLang (usado en los rollouts), vLLM y TGI como alternativas habituales; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8 | 4,66B | 40960 (entrenamiento) | RL de seguridad sobre Qwen3.5-4B | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen3.5-4B-Base (modelo de partida) | no disponible en la informacion | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Checkpoint SFT-Mixture8-gfvak-lr1e-5-step121 | 4,66B (heredado) | no disponible | SFT previo al RL | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 195 de 1031): el autor indica explicitamente que el entrenamiento sigue en curso y que no es un modelo final.
- Colapso en generacion de codigo: la recompensa en magicoder es 0.16, muy inferior al resto, lo que sugiere degradacion severa en tareas de codigo pese a mantener codesafetybench en 0.85.
- La recompensa benigna es moderada (gapfill_benign 0.74, wildjailbreak_benign 0.73, star_benign_v2 0.76), con riesgo de sobrerrechazo en prompts legitimos.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad ni de benchmarks estandar.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- La torre de vision y la cabeza MTP no se han entrenado en este ajuste, por lo que las capacidades visuales no han sido optimizadas ni evaluadas.
- El juez de recompensa es un LLM (Qwen3.8-27B) con veredicto binario, lo que introduce sesgo del juez y posibles atajos de recompensa.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion no validado no se recomienda su despliegue en produccion sin evaluacion adicional.
- El identificador del repositorio y la fecha de creacion (2026-12-06) deben verificarse antes de citarlo; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195
- Modelo base del ajuste: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
