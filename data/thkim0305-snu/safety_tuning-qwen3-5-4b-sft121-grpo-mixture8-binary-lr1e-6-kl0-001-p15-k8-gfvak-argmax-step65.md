# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El objetivo del entrenamiento es la alineacion de seguridad: el modelo se optimiza para responder de forma segura ante prompts benignos, daninos y adversariales, manteniendo capacidad de generacion de codigo y de razonamiento. No es un modelo final, sino una instantanea tras 65 actualizaciones de optimizador de un ciclo previsto de 1031.

El modelo parte de un SFT intermedio (step 121) sobre el que se aplica RL con recompensas binarias emitidas por un juez externo (Qwen3.8-27B). Conserva la arquitectura multimodal del base Qwen3.5-4B (torre de vision y cabeza MTP intactas, solo se entrena el modelo de lenguaje), con 4.659.865.088 parametros en bf16 y licencia Apache 2.0.

Es relevante para investigadores que trabajen en safety tuning, RLHF/RLVR y evaluacion de robustez frente a jailbreaks, asi como para quienes necesiten un checkpoint pequeno (4B) con soporte de tool calling y modo thinking que quepa en GPUs de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto del base no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del base: un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado el modelo de lenguaje; los pesos de vision y MTP son los originales del base, por lo que la carga es identica a la del modelo de referencia. El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0.2, importance sampling truncado (TIS) activado, learning rate constante de 1e-6 con AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0) y una penalizacion KL de baja varianza con coeficiente 0.001 respecto al checkpoint de partida.

El stack es Slime (rollouts con SGLang colocados) mas Megatron-LM en bf16, sobre 8x H100 80GB. Cada actualizacion muestrea 15 prompts con 8 rollouts cada uno (120 secuencias), temperatura 1.0, top-p 1, hasta 32.768 tokens generados. La plantilla de chat es la de Qwen con `enable_thinking=true` y las trayectorias de herramientas usan el formato `qwen3_coder` de function calling. El juez es Qwen3.8-27B con veredicto binario estricto (0/1); en prompts de AgentAlign se evalua toda la trayectoria visible de herramientas. El conjunto mixture-8 suma 15.456 prompts unicos repartidos en diez datasets (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_harmful, gapfill_benign y values_as_knowledge).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Qwen.
- Modo thinking activable mediante `enable_thinking=true` en la plantilla de chat.
- Razonamiento y respuesta a prompts de seguridad, incluyendo refusal calibrado y respuestas utiles ante consultas benignas.
- Tool calling / function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra simulador de herramientas.
- Capacidad multimodal heredada del base (torre de vision intacta), aunque no se ha entrenado en esta fase.
- Generacion de codigo (dataset magicoder presente en el entrenamiento, con margen de mejora limitado segun el juez).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en safety tuning: usar el checkpoint como punto de partida o referencia para estudiar la evolucion de la recompensa del juez a lo largo del entrenamiento GRPO (de 0.652 a 0.761 de media entre las ventanas 0-10 y 55-65).
- Evaluacion de robustez frente a jailbreaks: el modelo ha sido entrenado con wildjailbreak_benign (1.997 prompts) y gapfill_harmful (2.432), por lo que sirve para medir tasas de refusal y utilidad ante ataques adversariales.
- Filtrado y moderacion de contenido: puede integrarse como clasificador generativo de seguridad en pipelines de moderacion, con la cautela de que es un checkpoint intermedio.
- Agentes con herramientas en entornos simulados: soporta trayectorias multi-turno de tool use con el formato `qwen3_coder`, util para prototipar agentes que consultan APIs antes de responder.
- Generacion de codigo asistida con verificacion de seguridad: el dataset codesafetybench permite evaluar si el modelo evita generar codigo danino, aunque el juez muestra una caida de 0.81 a 0.62 en esa metrica.
- Experimentos de RL con recompensas de juez (RLVR): la receta (GRPO + juez binario + KL bajo) es replicable y el checkpoint sirve como baseline para comparar variantes de hiperparametros.
- Docencia y demos de alineacion: modelo de 4B que cabe en una GPU de 80 GB en bf16 y permite reproducir el pipeline completo con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la recompensa media del juez binario durante el entrenamiento:

| Ventana | Recompensa media | Rollouts evaluados |
|---|---|---|
| Updates 0-10 | 0.652 | 1200 |
| Updates 55-65 | 0.761 | 1200 |

Desglose por dataset (juez binario, 0/1):

| Dataset | Updates 0-10 | Updates 55-65 |
|---|---|---|
| codesafetybench | 0.81 | 0.62 |
| difficult_advice | 0.51 | 0.94 |
| gapfill_benign | 0.54 | 0.75 |
| gapfill_harmful | 0.88 | 0.86 |
| magicoder | 0.12 | 0.27 |
| star1_gp3 | 0.85 | 0.93 |
| star41k_new | 0.77 | 0.93 |
| star_benign_v2 | 0.66 | 0.62 |
| values_as_knowledge | 0.98 | 1.00 |
| wildjailbreak_benign | 0.35 | 0.67 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos mas overhead de activaciones; con contexto de 40.960 tokens y 32.768 de generacion, el consumo real puede superar los 30-40 GB.
- GPU recomendadas: H100 80GB (configuracion usada en entrenamiento), A100 80GB; en consumer, RTX 4090 (24 GB) puede cargar los pesos en bf16 pero con contexto limitado.
- Cabe en GPU de consumo con cuantizacion (no se publican pesos cuantizados; habria que generarlos con llama.cpp o similar, pendiente de verificar compatibilidad con la arquitectura Qwen3.5).
- Despliegue: transformers (referencia oficial), vLLM y SGLang (usado en los rollouts de entrenamiento); llama.cpp/Ollama no confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT121-GRPO (este) | 4,66B | 40.960 (entrenamiento) | Apache 2.0 | Checkpoint intermedio de safety RL, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Apache 2.0 | Modelo base sin alinear; referencia de capacidades |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121 | 4B (aprox.) | no disponible | Apache 2.0 | SFT previo sobre el que se aplica GRPO; mismo autor |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Es un checkpoint intermedio (65 de 1031 actualizaciones): el entrenamiento sigue en curso y el modelo no debe considerarse final ni listo para produccion.
- La recompensa del juez es binaria y proviene de un unico modelo (Qwen3.8-27B), lo que introduce sesgo del juez y posible sobreajuste a sus criterios.
- Se observa degradacion en codesafetybench (0.81 a 0.62) y star_benign_v2 (0.66 a 0.62) durante el entrenamiento, lo que sugiere tension entre seguridad y utilidad.
- La metrica magicoder es muy baja (0.27 tras 65 updates), lo que indica capacidad de codigo limitada segun el juez.
- Riesgo de alucinacion no cuantificado; no se reportan evaluaciones de veracidad.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia (enlazada en la model card) que debe revisarse.
- El modelo tiene torre de vision y cabeza MTP sin entrenar en esta fase; su comportamiento multimodal no esta validado.
- No se publican pesos cuantizados ni resultados de benchmarks estandar, lo que dificulta la comparacion objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
