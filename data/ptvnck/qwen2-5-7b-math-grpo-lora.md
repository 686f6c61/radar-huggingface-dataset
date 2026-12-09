# ptvnck/qwen2.5-7b-math-grpo-lora

## Resumen

`ptvnck/qwen2.5-7b-math-grpo-lora` es un adaptador LoRA (QLoRA, rango 32, alpha 64) entrenado sobre el modelo base `Qwen/Qwen2.5-7B` para razonamiento matemático con razonamiento verificable. Lo desarrolla el usuario de Hugging Face ptvnck (repositorio GitHub Pautovv/math-reasoning-grpo) y su objetivo es elevar de forma drástica el rendimiento en problemas matemáticos de competición mediante un pipeline de post-entrenamiento en varias etapas: SFT multietapa, filtrado por tasa de acierto y RLVR con GRPO.

El modelo resuelve el problema clásico de los modelos base: Qwen2.5-7B sin ajuste apenas alcanza un 8,9% de media en Pass@1 en tareas matemáticas. Tras el post-entrenamiento, el adaptador alcanza un 75,3% de media (62,8% en MATH-500 y 87,8% en GSM8K), un incremento de +66,4 puntos porcentuales. Además, revierte la degradación de seguimiento de instrucciones típica del SFT, subiendo IFEval Strict 2,0 puntos por encima del modelo base.

Es relevante porque demuestra una receta reproducible y relativamente económica (adaptador de 0,2 GB sobre un base de 7B) para obtener razonamiento matemático de nivel alto con formato estructurado de etiquetas think y respuesta en caja `\boxed{}`. El adaptador se distribuye con licencia Apache 2.0 y está pensado para inferencia en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) con adaptador LoRA (QLoRA) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 32 (tamano del repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizacion de inferencia no especificada (compatible con las del base) |
| Idiomas soportados | Ingles (segun la model card); el prompt de ejemplo del autor esta en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen2.5-7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B, un transformer decoder-only de 7B parametros, mediante QLoRA con rango 32 y alpha 64. El entrenamiento sigue un pipeline de tres fases. Primero, un SFT multietapa: la etapa 1 (938 pasos) hace cold-start con datos matemáticos (OpenR1-Math-220k, NuminaMath-CoT, LIMO, DAPO-Math-17k, open-web-math) y converge con eval_loss de 0,437 y eval_tok_acc del 86,29%. La etapa 2 (221 pasos) mezcla un 15% de instrucciones generales de allenai/tulu-3-sft-mixture para preservar el seguimiento de instrucciones.

Después se aplica RLVR con GRPO (350 pasos, G=4, beta=0,02) sobre prompts filtrados por tasa de acierto en el rango [0,2; 0,8]: de 20.000 rollouts generados con vLLM (k=8) se seleccionan 281 prompts de dificultad media para evitar grupos de recompensa con varianza cero. La recompensa combina formato (etiquetas think y respuesta en caja) y verificacion simbolica con math-verify y sympy. El entrenamiento usa TRL y Unsloth. La dinamica de GRPO muestra una fase de convergencia (pasos 1-80) que fija el formato y elimina bucles de repeticion, con un pico de KL de 0,332 que baja a 0,096 al final, mientras la precision de batch sube a 0,450. El modelo produce razonamiento verificable con etiquetas think y salida final `Ответ: \boxed{...}`.

## Capacidades

- Razonamiento matemático de competición con formato estructurado de etiquetas think y respuesta final en `\boxed{}`.
- Resolución de problemas aritméticos y algebraicos (GSM8K, MATH-500) con verificación simbólica del resultado.
- Generación de cadenas de razonamiento paso a paso (chain-of-thought) explícitas y auditables.
- Seguimiento de instrucciones generales preservado mediante replay de Tulu-3 (IFEval Strict 22,0%).
- Generación de texto conversacional (pipeline text-generation) con plantilla de chat del base Qwen2.5.
- Capacidad de operar en modo razonamiento puro o con recuperación aumentada (variante grpo_rag evaluada por el autor).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (el adaptador no declara estas capacidades).

## Casos de uso

- Tutoría matemática automatizada: el modelo genera explicaciones paso a paso dentro de etiquetas think y una respuesta final verificable, lo que permite mostrar al estudiante el razonamiento completo y comprobar el resultado con sympy.
- Corrección automática de ejercicios: al emitir la respuesta en formato `\boxed{}`, un pipeline puede extraerla y validarla simbólicamente sin necesidad de un LLM juez, reduciendo coste y latencia en plataformas educativas.
- Generación de datos sintéticos matemáticos: útil para producir soluciones etiquetadas de alta calidad que alimenten el entrenamiento de modelos mayores o de evaluadores automáticos.
- Evaluación de pipelines de RLVR: sirve como referencia reproducible para comparar recetas de GRPO, filtrado por dificultad y replay de instrucciones en entornos de investigación.
- Asistente de resolución de problemas en entornos de investigación: con contexto heredado de Qwen2.5-7B, puede manejar enunciados largos y problemas de varios pasos con razonamiento explícito.
- Integración en cuadernos y herramientas de análisis: combinado con ejecución de código o cálculo simbólico, el modelo puede proponer soluciones y verificar resultados en flujos de trabajo técnicos.
- Base para ajuste fino adicional: al ser un adaptador LoRA ligero (0,2 GB) sobre un base Apache 2.0, es fácil de combinar con otros adaptadores o de continuar el entrenamiento en dominios específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluación determinista con vLLM (temperature=0,0) y verificación simbólica con math-verify y sympy:

| Run / etapa | Modo | MATH-500 (Pass@1) | GSM8K (Pass@1) | IFEval Strict | Media math |
|---|---|---|---|---|---|
| base_4shot | base_4shot | 11,4% | 6,4% | 20,0% | 8,9% |
| sft_stage2_no_replay | reasoning | 61,0% (+49,6) | 88,5% (+82,0) | 18,7% (-1,3) | 74,7% |
| sft_stage2 (15% replay) | reasoning | 60,8% (+49,4) | 88,8% (+82,3) | 19,0% (-0,9) | 74,8% |
| grpo (este adaptador) | reasoning | 62,8% (+51,4) | 87,8% (+81,3) | 22,0% (+2,0) | 75,3% |
| grpo_rag | reasoning_rag | 57,0% (+45,6) | 84,7% (+78,2) | 22,4% (+2,4) | 70,8% |

Tamanos de evaluación: MATH-500 (n=500), GSM8K (n=1.319), IFEval Strict (n=541).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,2 GB al base de 7B. En bfloat16 el base requiere aproximadamente 14-16 GB; en cuantización de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto largo y throughput alto; RTX 4090 (24 GB) suficiente para bfloat16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con bfloat16 y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (según el quickstart del autor), vLLM (usado por el autor para evaluación), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor reporta evaluación determinista con vLLM sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen2.5-7b-math-grpo-lora (este) | 7B + LoRA | no disponible | 62,8% | 87,8% | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7B | no disponible | 11,4% (4-shot) | 6,4% (4-shot) | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | no disponible | no disponible | MIT | Hugging Face |

Nota: los datos de los modelos comparables no están disponibles en la información proporcionada; solo se incluyen los del base y el adaptador.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- El adaptador está orientado a inglés según la model card, aunque el prompt de ejemplo del autor está en ruso; el soporte multilingüe real no está documentado.
- Riesgo de alucinación en pasos intermedios: aunque el formato exige verificación simbólica, el modelo puede producir razonamientos plausibles con resultados incorrectos.
- IFEval Strict es solo del 22,0%, lo que indica un seguimiento de instrucciones estricto limitado fuera del dominio matemático.
- El modo con recuperación aumentada (grpo_rag) rinde peor en matemáticas (57,0% en MATH-500) que el modo de razonamiento puro.
- Requiere cargar el modelo base Qwen2.5-7B por separado; el adaptador por sí solo no es autónomo.
- La fecha de creación del repositorio (2026-12-08) y las 0 descargas indican un modelo muy reciente y con poca validación externa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del base Qwen2.5-7B y de los datasets de entrenamiento.
- No se declaran capacidades de tool calling, agentes, visión ni audio; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ptvnck/qwen2.5-7b-math-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio GitHub: https://github.com/Pautovv/math-reasoning-grpo
- Run de Weights & Biases: https://wandb.ai/ch3romanii-ch3romanii/math-reasoning-grpo/runs/b3ruw5zg
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/project-numina/NuminaMath-CoT
- Dataset LIMO: https://huggingface.co/datasets/GAIR/LIMO
- Dataset Tulu-3 SFT mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
