# tekneenes/RaceOfTech-Bilge-9B-Instruct-v1

## Resumen

RaceOfTech-Bilge-9B-Instruct-v1 es un ajuste fino de instrucciones y código en turco e inglés sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario independiente `tekneenes` como un checkpoint fusionado en bfloat16, derivado de un entrenamiento QLoRA con rango 64. No es una release oficial de TÜBİTAK ni está validada por la institución, tal como el propio autor advierte en la model card.

El modelo resuelve el problema de adaptar un base de 9.220 millones de parámetros (arquitectura Qwen3ForCausalLM) a tareas de chat, razonamiento encadenado y generación de código con énfasis en turco, usando un conjunto de datos auditado de 29.164 ejemplos (13,91 millones de tokens). El entrenamiento se completó en una única GPU NVIDIA L4 en algo más de 9 horas, con un pico de VRAM de 8,53 GB, lo que lo hace reproducible en hardware modesto.

Es relevante ahora porque demuestra un flujo de trabajo de ajuste fino de bajo coste sobre un base soberano turco, con auditoría explícita de datasets, verificación de ausencia de fuga de benchmarks y una corrección del `generation_config.json` que afecta directamente a la calidad de las respuestas en prompts ChatML. La licencia es comunitaria (bilge-community-1.0), no permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 9.220.436.992 (~9,22B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó max_length=1536, pero no se especifica la ventana nativa del base) |
| Tipos de cuantizacion | 4-bit NF4 (usada en entrenamiento); BF16 nativo para el checkpoint fusionado; no se listan GGUF ni otras variantes publicadas |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (license_name: other, enlace a bilge.gov.tr/license) |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 (clase `Qwen3ForCausalLM`), y se ajusta mediante QLoRA en 4 bits NF4 con cómputo en bfloat16 nativo, fusionando después los adaptadores en pesos bfloat16. La configuración LoRA usa r=64, lora_alpha=128, lora_dropout=0,05 y se aplica a las siete proyecciones lineales, lo que resulta en 188.743.680 parámetros entrenables (2,047% del total). El enmascaramiento de pérdida es `completion_only_loss=True`, es decir, solo se calcula sobre tokens del asistente.

El dataset auditado contiene 29.164 filas únicas (28.564 de entrenamiento y 600 de validación), con 13,91 millones de tokens vistos en una sola época (893 pasos, batch efectivo 32, longitud máxima 1536, LR coseno de 1,0e-4). La composición combina código verificado con AST (`py_ast_clean`, 3.500 filas), código multilingüe (`code_feedback`, 7.500), depuración (`code_debug`, 2.500), chat turco (`tr_chat_max` 5.000 y `tr_chat_v4` 3.500), razonamiento encadenado turco (`tr_cot_clean`, 4.164) y un ancla de retención general en inglés (`en_ultrachat`, 3.000). Se descartaron datasets corruptos o sin licencia y se eliminaron cadenas de persona ajenas y etiquetas think del material de entrenamiento. La pérdida de validación final fue 1,0061 con precisión media de token del 73,72%. No se menciona RLHF ni DPO; el ajuste es puramente SFT.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés con formato ChatML.
- Generación de código en Python y otros lenguajes, con énfasis en funciones cortas verificadas sintácticamente.
- Depuración de código y razonamiento sobre errores (bucket `code_debug`).
- Razonamiento encadenado (chain-of-thought) en turco, heredado de `Turkish-CoT-Instruct-Dataset`.
- Instrucciones generales y retención de conocimiento general en inglés gracias al ancla `ultrachat_200k`.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni modo thinking explícito (las etiquetas think se eliminaron del dataset).
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Asistente de código en turco para equipos de desarrollo: el modelo genera funciones Python completas y limpias, y su entrenamiento con `py_ast_clean` verificado con `ast.parse()` reduce la probabilidad de código sintácticamente inválido en tareas acotadas.
- Depuración asistida: con el bucket `code_debug` de 2.500 ejemplos, puede analizar trazas de error y proponer correcciones en conversaciones de varios turnos, útil en herramientas de revisión de pull requests.
- Chat de atención al cliente en turco: el modelo mantiene conversaciones multi-turno con formato ChatML y un system prompt en turco, adecuado para asistentes de soporte de primer nivel en mercados turcoparlantes.
- Tutor de programación: combinando el razonamiento encadenado turco y la generación de código, sirve para explicar paso a paso algoritmos y estructuras de datos a estudiantes.
- Generación de documentación técnica bilingüe: puede redactar explicaciones en turco e inglés a partir de fragmentos de código, aprovechando la mezcla de datasets en ambos idiomas.
- Prototipado rápido en GPU de consumo: con cuantización 4-bit NF4 ocupa unos 5,98 GB de VRAM, por lo que puede desplegarse en una RTX 3060 de 12 GB o superior para demos internas y pruebas de concepto.
- Experimentación académica sobre modelos soberanos turcos: sirve como punto de partida reproducible para estudiar el efecto del ajuste QLoRA sobre un base de 9B con presupuesto de una sola GPU L4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas internas de entrenamiento y una verificación de perplejidad fuera de distribución:

| Metrica | Antes | Despues | Delta |
|---|---|---|---|
| Perplejidad OOD (12 textos retenidos) | 15,811 | 14,661 | -1,150 |
| Perdida de validacion final | no disponible | 1,0061 | no disponible |
| Precision media de token (validacion) | no disponible | 73,72% | no disponible |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda GPU de 24 GB o superior.
- VRAM estimada en 4-bit NF4: unos 5,98 GB según la model card, más overhead del tokenizador y del runtime.
- GPU recomendadas: NVIDIA L4 (22 GB) para entrenamiento e inferencia en BF16; A100 o H100 para despliegues de mayor concurrencia; RTX 4090 (24 GB) para inferencia BF16 en local.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB y superiores con cuantización 4-bit.
- Opciones de despliegue: transformers (referencia oficial en la model card); vLLM, TGI y llama.cpp no están documentados explícitamente para este checkpoint, por lo que su compatibilidad debe validarse. El tag `endpoints_compatible` sugiere uso con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. El entrenamiento completo (893 pasos, 13,91M tokens) tardó 543,4 minutos en una L4, dato que no equivale a throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v1 | 9,22B | no disponible | tr, en | bilge-community-1.0 | Ajuste comunitario sobre Bilge-9B-base, SFT QLoRA |
| BILGEM-AI/Bilge-9B-base | 9,22B | no disponible | tr, en | bilge-community-1.0 | Base original de TÜBİTAK BİLGEM, sin ajuste de instrucciones |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | multilingüe | Apache-2.0 (según familia Qwen3) | Arquitectura de origen; licencia más permisiva |

La comparación con alternativas de la misma categoría (modelos instruct de 8-9B en turco) no está disponible en la información proporcionada; no se han publicado métricas comparativas.

## Limitaciones y advertencias

- No es una release oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; el autor lo declara explícitamente y no está avalado, certificado ni validado por la institución.
- Licencia bilge-community-1.0: no es una licencia permisiva estándar; deben revisarse los términos en bilge.gov.tr/license antes de cualquier uso comercial.
- Riesgo de alucinación inherente a un modelo de 9B ajustado con SFT; no se han publicado evaluaciones de fidelidad factual.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- El entrenamiento usó max_length=1536; no se especifica la ventana de contexto nativa del base, por lo que no se garantiza buen rendimiento en contextos largos.
- La model card exige `repetition_penalty=1.0`; valores superiores (como el 1,1 por defecto del base) suprimen el token de parada `<|im_end|>` y degradan las salidas de matemáticas y código en prompts ChatML.
- El ajuste se realizó en una sola época con 29.164 ejemplos; el riesgo de olvido catastrófico se mitiga parcialmente con el ancla `ultrachat_200k`, pero la perplejidad OOD solo se verificó sobre 12 textos retenidos.
- No hay datos de benchmarks estándar, por lo que la calidad relativa frente a otros instruct de 9B no puede verificarse de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Adaptador LoRA: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset CodeDebug-Instruct-v2-Reasoning: https://huggingface.co/datasets/kd13/CodeDebug-Instruct-v2-Reasoning
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
