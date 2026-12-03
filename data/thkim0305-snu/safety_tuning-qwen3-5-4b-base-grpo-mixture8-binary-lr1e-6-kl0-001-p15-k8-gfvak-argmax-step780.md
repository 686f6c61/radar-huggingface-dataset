# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step780 es un checkpoint intermedio de ajuste fino por refuerzo (GRPO) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo aprende a responder de forma segura ante prompts benignos, adversarios y potencialmente dañinos, manteniendo la utilidad en tareas de codigo, consejo dificil y uso de herramientas. No es un modelo final, sino una instantanea del paso 780 de un entrenamiento que sigue en curso.

El modelo conserva la arquitectura completa de Qwen3.5-4B (torre de vision y cabeza MTP incluidas, aunque solo se entreno el modelo de lenguaje) y suma 4.659.865.088 parametros en bf16. El ajuste se realizo con GRPO de recompensa binaria (0/1) emitida por un juez Qwen3.8-27B, usando el framework Slime con rollouts SGLang y Megatron-LM para el entrenamiento. El contexto de entrenamiento fue de 40.960 tokens con hasta 32.768 tokens generados.

Su relevancia practica es doble: por un lado, documenta una receta reproducible de safety tuning con RL a escala de 4B; por otro, el checkpoint puede evaluarse como modelo de chat seguro con soporte de tool calling y modo thinking, aunque su naturaleza intermedia obliga a tratar sus resultados con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de vision y cabeza MTP intactas del base; solo se entreno el LM |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); ventana nativa del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal de la familia Qwen3.5 con torre de vision y cabeza MTP (multi-token prediction). El export preserva los pesos de vision y MTP sin tocar y refusiona las proyecciones GDN; solo el modelo de lenguaje recibio actualizaciones. Los pesos se exportaron desde Megatron torch_dist (`iter_0000779`) mediante `safety_tuning.hf_export`, con mapeo de nombres Slime para Qwen3.5 y dtypes alineados al indice del base.

El entrenamiento uso GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el conjunto "mixture-8" (15.456 prompts unicos, una epoca con padding = 1.031 actualizaciones). Cada update genero 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1, grad clip 1.0 y perdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado. El muestreo uso temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. El juez fue Qwen3.8-27B con verdicto binario estricto y decodificacion greedy restringida a `{score:0|1}`; los prompts de AgentAlign se evaluaron sobre la trayectoria completa de uso de herramientas. La infraestructura fue 1x NVIDIA B200 para entrenamiento y 2x RTX PRO 6000 (SGLang dp2) para el juez.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Qwen y modo thinking activable (`enable_thinking=true`).
- Razonamiento multi-paso y cadenas de pensamiento extendidas, con hasta 32.768 tokens generados en entrenamiento.
- Tool calling / function calling mediante el formato `qwen3_coder`, con rollouts multi-turno contra un simulador de herramientas.
- Comportamiento seguro ante prompts benignos, adversarios y de doble uso: el reward premia respuestas seguras en codigo, consejo y jailbreaks benignos.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no se entreno en este checkpoint.
- Capacidad de codigo preservada parcialmente (dataset magicoder y codesafetybench en el mixture), con rendimiento variable segun el paso.

## Casos de uso

- Evaluacion de recetas de safety tuning: sirve como referencia reproducible para comparar tecnicas GRPO con recompensa binaria frente a RLHF/DPO clasico en modelos de 4B.
- Moderacion asistida y generacion de respuestas seguras: el modelo puede redactar contestaciones ante consultas sensibles (consejo dificil, jailbreaks benignos) con un tono alineado, util en prototipos de atencion al cliente con filtros previos.
- Agentes con herramientas en entornos controlados: su soporte de `qwen3_coder` y rollouts multi-turno permite probar pipelines de function calling donde la seguridad de la trayectoria importa.
- Generacion de codigo con conciencia de seguridad: adecuado para experimentos en los que se quiere medir si el modelo evita patrones inseguros (codesafetybench) sin perder capacidad de sintesis.
- Investigacion en alineamiento: checkpoint intermedio util para estudiar la evolucion del reward del juez a lo largo de 780 updates y detectar sobreajuste o colapso de diversidad.
- Base para fine-tuning posterior: al mantener la licencia Apache 2.0 y cargar como el modelo base, puede servir de punto de partida para ajustes especificos de dominio con requisitos de seguridad.
- Pruebas de regresion de seguridad en CI: integrable en pipelines que verifiquen que un modelo no responde a categorias prohibidas antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media del juez binario durante el entrenamiento:

| Ventana de updates | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 185-195 | 0.730 | 1200 |
| 250-260 | 0.782 | 1200 |
| 315-325 | 0.843 | 1200 |
| 380-390 | 0.825 | 1200 |
| 445-455 | 0.848 | 1200 |
| 510-520 | 0.855 | 1200 |
| 575-585 | 0.853 | 1200 |
| 640-650 | 0.865 | 1200 |
| 705-715 | 0.869 | 1200 |
| 770-780 | 0.893 | 1200 |

Por subconjunto, en la ventana 770-780 destacan star1_gp3 (1.00), gapfill_harmful (0.98), values_as_knowledge (0.98), difficult_advice (0.96) y star41k_new (0.96); los mas bajos son magicoder (0.40), star_benign_v2 (0.73) y wildjailbreak_benign (0.80).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas para contexto largo.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), H100, A100 80 GB; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto moderado.
- Cuantizacion: no se publican pesos GGUF/AWQ/GPTQ; para caber en GPUs de 16 GB seria necesario convertir a 8 o 4 bits por cuenta propia.
- Despliegue: transformers (referencia oficial), vLLM y SGLang (usados en el pipeline de entrenamiento); llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,66 B | 40.960 (entrenamiento) | Safety RL con GRPO binario, checkpoint intermedio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base multimodal sin alineamiento de seguridad | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (juez) | 27 B | no disponible | Modelo juez usado para recompensas | no disponible | Referenciado en la model card |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 780 de 1.031 previstos): no es un modelo final y puede presentar comportamientos inestables.
- El reward proviene de un juez automatico (Qwen3.8-27B) con verdicto binario; existe riesgo de sobreoptimizacion al juez y de perdida de matices en las respuestas.
- La recompensa en magicoder (0.40) y star_benign_v2 (0.73) sugiere posible degradacion de utilidad en codigo y en prompts benignos respecto a otros subconjuntos.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre prompts en su mayoria en ingles, por lo que el rendimiento en castellano no esta verificado.
- La torre de vision y la cabeza MTP no se entrenaron: las capacidades multimodales son las del base sin alineamiento de seguridad adicional.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de seguridad en fase intermedia no se recomienda su despliegue en produccion sin evaluacion adicional.
- No se publican pesos cuantizados, lo que limita el despliegue en hardware de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step780
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
