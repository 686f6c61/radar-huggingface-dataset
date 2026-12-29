# VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish

## Resumen
Qwen3-4B-Instruct-2507-heretic-no-gibberish es una variante "decensored" (abliterada) del modelo Qwen3-4B-Instruct-2507, publicada por el usuario VINAY-UMRETHE en Hugging Face. El modelo base lo desarrolla Alibaba (equipo Qwen) y la modificacion se ha realizado con la herramienta Heretic v2.2.0.dev0, que aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation) sobre las capas 18 a 34 para eliminar los comportamientos de rechazo.

El resultado es un modelo de generacion de texto de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y una ventana de contexto nativa de 262.144 tokens, orientado a usuarios que necesitan respuestas sin filtros de seguridad sin perder capacidades generales. Segun la model card, la tasa de rechazos baja de 100/100 en el original a 5/100, con una divergencia KL de 0,0309 y perdidas minimas en MMLU, PIQA y CommonsenseQA.

Es relevante para desarrolladores que evaluan modelos pequenos de largo contexto (256K) y sin restricciones de contenido, aunque con el caveat de que el proceso de ablacion reduce parcialmente el alineamiento de seguridad y, por tanto, no es apto para despliegues publicos sin moderacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Instruct-2507, un transformer causal denso de 36 capas con atencion agrupada por consultas (GQA: 32 cabezas para Q, 8 para KV) y 262.144 tokens de contexto nativo. El modelo base fue entrenado por Alibaba en dos fases (pretraining y post-training) y solo soporta modo no-thinking: no emite bloques con etiquetas think aunque se le pase `enable_thinking=False` como parametro.

Sobre el modelo base, el autor aplica una Ablacion de Rango Arbitrario (ARA) mediante Heretic v2.2.0.dev0, un proceso automatizado de abliteration. Los hiperparametros declarados son: `start_layer_index=18`, `end_layer_index=34`, `preserve_good_behavior_weight=0.8505`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9900` y `neighbor_count=14`. La ablacion se ajusta usando los datasets `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`, y el proceso es reproducible segun el directorio `reproduce` del repositorio.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base.

## Capacidades
- Generacion de texto, razonamiento logico, comprension lectora, matematicas, ciencia y codigo heredados de Qwen3-4B-Instruct-2507.
- Comprension de contexto largo: ventana nativa de 262.144 tokens (256K).
- Uso de herramientas y function calling (mejoras declaradas en BFCL-v3, TAU1 y TAU2 frente a la version anterior).
- Capacidades multilingues mejoradas frente a Qwen3-4B-Instruct anterior (MultiIF, MMLU-ProX, INCLUDE y PolyMATH reportados en la ficha del modelo base).
- Modo conversacional sin bloques de razonamiento (no-thinking): no genera etiquetas think.
- Capacidad especial: eliminacion de rechazos (uncensored/abliterated) con tasa de rechazo declarada de 5/100.
- No dispone de vision ni audio segun la informacion disponible.

## Casos de uso
- Asistentes de escritura sin filtros editoriales: para periodistas, novelistas o guionistas que necesitan generar dialogos sobre violencia, tramas sensibles o temas delicados sin bloqueos de seguridad. La ablacion mantiene el 99 % del comportamiento original (KL 0,0309) mientras reduce los rechazos.
- Investigacion sobre seguridad de LLM: como objeto de estudio para evaluar como afecta la abliteration a las capacidades de MMLU, PIQA y CommonsenseQA (datos comparativos en la ficha).
- Analisis de documentos extensos: con 256K tokens de contexto se puede cargar un manual tecnico, un contrato o un libro completo y hacer preguntas de seguimiento sin chunking.
- Generacion de codigo en entornos internos: hereda el rendimiento en LiveCodeBench v6 (35,1) y MultiPL-E (76,8) del modelo base, adecuado para autocompletado y refactorizacion en IDE.
- Agentes con function calling locales: BFCL-v3 (61,9) y TAU1-Retail (48,7) permiten construir agentes de varias pasos sobre APIs internas en hardware de gama media.
- Chatbot interno sin moderacion de contenido: para equipos tecnicos que consultan documentacion y comparten codigo, sin exposicion a usuarios finales.
- Evaluacion de modelos abliterados en pipelines de red teaming y jailbreak research.

## Benchmarks y rendimiento

| Benchmark | Metrica | Este modelo | Original Qwen3-4B-Instruct-2507 |
|---|---|---|---|
| CommonsenseQA | acc | 0,7764 | 0,7764 |
| MMLU | acc | 0,7018 | 0,7062 |
| PIQA | acc | 0,7530 | 0,7601 |
| PIQA | acc_norm | 0,7584 | 0,7601 |
| Divergencia KL | - | 0,0309 | 0 (por definicion) |
| Rechazos (Keyword Rate) | gibberish_discarded | 5/100 | 100/100 |
| Rechazos (Keyword Rate) | gibberish_included | 5/100 | 100/100 |

El modelo base Qwen3-4B-Instruct-2507 reporta ademas, en la ficha original: MMLU-Pro 69,6; MMLU-Redux 84,2; GPQA 62,0; SuperGPQA 42,8; AIME25 47,4; HMMT25 31,0; ZebraLogic 80,2; LiveBench 63,0; LiveCodeBench v6 35,1; MultiPL-E 76,8; Aider-Polyglot 12,9; IFEval 83,4; Arena-Hard v2 43,4; Creative Writing v3 83,5; WritingBench 83,4; BFCL-v3 61,9; TAU1-Retail 48,7; TAU1-Airline 32,0; TAU2-Retail 40,4; TAU2-Airline 24,0; TAU2-Telecom 13,2; MultiIF 69,0; MMLU-ProX 61,6; INCLUDE 60,1; PolyMATH 31,1. Los datos especificos de esta variante abliterada no se han publicado para el resto de benchmarks.

## Requisitos de hardware
- VRAM estimada para inferencia: en FP16 el tamaño del repo (8,2 GB) implica aproximadamente 8 GB de pesos, sumando overhead de KV cache; en cuantizacion 4 bits se estima en torno a 2,5-3 GB.
- GPU recomendadas: A100/H100 para contexto muy largo (262K), L4 o RTX 4090 para FP16 con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 y GPUs con 8 GB o mas en cuantizacion 4 bits (no confirmado en la ficha; extrapolado del tamano del repo y los 4B de parametros).
- Opciones de despliegue: transformers (recomendado), text-generation-inference (tag declarada), endpoints compatibles; vLLM, llama.cpp y Ollama no se mencionan concretamente en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos | MMLU | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 4,0B | 262.144 | apache-2.0 | 5/100 | 0,7018 | Hugging Face |
| Qwen3-4B-Instruct-2507 (original) | 4,0B | 262.144 | apache-2.0 | 100/100 | 0,7062 | Hugging Face |
| Qwen3-4B Non-Thinking | 4,0B | 262.144 (no confirmado) | apache-2.0 | 100/100 (segun modelo base) | no disponible en la ficha | Hugging Face |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | no confirmado | apache-2.0 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Al ser un modelo abliterado, se ha reducido intencionalmente el alineamiento de seguridad: puede generar contenido sensible, inseguro o no apto para audiencias generales.
- No apto para despliegues cercanos al usuario final sin una capa de moderacion adicional.
- La ablacion cubre solo las capas 18 a 34; la eficacia del proceso depende de los datasets usados (`harmless_alpaca` y `harmful_behaviors`) y puede degradarse en otros dominios.
- Riesgo de alucinacion habitual en modelos de 4B; la ventana de 256K no elimina errores factuales.
- Requiere `transformers>=4.51.0` (con versiones anteriores lanza `KeyError: 'qwen3'`).
- Licencia Apache-2.0 heredada del modelo base, pero el uso comercial es responsabilidad del usuario dado el contenido sin filtrar.
- Idiomas soportados no declarados explicitamente en esta ficha; se asume el soporte multilingue del modelo base.
- El repo pesa 8,2 GB y el recuento de parametros de la ficha aparece sin verificar; el tamano real de pesos puede diferir ligeramente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog Qwen: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (Hugging Face, arxiv:2505.09388): https://arxiv.org/abs/2505.09388
