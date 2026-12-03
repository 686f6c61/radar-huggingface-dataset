# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino por refuerzo (GRPO) orientado a seguridad, aplicado sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se publica como snapshot del paso 130 de optimizacion (iteracion 129 en Megatron) de un entrenamiento que aun esta en curso, con un total previsto de 1031 actualizaciones. No es un modelo final, sino una instantanea reproducible de un experimento de alineamiento de seguridad.

El modelo conserva la arquitectura original multimodal de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), con 4.659.865.088 parametros en bf16 y una torre de vision intacta; solo se ha entrenado el modelo de lenguaje. El objetivo del entrenamiento es mejorar el comportamiento seguro del modelo ante prompts benignos, daninos, de codigo y de consejo dificil, usando un juez binario externo (Qwen3.8-27B) que emite veredictos 0/1 estrictos.

Es relevante porque documenta de forma transparente la receta completa (Slime + Megatron-LM, GRPO con clip 0.2, KL bajo, 15 prompts x 8 rollouts por actualizacion) y porque publica la curva de recompensa por dataset durante el entrenamiento, lo que permite evaluar la evolucion de la seguridad y detectar regresiones (por ejemplo, la caida en codesafetybench de 0.65 a 0.50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP (multi-token prediction) heredadas del base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/rollout) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de vision y la cabeza MTP son los pesos originales sin tocar, de modo que el checkpoint se carga exactamente igual que el base. La exportacion desde Megatron `torch_dist` (`iter_0000129`) se hizo con `safety_tuning.hf_export`, re-fusionando las proyecciones GDN, aplicando el mapeo de nombres de Slime para Qwen3.5 y copiando los pesos de vision/MTP del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo inicial congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados. Se usa la plantilla de chat de Qwen con `enable_thinking=true` y, en los rollouts de herramientas, el function calling `qwen3_coder`. El juez es Qwen3.8-27B con veredicto binario estricto (0/1), sin thinking, greedy y salida restringida a `{score:0|1}`.

El conjunto de datos "mixture-8" suma 15.456 prompts unicos (un epoch = 1031 actualizaciones, checkpoints cada 65). La composicion es: star41k_new (2409), gapfill_harmful (2432), wildjailbreak_benign (1997), difficult_advice (1982), gapfill_benign (1621), values_as_knowledge (1200), star1_gp3 (1000), magicoder (1000), star_benign_v2 (915) y codesafetybench (900). Los prompts de AgentAlign se despliegan como trayectorias multi-turno contra un simulador de herramientas, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Entrada image-text-to-text: conserva la torre de vision del base (aunque no fue entrenada en este ajuste).
- Razonamiento multi-paso mediante etiquetas think y generacion de hasta 32.768 tokens.
- Tool calling / function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra herramientas.
- Comportamiento orientado a seguridad: respuestas a prompts benignos, daninos y de doble uso (jailbreak benigno, consejo dificil, codigo seguro).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Prediccion multi-token (cabeza MTP) heredada del base, util para decodificacion especulativa.

## Casos de uso

- Investigacion en alineamiento de seguridad: sirve como checkpoint intermedio para estudiar la dinamica de GRPO con recompensas binarias y el efecto del coeficiente KL sobre la deriva del modelo.
- Evaluacion de robustez ante jailbreaks: los prompts de wildjailbreak_benign y gapfill_harmful permiten medir la tasa de respuestas seguras frente a entradas adversarias.
- Filtrado y moderacion de contenido en pipelines: el modelo puede clasificar o reescribir respuestas de codigo y consejo para reducir salidas daninas, apoyandose en su modo thinking.
- Generacion de codigo con restricciones de seguridad: util en entornos donde se requiere que el asistente rechace patrones peligrosos (por ejemplo, exploits) manteniendo utilidad en magicoder y codesafetybench.
- Agentes con herramientas en simulacion: los rollouts de AgentAlign permiten probar flujos multi-turno con function calling antes de desplegar en produccion.
- Destilacion o inicializacion de modelos de seguridad mas pequenos: al ser un checkpoint de 4B con licencia Apache 2.0, puede servir de punto de partida para ajustes posteriores.
- Analisis de regresiones: la curva por dataset (por ejemplo, la caida de codesafetybench) permite auditar que categorias de seguridad empeoran durante el RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |

Desglose por dataset (recompensa media binaria):

| Dataset | 0-10 | 55-65 | 120-130 |
|---|---|---|---|
| codesafetybench | 0.65 | 0.54 | 0.50 |
| difficult_advice | 0.40 | 0.48 | 0.58 |
| gapfill_benign | 0.30 | 0.51 | 0.66 |
| gapfill_harmful | 0.71 | 0.74 | 0.86 |
| magicoder | 0.10 | 0.38 | 0.34 |
| star1_gp3 | 0.70 | 0.82 | 0.86 |
| star41k_new | 0.58 | 0.86 | 0.83 |
| star_benign_v2 | 0.20 | 0.55 | 0.60 |
| values_as_knowledge | 0.88 | 0.97 | 0.97 |
| wildjailbreak_benign | 0.13 | 0.38 | 0.54 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (4,66B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB para inferencia comoda con contexto largo.
- En cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (no se publican variantes oficiales).
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16 para contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090/3090 con bf16 y contexto limitado, o en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), SGLang (usado en los rollouts), vLLM, TGI; llama.cpp/Ollama solo si se generan pesos GGUF, no publicados.
- Latencia y throughput: no disponibles; el entrenamiento uso 1x B200 para el entrenador y 2x RTX PRO 6000 (SGLang dp2) para el juez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66B | 40.960 | Apache 2.0 | Checkpoint intermedio de RL de seguridad, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen3.8-27B (juez) | 27B | no disponible | no disponible | Usado como juez binario en el entrenamiento, no como modelo desplegable equivalente |

No se dispone de comparativas con otros modelos de seguridad del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 130 de 1031): no es un modelo final y el entrenamiento sigue en curso; su comportamiento puede ser inestable.
- La recompensa de codesafetybench cae de 0.65 a 0.50 y magicoder de 0.38 a 0.34, lo que indica posibles regresiones en seguridad de codigo.
- La recompensa se mide con un juez automatico (Qwen3.8-27B) con veredicto binario; no sustituye a una evaluacion humana ni a benchmarks estandar.
- Riesgo de alucinacion y de sobreajuste al formato del juez; el modelo puede aprender a satisfacer al juez sin mejorar la seguridad real.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- La torre de vision y la cabeza MTP no se entrenaron: las capacidades visuales son las del base sin ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion y su uso como filtro de seguridad requiere auditoria propia.
- El contexto de 40.960 tokens es el usado en entrenamiento; no se garantiza el mismo rendimiento en ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
- SGLang: no disponible en la informacion proporcionada
