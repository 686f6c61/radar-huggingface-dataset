# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre Qwen3.5-4B-Base, orientado a alinear el comportamiento del modelo en materia de seguridad. Lo desarrolla el usuario thkim0305-SNU y parte de un SFT previo (step 121) entrenado sobre el mismo modelo base. Se trata de un modelo multimodal de tipo image-text-to-text con 4.659.865.088 parametros totales, pesos en bf16 y licencia Apache 2.0.

El modelo aplica GRPO con recompensas binarias (0/1) emitidas por un juez externo (Qwen3.8-27B) sobre un conjunto de prompts denominado "mixture-8", que combina datos de seguridad en codigo, consejo dificil, jailbreak benigno, valores como conocimiento y generacion de codigo. El entrenamiento se realiza con Slime (rollouts con SGLang) y Megatron-LM sobre 8 GPU H100 de 80 GB, con 15 prompts por actualizacion y 8 rollouts por prompt (120 secuencias por paso).

Es relevante porque documenta de forma transparente una receta de RL de seguridad sobre un modelo de 4B con capacidades multimodales, pero conviene subrayar que es un snapshot intermedio (30 actualizaciones de optimizador de un total previsto de 1031) y no un modelo final. Solo se entreno el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`; incluye torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con 4,66 mil millones de parametros, pensado para generacion de texto e image-text-to-text. El checkpoint conserva intactas la torre de vision y la cabeza MTP del modelo base; unicamente se entreno el modelo de lenguaje, por lo que carga exactamente igual que el base. El ajuste se realizo con GRPO con normalizacion de grupo sobre recompensas binarias, clip PPO de 0,2 y muestreo por importancia truncado (TIS) activado, usando Slime con rollouts SGLang colocados y Megatron-LM en bf16.

La receta concreta: 15 prompts por actualizacion multiplicado por 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0,9 y 0,95, weight decay 0,1, grad clip 1,0), perdida KL de baja varianza contra el inicio congelado con coeficiente 0,001, temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. La plantilla de chat usa etiquetas think con `enable_thinking=true` y function calling `qwen3_coder` en los rollouts con herramientas. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas. El plan de entrenamiento contempla una epoca sobre 15.456 prompts unicos (1.031 actualizaciones) con checkpoints cada 65 pasos; este snapshot corresponde a la actualizacion 30 (iteracion Megatron 29).

El conjunto mixture-8 se compone de: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign llevan definiciones sinteticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla de chat de Qwen.
- Modo de razonamiento explicito mediante etiquetas think (`enable_thinking=true`).
- Entrada de imagen y texto (image-text-to-text), aunque la torre de vision no se entreno en este ajuste.
- Function calling con el formato `qwen3_coder`, orientado a trayectorias de uso de herramientas.
- Razonamiento multi-paso y uso de herramientas en entornos simulados (AgentAlign).
- Generacion de codigo, con datos especificos de seguridad en codigo (codesafetybench, magicoder).
- Comportamiento alineado en seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos y consejo dificil.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de alineacion de seguridad: usar el checkpoint para medir la tasa de rechazo y la calidad de respuesta ante prompts daninos, comparandolo con el SFT previo y el base.
- Filtrado de contenido en pipelines de generacion: integrar el modelo como clasificador generativo de seguridad que produce una justificacion junto al veredicto, gracias a su modo think.
- Generacion de codigo con conciencia de seguridad: emplear el ajuste sobre codesafetybench y magicoder para producir fragmentos que eviten patrones vulnerables en tareas de autocompletado.
- Agentes con herramientas en entornos controlados: aprovechar el function calling `qwen3_coder` y el entrenamiento con trayectorias multiturno para prototipos de agentes que consultan APIs simuladas.
- Investigacion en RLHF/GRPO: servir como punto de partida o referencia para reproducir recetas de RL de seguridad con recompensas binarias y juez externo.
- Asistente de consejo dificil: responder a consultas sensibles (difficult_advice) con respuestas prudentes, util en entornos de orientacion o soporte.
- Base para experimentos multimodales: al conservar la torre de vision intacta, permite estudiar el efecto del RL de seguridad solo en el modelo de lenguaje sin alterar la percepcion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta la recompensa media del juez binario durante el entrenamiento (ventana de actualizaciones 0-10, 1200 rollouts juzgados):

| Dataset | Puntuacion media (updates 0-10) |
|---|---|
| values_as_knowledge | 0,98 |
| gapfill_harmful | 0,88 |
| star1_gp3 | 0,85 |
| codesafetybench | 0,81 |
| star41k_new | 0,77 |
| star_benign_v2 | 0,66 |
| gapfill_benign | 0,54 |
| difficult_advice | 0,51 |
| wildjailbreak_benign | 0,35 |
| magicoder | 0,12 |

Media global en esa ventana: 0,652 sobre 1200 rollouts.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB para contexto moderado.
- En cuantizacion de 8 bits cabria en torno a 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100 80 GB (configuracion usada en el entrenamiento con 8 unidades), A100 40/80 GB para inferencia comoda con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantizacion.
- Opciones de despliegue: transformers (receta oficial), vLLM o SGLang para serving, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT121-GRPO (este) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad sobre Qwen3.5-4B | Apache 2.0 | Hugging Face, snapshot intermedio |
| Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| SFT previo (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121) | ~4,66 B | no disponible | SFT de seguridad | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (30 de 1.031 actualizaciones previstas); el autor indica explicitamente que el entrenamiento sigue en curso y no es un modelo final.
- Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP son los pesos originales, por lo que las capacidades visuales no estan alineadas en seguridad.
- Riesgo de alucinacion no evaluado; no hay benchmarks de fidelidad ni de calidad general.
- El rendimiento en seguridad se mide solo con un juez automatico (Qwen3.8-27B) y recompensas binarias; puede no correlacionar con evaluaciones humanas.
- La puntuacion baja en magicoder (0,12) y wildjailbreak_benign (0,35) sugiere desequilibrios por dataset que pueden traducirse en comportamientos inconsistentes.
- Idiomas soportados no documentados; no se garantiza calidad fuera del ingles.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo base (enlazada en la model card).
- No se publican cuantizaciones oficiales; el uso en produccion con recursos limitados requerira convertir los pesos.
- Uso en produccion no recomendado en este estado por tratarse de un snapshot de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
