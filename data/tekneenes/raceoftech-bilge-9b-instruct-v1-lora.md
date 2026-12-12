# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1-LoRA es un adaptador LoRA de instrucciones y código en turco e inglés, entrenado mediante QLoRA sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El adaptador lo publica el usuario independiente tekneenes y no es una versión oficial ni está avalado por TÜBİTAK. El modelo base pertenece a la familia Qwen3 (clase Qwen3ForCausalLM) con aproximadamente 9.220 millones de parámetros, y el adaptador añade 188,7 millones de parámetros entrenables (2,047 % del total).

El objetivo del modelo es mejorar el comportamiento conversacional, el razonamiento paso a paso y la generación de código en turco, manteniendo competencia en inglés, mediante un ajuste supervisado (SFT) sobre 29.164 ejemplos auditados (13,91 millones de tokens) procedentes de datasets con licencia Apache-2.0 y MIT. Es relevante porque cubre un nicho poco atendido como es el ajuste fino de un LLM de tamano medio (9B) para turco con foco explícito en código y matemáticas, y porque documenta de forma reproducible la configuración de entrenamiento, las curvas de convergencia y una advertencia crítica de inferencia (fijar `repetition_penalty=1.0`).

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face. No se han publicado resultados de benchmarks ni especificaciones completas de contexto o cuantización del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (`Qwen3ForCausalLM`); adaptador PEFT LoRA sobre el modelo base |
| Parametros totales | 9.220.436.992 (modelo base); adaptador LoRA con 188.743.680 parametros entrenables (2,047 %) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no especifica la ventana del modelo base; el entrenamiento uso `max_length=1536`) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion y computo nativo en bfloat16; el adaptador se distribuye en formato PEFT y se puede cargar sobre el base cuantizado en 4-bit o en precision completa |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (denominada "other" en Hugging Face); enlace: https://bilge.gov.tr/license |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); el modelo base en safetensors segun su propia model card (no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`). El ajuste es un QLoRA con rango `r=64`, `lora_alpha=128` y `lora_dropout=0.05` sobre las siete proyecciones lineales, con cuantizacion 4-bit NF4, doble cuantizacion y computo en bfloat16 nativo. Se entrenó durante 1 época (893 pasos, batch efectivo 32, `max_length=1536`, LR coseno de 1.0e-4) en una NVIDIA L4 de 22 GB, con un pico de VRAM de 8,53 GB y un tiempo total de 543,4 minutos. Se aplicó `completion_only_loss=True`, enmascarando los tokens del sistema y del usuario para entrenar solo sobre las respuestas del asistente.

El dataset final consta de 29.164 filas únicas (28.564 de entrenamiento y 600 de validación), 13,91 millones de tokens, con deduplicación por hash MD5 del texto completo, limpieza de etiquetas think y de cadenas de persona ajenas, y verificación de que no hubiera solapamiento con benchmarks. Las fuentes incluyen m-a-p/CodeFeedback-Filtered-Instruction (con un subconjunto `py_ast_clean` de 3.500 filas verificadas con `ast.parse()` y un bloque `code_feedback` multilingüe de 7.500 filas), kd13/CodeDebug-Instruct-v2-Reasoning, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v4, AlicanKiraz0/Turkish-CoT-Instruct-Dataset y HuggingFaceH4/ultrachat_200k. La pérdida de validación final fue de 1,0061 y la precisión media por token del 73,72 %.

Una innovación operativa destacable es la advertencia sobre `repetition_penalty`: el `generation_config.json` del modelo base trae 1.1, pero como el token `<|im_end|>` (ID 1) aparece en los turnos de sistema y usuario del prompt ChatML, cualquier penalización mayor que 1.0 suprime la parada y degrada la aritmética y la generación de código. El autor recomienda `repetition_penalty=1.0`, `add_special_tokens=False` y `eos_token_id=1`.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés con formato ChatML.
- Razonamiento paso a paso en turco, incluyendo matemáticas (el autor cita resolución precisa de operaciones aritméticas con `repetition_penalty=1.0`).
- Generación de código en Python y otros lenguajes, con énfasis en código limpio y funcional (el autor cita ejemplos como una función `asal_mi(n)` con complejidad O(√n)).
- Depuración de código, incluyendo explicación y corrección de errores como `ZeroDivisionError`.
- Explicación de conceptos técnicos y regulatorios, con ejemplos citados de normativa KVKK y diferencias entre HTTP 401 y 403.
- Instrucciones generales de asistente (SFT sobre datasets de chat turco e inglés).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el dataset incluye CoT turco y razonamiento de depuración, pero no se documenta un modo agente.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo thinking: la model card menciona limpieza de etiquetas think en el dataset, pero no se documenta un modo de razonamiento explícito activable en inferencia.

## Casos de uso

- Asistencia al desarrollador en turco: el adaptador puede generar funciones Python completas y explicar su complejidad, útil para equipos que trabajan en turco y necesitan respuestas técnicas en su idioma; el ajuste incluye 3.500 ejemplos de funciones Python verificadas con AST.
- Depuración de código en producción: dado un fragmento con error (por ejemplo, `ZeroDivisionError`), el modelo explica la causa y propone la corrección; el dataset kd13/CodeDebug-Instruct-v2-Reasoning aporta ejemplos de depuración razonada.
- Chatbot de atención al cliente en turco: puede gestionar conversaciones multi-turno con formato ChatML; conviene fijar la ventana de contexto según el modelo base (no documentada) y monitorizar la parada en `<|im_end|>`.
- Generación de documentación técnica bilingüe turco-inglés: el modelo puede redactar explicaciones y comentarios de código en ambos idiomas, aprovechando el entrenamiento mixto en datasets turcos e ingleses.
- Soporte educativo en matemáticas y programación: resolución paso a paso de problemas aritméticos y de algoritmia en turco, con la advertencia de usar `repetition_penalty=1.0` para no degradar la aritmética.
- Explicación de normativa y conceptos regulatorios turcos: la model card cita respuestas correctas sobre KVKK y códigos HTTP; útil para formación interna o FAQ técnico-legal, siempre con revisión humana.
- Prototipado rápido en local: el adaptador se puede cargar en 4-bit sobre una GPU de consumo con unos 8-9 GB de VRAM (el entrenamiento usó 8,53 GB en una L4), lo que permite probar el modelo en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final (paso 893) | 0,9406 |
| Perdida de validacion final | 1,0061 |
| Precision media por token (validacion) | 73,72 % |
| Entropia final | 0,9735 |
| Tokens vistos | 13.913.412 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se puede cargar sobre el base en 4-bit NF4; el entrenamiento usó un pico de 8,53 GB en una NVIDIA L4 de 22 GB. La inferencia en 4-bit debería situarse en un rango similar (estimación no confirmada en la información disponible).
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para precision completa o mayor throughput; RTX 4090 (24 GB) para 4-bit o bfloat16 con holgura.
- GPU de consumo: cabe en GPUs con 12-24 GB si se carga el base en 4-bit; en 8 GB es ajustado y no está confirmado.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la información proporcionada. A continuación se comparan características estructurales con alternativas de la misma categoría (LLM de ~9B ajustados para turco o código), marcando como "no disponible" los datos que no se conocen.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1-LoRA | 9,22B (base) + 188,7M (adaptador) | no disponible | bilge-community-1.0 | Adaptador LoRA sobre Bilge-9B-base; turco e inglés; foco en código y CoT |
| BILGEM-AI/Bilge-9B-base | 9,22B | no disponible | bilge-community-1.0 | Modelo base oficial de TÜBİTAK BİLGEM; sin ajuste de instrucciones |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | Apache-2.0 (según su propia model card) | Misma arquitectura Qwen3; sin ajuste específico para turco |
| Otros LLM turcos de ~7-9B | no disponible | no disponible | variable | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; es un ajuste comunitario independiente sin aval, patrocinio ni certificación.
- La licencia bilge-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar https://bilge.gov.tr/license antes de desplegar en producción.
- Riesgo de alucinación inherente a los LLM de 9B; el ajuste se entrenó con SFT y no se documenta RLHF/DPO, por lo que la alineación con preferencias humanas es limitada.
- Sesgos: no documentados en la información disponible; los datasets de chat turco pueden introducir sesgos culturales y de estilo.
- Limitaciones de idioma: el entrenamiento se centra en turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- Limitación crítica de inferencia: usar `repetition_penalty=1.0`, `add_special_tokens=False` y `eos_token_id=1`; con valores mayores que 1.0 se suprime la parada en `<|im_end|>` y se degradan aritmética y código.
- Longitud de contexto no documentada: el entrenamiento usó `max_length=1536`; no se garantiza un rendimiento óptimo en prompts mucho más largos.
- Datos de benchmarks ausentes: no se puede verificar el rendimiento frente a alternativas con métricas estandarizadas.
- El adaptador requiere cargar el modelo base por separado; no es un checkpoint autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset m-a-p/CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset kd13/CodeDebug-Instruct-v2-Reasoning: https://huggingface.co/datasets/kd13/CodeDebug-Instruct-v2-Reasoning
- Dataset cisimcik/turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset AlicanKiraz0/Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
