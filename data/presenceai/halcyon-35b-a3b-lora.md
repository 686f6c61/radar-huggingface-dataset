# PresenceAI/Halcyon-35B-A3B-LoRA

## Resumen

Halcyon-35B-A3B-LoRA es un adaptador LoRA de tipo PEFT (55 MB, rango 16, alpha 32) publicado por PresenceAI sobre el modelo base Gryphe/Qwen4-35B-A3B-StyleTune, a su vez derivado de Qwen/Qwen4-35B-A3B. El adaptador afina el modelo para conversacion, compania y roleplay, incorporando soporte de tool calling, mediante una etapa de DPO on-policy con los expertos MoE congelados.

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos (segun la nomenclatura A3B), e incluye capas Gated DeltaNet (atencion lineal) junto con atencion estandar. El adaptador solo entrena 130 modulos (proyecciones de atencion q/k/v/o en 10 capas y proyecciones in_proj_qkv, in_proj_z y out_proj de Gated DeltaNet en 30 capas), lo que representa 14,25M parametros, un 0,0402% del total.

Su relevancia practica radica en que permite servir el ajuste como LoRA dinamico en vLLM (>= 0.36) con un coste de almacenamiento minimo, o bien fusionarlo offline para obtener el modelo completo PresenceAI/Halcyon-35B-A3B. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (hibrida atencion lineal + atencion estandar) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); adaptador LoRA: 14,25M (0,0402%) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa --max-model-len 32768) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo fusionado referencia GGUF, FP8 y AWQ |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, 55 MB, 260 tensores) |

## Arquitectura y entrenamiento

El adaptador es un LoRA 2D de PEFT con r=16, lora_alpha=32 y lora_dropout=0.0, aplicado sobre 130 modulos: las proyecciones q_proj, k_proj, v_proj y o_proj de la atencion en 10 capas, y las proyecciones in_proj_qkv, in_proj_z y out_proj de las capas Gated DeltaNet en 30 capas. Quedan congelados los 256 expertos MoE enrutados, los 40 expertos compartidos, los routers, los embeddings, lm_head, el codificador de vision y el modulo MTP. El repositorio contiene 260 tensores en safetensors con un SHA-256 del adaptador documentado.

El entrenamiento consistio en una etapa de DPO on-policy con expertos congelados (beta=0.10, rpo_alpha=0.08, 320 pasos, 1,28 epocas). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset. La innovacion tecnica destacable es el ajuste selectivo sobre las proyecciones Gated DeltaNet, que exige motores de inferencia capaces de aplicar LoRA dinamico sobre ese tipo de capas (vLLM >= 0.36 con --enable-lora --max-lora-rank 16).

## Capacidades

- Generacion de texto conversacional orientada a compania y roleplay, segun las etiquetas de la model card.
- Soporte de tool calling / function calling (etiqueta tool-calling y parser qwen4 en el ejemplo de vLLM).
- Razonamiento multi-turno y modo no-thinking documentado en la evaluacion de benchmarks (no se confirma soporte de modo thinking en la informacion disponible).
- Capacidades multilingues limitadas a ingles y chino.
- Vision: el modelo base incluye codificador de vision congelado, pero no se detalla el soporte multimodal del adaptador.
- Compatibilidad con PEFT + Transformers y con servido LoRA dinamico en vLLM.
- Fusion offline mediante el script merge_lora.py incluido en el repositorio.

## Casos de uso

- Servicio multi-adaptador en vLLM: cargar el adaptador de 55 MB junto al base Gryphe/Qwen4-35B-A3B-StyleTune con --enable-lora --max-lora-rank 16 y conmutar entre variantes sin duplicar los pesos del modelo.
- Asistentes conversacionales de compania y roleplay: el ajuste DPO on-policy refuerza el estilo conversacional y la adherencia a instrucciones (IFEval prompt-level strict 79,11% frente a 76,89% del base).
- Agentes con tool calling: el modelo admite function calling con parser qwen4, adecuado para pipelines que requieran llamadas a herramientas en conversaciones multi-turno.
- Despliegue en produccion con cuantizacion: usar el modelo fusionado PresenceAI/Halcyon-35B-A3B en GGUF, FP8 o AWQ para entornos con VRAM limitada.
- Evaluacion de tecnicas de ajuste eficiente: el adaptador sirve como referencia reproducible de DPO on-policy con expertos MoE congelados (320 pasos, 1,28 epocas).
- Integracion en pipelines de Transformers: cargar el base en bfloat16 con device_map="auto" y aplicar el adaptador con PeftModel para prototipado rapido.
- Fusion offline en CPU: generar una copia fusionada con merge_lora.py sin GPU para distribuir un unico artefacto.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no-thinking, decodificacion greedy temp=0.0):

| Benchmark | Metrica | Base (StyleTune) | Halcyon-35B-A3B | Delta |
|---|---|---:|---:|---:|
| IFEval (n=541) | Prompt-level Strict | 76,89% | 79,11% | +2,22 pp |
| IFEval (n=541) | Instruction-level Strict | 84,05% | 85,49% | +1,44 pp |
| IFEval (n=541) | Prompt-level Loose | 80,78% | 82,26% | +1,48 pp |
| IFEval (n=541) | Instruction-level Loose | 86,93% | 87,77% | +0,84 pp |
| EQ-Bench v2.1 (n=171) | Final Score (0-100) | 82,47 | 81,46 | -1,01 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado: no disponible de forma explicita; con 35B parametros totales y 3B activos, en bfloat16 requiere aproximadamente 70 GB de pesos, reducible con cuantizacion FP8, AWQ o GGUF.
- El adaptador LoRA por si solo ocupa 55 MB y no anade requisitos de VRAM significativos sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo fusionado en bfloat16 encaja en A100 80 GB o H100, y con cuantizacion podria ajustarse a GPUs consumer de gama alta.
- Opciones de despliegue: vLLM >= 0.36 con --enable-lora --max-lora-rank 16 (LoRA dinamico), PEFT + Transformers, y el modelo fusionado en SGLang, llama.cpp o motores compatibles con GGUF/FP8/AWQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PresenceAI/Halcyon-35B-A3B-LoRA | 35B totales / 3B activos (adaptador 14,25M) | no disponible | IFEval strict 79,11%; EQ-Bench v2.1 81,46 | Apache-2.0 | Hugging Face, PEFT |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / 3B activos | no disponible | IFEval strict 76,89%; EQ-Bench v2.1 82,47 | Apache-2.0 (segun upstream) | Hugging Face |
| PresenceAI/Halcyon-35B-A3B | 35B totales / 3B activos | no disponible | mismos resultados que el adaptador | Apache-2.0 | Hugging Face, modelo fusionado |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; el ajuste conversacional y de roleplay puede favorecer respuestas creativas sobre factuales.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Licencia: Apache-2.0, pero los pesos base no se incluyen en el repositorio y deben obtenerse por separado cumpliendo las licencias upstream.
- Compatibilidad: el LoRA dinamico solo funciona en vLLM >= 0.36; SGLang y llama.cpp no soportan LoRA dinamico sobre Gated DeltaNet, por lo que requieren el modelo fusionado o merge_lora.py.
- EQ-Bench v2.1 empeora ligeramente respecto al base (-1,01 puntos), por lo que el ajuste prioriza instrucciones sobre calidad conversacional medida por ese benchmark.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de Qwen4 es reciente y puede haber cambios en soporte de motores.

## Enlaces

- Hugging Face: https://huggingface.co/PresenceAI/Halcyon-35B-A3B-LoRA
- Modelo fusionado: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de fusion: merge_lora.py incluido en el repositorio
- Licencia y avisos: LICENSE y NOTICE incluidos en el repositorio
