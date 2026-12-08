# sosokker/thai-prose-qwen3.5-9b-lora

## Resumen

Thai Prose es un adaptador LoRA para el modelo base Qwen3.5-9B, desarrollado por el usuario sosokker, orientado a la generación de prosa en tailandés con un enfoque explícito "anti-slop": es decir, eliminar los patrones estilísticos artificiales típicos de los modelos de lenguaje (plantillas, relleno, fórmulas de cortesía vacías, estructuras repetitivas) y acercar el registro al de la escritura humana real. El adaptador se entrena sobre un corpus de escritura tailandesa humana previa a la era ChatGPT, combinado con pares de contraste generados por modelos frontera.

El modelo resuelve un problema concreto: los LLM generalistas producen tailandés correcto pero estilísticamente artificial, con una alta "tasa de slop" que delata su origen. Thai Prose aplica un pipeline de tres etapas (SFT, DPO on-policy y GRPO con recompensas compuestas) para reducir ese índice de slop manteniendo la preservación de hechos. Es relevante para equipos que necesiten generar contenido en tailandés (correos laborales, publicaciones sociales, blogs) con un tono natural y verificable.

El adaptador tiene 58,2 millones de parámetros entrenables sobre un base de 9B, se distribuye como pesos PEFT en safetensors y está pensado para cargarse sobre el Qwen3.5-9B original. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | 58,2 M entrenables (adaptador); base Qwen3.5-9B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones de inferencia no declaradas |
| Idiomas soportados | tailandés (th) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Configuracion LoRA | r=32, alpha=64 |
| Tamano del repo | 0,5 GB |
| Libreria | peft |
| Dataset de entrenamiento | sosokker/thai-prose-dataset |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B mediante QLoRA de 4 bits con rango 32 y alpha 64, con 58,2 millones de parámetros entrenables y entrenamiento restringido a las respuestas (`train_on_responses_only`). El pipeline consta de tres etapas. La primera es un SFT de 550 pasos sobre 19.858 ejemplos de entrenamiento y 600 de validación, extraídos de 23.241 elementos brutos: corpus tailandeses previos a los LLM (Pantip QA, Wongnai, Wisesight, ThaiSum, WangchanThaiInstruct, OASST2 tailandés), 1.401 ensayos editoriales tailandeses anteriores al 30 de noviembre de 2022 agrupados por autor para emparejamiento de voz, 365 pares de contraste de slop generados por modelos frontera y semillas de correo laboral y chat LINE/Slack. La pérdida de validación descendió de 1,291 a 1,206 y a 1,168.

La segunda etapa aplica DPO on-policy durante 120 pasos sobre 1.153 pares (53 pares on-policy cosechados de rollouts de la etapa 1, 605 pares de modelos frontera reales y 495 pares de contraste de slop), alcanzando un 97,5 % de precisión de preferencia. La tercera etapa aplica GRPO con 60 pasos y 4 rollouts en vivo sobre 1.200 prompts (900 anclados a hechos y 300 de escritura abierta), con recompensas compuestas de limpieza anti-slop, bonus por cero "tells" y preservación fuerte de hechos; la recompensa media subió de 3,53 a 4,37 de forma monótona. El entrenamiento se ejecutó en Google Colab Pro con una NVIDIA L4 de 22 GB.

## Capacidades

- Generación de prosa en tailandés con registro natural y bajo índice de slop.
- Escritura de correos laborales en tailandés con preservación estricta de hechos (checkpoint `stage1_sft`).
- Redacción de publicaciones sociales, blogs y respuestas tipo Pantip con cero plantillas y cero "tells" de IA (checkpoint `stage3_grpo_final`).
- Reescritura de texto generado por IA hacia un estilo humano (tarea AI-Slop→Human Rewrite del benchmark).
- Conversación multi-turno en tailandés (chat LINE/Slack) con registro moderno sin fraseología burocrática.
- Preservación de hechos anclados: el modelo mantiene datos verificables mientras reduce el relleno.
- No se declaran capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Correos laborales en tailandés: usar el checkpoint `stage1_sft`, que obtiene 0,891 de preservación de hechos, para redactar comunicaciones internas y externas sin fraseología burocrática ni relleno, manteniendo cifras y nombres intactos.
- Publicaciones en redes sociales: el checkpoint `stage3_grpo_final` logra 0,00 en "tells" de IA y 0,00 en plantillas, idóneo para cuentas de marca que necesitan un tono humano y no detectable como generado.
- Blogs y respuestas en foros (Pantip): generar entradas de blog o respuestas con estructura libre y longitud media de unos 300 caracteres, evitando los patrones repetitivos que penalizan la lectura.
- Reescritura anti-slop: tomar borradores producidos por modelos frontera (GLM, DeepSeek, etc.) y reescribirlos hacia un registro humano tailandés, tarea evaluada explícitamente en el benchmark del autor.
- Atención al cliente en tailandés: conversaciones multi-turno con registro de chat LINE/Slack, adecuado para respuestas de soporte que deban sonar naturales y concisas.
- Generación de contenido editorial con control de hechos: cuando se requiere fidelidad a datos (notas de prensa, resúmenes de producto), seleccionar `stage1_sft` por su mayor preservación de hechos frente al base.
- Localización de contenido: adaptar textos de marketing o documentación al tailandés natural para audiencias tailandesas, evitando el tono traducido.

## Benchmarks y rendimiento

Resultados del Thai SlopBench (30 prompts, 5 dominios) publicados por el autor:

| Modelo / etapa | Human Score (↑) | Slop Index (↓) | Tells Slop (↓) | Conciseness Slop (↓) | Templating Slop (↓) | Fact Pres. (↑) | Avg Chars |
|---|---|---|---|---|---|---|---|
| Thai Prose (stage3_grpo_final) | 97,78 | 2,22 | 0,00 | 2,58 | 0,00 | 0,766 | ~300 |
| Thai Prose (stage2_dpo) | 96,21 | 3,79 | 0,00 | 4,84 | 0,00 | 0,699 | 302,2 |
| Thai Prose (stage1_sft) | 94,81 | 5,19 | 3,33 | 8,34 | 3,33 | 0,891 | 321,9 |
| stealth/tinsel-alpha:free | 83,12 | 16,88 | 36,63 | 11,39 | 0,00 | 0,914 | 333,3 |
| deepseek/deepseek-v4.1-flash | 74,31 | 25,69 | 50,51 | 26,47 | 0,00 | 0,968 | 441,1 |
| z-ai/glm-5.3-flash | 48,63 | 51,37 | 80,00 | 78,00 | 0,00 | 1,000 | 849,7 |
| Base Qwen3.5-9B (stage0_base) | 35,11 | 64,89 | 97,02 | 90,77 | 16,67 | 0,864 | 1.080,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento realizado en una NVIDIA L4 de 22 GB con QLoRA 4-bit; el adaptador en sí ocupa 0,5 GB.
- Inferencia: el modelo base Qwen3.5-9B en 4 bits requiere aproximadamente 6-8 GB de VRAM, más el adaptador; en fp16 rondaría 18-20 GB. Estas cifras son estimaciones, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para producción en fp16; RTX 4090 (24 GB) para fp16 ajustado o 4 bits; RTX 3090/4080 para 4 bits.
- Cabe en GPU de consumo (RTX 3090, 4090, 4080) si se cuantiza a 4 bits.
- Despliegue: PEFT sobre transformers, vLLM con adaptadores LoRA, TGI, llama.cpp/Ollama tras fusionar y convertir a GGUF (no se proporcionan artefactos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thai Prose (este) | 58,2 M adaptador sobre 9B | no disponible | Anti-slop tailandés | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-9B base | 9B | no disponible | Generalista multilingüe | no disponible | Hugging Face |
| deepseek-v4.1-flash | no disponible | no disponible | Generalista frontera | no disponible | API |
| glm-5.3-flash | no disponible | no disponible | Generalista frontera | no disponible | API |

En el benchmark del autor, Thai Prose supera a los modelos frontera comparados en Human Score (97,78 frente a 83,12 del mejor alternativo) y reduce el Slop Index a 2,22 frente a 16,88. Sin embargo, la preservación de hechos es inferior a la de esos modelos (0,766 frente a 0,914-1,000), por lo que el trade-off es claridad estilística a costa de fidelidad factual. No se dispone de comparaciones con otros adaptadores LoRA específicos para tailandés.

## Limitaciones y advertencias

- El adaptador solo cubre tailandés; no se declara soporte para otros idiomas.
- La preservación de hechos cae con las etapas de RL: 0,891 en SFT frente a 0,766 en GRPO final, por lo que el checkpoint más "natural" es también el menos fiable factualmente.
- Riesgo de alucinación no cuantificado; el autor no publica tasas de alucinación fuera del benchmark de 30 prompts.
- El benchmark es propio (Thai SlopBench, 30 prompts) y no ha sido validado de forma independiente; los resultados deben interpretarse con cautela.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; hay que contactar con el autor antes de usarlo en producción.
- El modelo tiene 0 descargas y 0 likes, sin validación de la comunidad.
- El repositorio no incluye pesos fusionados ni GGUF; requiere cargar el base Qwen3.5-9B por separado.
- No se documentan sesgos específicos, pero el corpus se apoya en fuentes editoriales y de foros tailandeses concretos, lo que puede introducir sesgos de registro y de autor.
- El tamaño medio de salida (~300 caracteres) sugiere respuestas cortas; para textos largos el comportamiento no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sosokker/thai-prose-qwen3.5-9b-lora
- Dataset: https://huggingface.co/datasets/sosokker/thai-prose-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia SlopBench: https://arxiv.org/abs/2609.33905
- Prose de Slashy Labs: https://labs.slashy.com/prose
