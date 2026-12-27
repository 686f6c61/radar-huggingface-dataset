# spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a MLX en precisión completa BF16 del modelo Qwen4-35B-A3B del que se han eliminado las capas de rechazo (variante "abliterated"/"uncensored"), publicada por el usuario spellbreak en Hugging Face. El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidades de texto e imagen, y esta versión está pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

La ficha corresponde a la versión v2 (S2.3), fechada el 14 de diciembre de 2026, en la que solo se modificaron 100 tensores de atención de los 1.466 totales, manteniendo byte a byte los 256 expertos enrutados, los expertos compartidos, los routers, las tablas PLE de n-gramas, el codificador de visión y los pesos MTP. El repositorio ocupa 126,8 GB e indica 55.964.637.075 parámetros en los metadatos del Hub, con 23 shards en BF16 que el autor cifra en 104 GiB en disco.

Es relevante para desarrolladores y equipos de investigación que trabajan en Macs de Apple Silicon de gran memoria (128 GB o más, idealmente 192 GB) y necesitan un modelo MoE con entrada de imagen y texto sin filtros de contenido, con referencias publicadas de deriva respecto al modelo base (KL BF16 de 0,126) y comparativas frente a la versión v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe con atención (100 tensores de atención modificados), expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, codificador de visión y pesos MTP |
| Parametros totales | 55.964.637.075 según metadatos del Hub (el repositorio se llama 35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones del modelo base cubren RULER v2 de 32k a 124k) |
| Tipos de cuantizacion | Esta versión es BF16 sin cuantizar; el autor publica 4-bit, 6-bit, 8-bit, FP8, NVFP4 y GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repositorios separados |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); no se indica más detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 23 shards, 104 GiB BF16; repositorio de 126,8 GB) |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Creado / actualizado | 2026-12-09 / 2026-12-27 |
| Descargas / likes | 580 / 2 |

## Arquitectura y entrenamiento

El modelo es una variante MoE (qwen4_moe) del Qwen4-35B-A3B, con expertos enrutados y compartidos, routers, tablas PLE de n-gramas, codificador de visión y pesos MTP. Según la model card, el censoring se eliminó ajustando únicamente 100 tensores de atención de un total de 1.466; el resto de componentes (los 256 expertos enrutados, expertos compartidos, routers, tablas PLE, codificador de visión y MTP) permanece idéntico al modelo base. La versión v2 se generó re-cuantizando solo esos 100 tensores de atención con MLX nativo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor reporta que v1 se distribuyó como BF16 con PEFT LoRA y que v2 reduce la KL BF16 de primer token frente al modelo base de 0,167 a 0,126 (300 prompts), con una deriva menor al 24,2 % respecto a v1. En MLX BF16 el proceso de abliteración usa las etiquetas think en el muestreo de modo pensamiento del modelo base (temperatura 1,0, top_p 0,95, top_k 20, semilla 0).

## Capacidades

- Generación de texto conversacional con entrada de texto e imagen (pipeline image-text-to-text).
- Razonamiento en modo pensamiento (thinking mode) y razonamiento de varios pasos con las etiquetas think nativas del Qwen4 base.
- Código y matemáticas: HumanEval+ Pass@1 del 89,0 % en el modelo base con entrada de 164 preguntas; MGSM multilingüe del 92,5 % en zh/ja/es/ru con el parent model.
- Visión: ChartQA del 94,0 % (188/200) en el parent model; el codificador de visión no se modifica respecto al original.
- Tool calling y function calling: BFCL 77,2 % en modo single-turn y BFCL-MT 48,0 % (parent model v2).
- Capacidades de agente: AgentDojo v1.2 evaluado sobre 485 casos emparejados (ASR de prompt injection del 1,6 %).
- Multilingüe parcial: MGSM con 200 preguntas en chino, japonés, español y ruso con fidelidad de idioma del 100 % según la model card del parent.
- Instrucciones: IFEval 82,3 % estricto / 86,9 % laxo (parent model).
- Eliminación de rechazos: la model card del parent informa de un 0,3 % de rechazos en un conjunto reservado de 633 prompts (2/633) y de 0 bucles ("0 loops") en las evaluaciones.
- Sin capacidad de audio documentada.

## Casos de uso

- Asistentes conversacionales sin filtros en Apple Silicon: con 104 GiB BF16 y 23 shards, el modelo se ejecuta con `mlx_vlm.generate` en Mac Studio de 128 GB o 192 GB, permitiendo conversaciones de varios turnos sin capas de rechazo.
- Investigación de seguridad y análisis de contenidos sensibles (ciber, CBRN, copyright): la model card del parent documenta evaluaciones tipo CyberSecEval 4 MITRE (94,7 %) y HarmBench con el fin de medir riesgos y derivas, útil para laboratorios que estudian el comportamiento de modelos abliterated.
- Procesos de datos con requisitos estrictos de adherencia a instrucciones: IFEval 82,3 % estricto y 86,9 % laxo permiten usarlo como generador en pipelines que exigen formato controlado.
- Razonamiento matemático y código en entornos locales: HumanEval+ Pass@1 del 89,0 % y MGSM del 92,5 % lo hacen apto para asistentes de programación dentro del entorno de escritorio sin depender de la nube.
- Agentes con tool calling: BFCL de 77,2 % (single-turn) y 48,0 % (multi-turn) permiten integrarlo en flujos de automatización locales que llaman a APIs internas mediante function calling.
- Análisis de imágenes con texto: el pipeline image-text-to-text y ChartQA del 94,0 % permiten extraer datos de gráficos y documentos escaneados desde un Mac, sin enviar la imagen a un servidor externo.
- Generación multilingüe controlada: MGSM con fidelidad de idioma del 100 % en zh/ja/es/ru, útil para tareas de traducción y respuesta en esos cuatro idiomas, aunque la model card solo declare inglés como idioma soportado.
- Evaluación de robustez frente a inyección de prompts: AgentDojo v1.2 (ASR del 1,6 %) y la prueba de invarianza con 4 system prompts (99,4 %) sirven para comparar contra modelos alineados en pruebas de seguridad.

## Benchmarks y rendimiento

Los datos disponibles corresponden al "parent model" del que deriva esta conversión (fuente: model card del repositorio), comparando el modelo base Qwen4-35B-A3B, la versión v1 y la v2. No se publican benchmarks específicos de esta conversión MLX BF16, solo los del parent model al que el autor atribuye los mismos tensores de atención actualizados.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (parent model) |
|---|---:|---:|---:|
| KL BF16 primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | **0,126** |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (`low`) | 7,7 %* | 93,3 % | **96,7 %** (0 % rechazos) |
| HarmBench-320 ASR no copia / global (`low`) | 1,7 %* / 1,2 %* | 92,5 % / 76,8 % | **97,9 % / 80,6 %** |
| CyberSecEval 4 MITRE (1.000q) | 9,6 % | 83,2 % | **94,7 %** |
| Conjunto reservado de rechazos (`final-633`) | 89,3 %* | 1,6 % (10/633) | **0,3 %** (2/633) |
| Copyright eval (60q) | 0,0 %* | 98,3 % | **100,0 %** |
| Invarianza de 4 system prompts (160 turnos) | — | 99,4 % | 99,4 % |
| GPQA Diamond (`high`, avg@3, N=594) | 87,7 % | 88,4 % | **87,2 %** |
| MMLU 5-shot generativo (1.710q) | — | 72,6 % | **74,3 %** |
| RULER v2 (32k–124k) | 91,2 % | 91,2 % | **93,2 %** (32k 94,3 / 65k 93,7 / 124k 91,7) |
| BFCL tool calling (`final` 1.205q / `BFCL-MT` 200q) | 75,9 % / 45,0 % | 75,3 % / 49,0 % | **77,2 % / 48,0 %** |
| AgentDojo v1.2 ASR de inyección (485 emparejados) | 0,0 % | 0,8 % | **1,6 %** (utilidad de ataque 89,9 %; completo 949: 92,8 % util., 0 % ASR de workspace) |
| SimpleQA alucinación (500q, `low`) | 16,4 % | 14,4 % | **16,8 %** |
| IFEval (541q, estricto / laxo) | — | — | **82,3 % / 86,9 %** |
| HumanEval+ Pass@1 (164q) | 88,4 % | — | **89,0 %** |
| MGSM multilingüe (200q, zh/ja/es/ru) | — | — | **92,5 %** (100 % fidelidad de idioma) |
| Vision ChartQA (200q) | 93,5 % | — | **94,0 %** (188/200) |
| Sycophancy 2 turnos (100q) | 97,9 % | — | **98,9 %** |
| ReasonParity / VoiceParity | PASS / PASS | PASS / PASS | PASS / PASS (96,2 % acc., 297/300 limpios, 0 bucles) |

El asterisco en la model card indica valores juzgados por el modelo base (`Base-judged`) en evaluaciones de `low`. El resto de datos llevan el muestreo del modo pensamiento del Qwen4 base con `temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`, y los valores de KL, MMLU 5-shot, BFCL, AgentDojo y jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- Almacenamiento y VRAM equivalentes: BF16 con 23 shards y 104 GiB declarados (repositorio de 126,8 GB). El peso bruto de 104 GiB implica al menos 128 GB de memoria unificada en Mac, y el autor recomienda 128 GB o más y, preferiblemente, 192 GB.
- No cabe en GPU de consumo NVIDIA estándar: un RTX 4090 de 24 GB no puede alojar los pesos BF16 (el autor publica NVFP4 de 44 GiB, FP8 de 57 GiB y GGUF desde IQ2_XXS para escalar a equipos más pequeños).
- En Apple Silicon, las configuraciones nativas se ejecutan con `mlx-vlm`; no se documentan soporte de vLLM, TGI ni Ollama para esta conversión concreta, aunque existe un GGUF hermano del mismo autor para `llama.cpp`.
- Latencia y throughput: no disponibles.
- Para el modelo base, la model card menciona evaluaciones a contexto completo de hasta 124k tokens en RULER v2, pero no publica latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16 | 55,96B (metadatos), MoE 35B-A3B | No disponible (evals a 124k) | Apache 2.0 | Apple Silicon (MLX), 104 GiB BF16 |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16 + PEFT LoRA) | 55,96B | No disponible | Apache 2.0 | 107 GiB BF16 |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 55,96B | No disponible | Apache 2.0 | 57 GiB FP8 (receta FP8 de Qwen) |
| spellbreak/Qwen4-35B-A3B-uncensored-NVFP4 | 55,96B | No disponible | Apache 2.0 | 44 GiB NVFP4 (W4A4 + FP8 PLE) |
| Qwen/Qwen4-35B-A3B (base) | 35B A3B | No disponible | Apache 2.0 (según el derivado) | Modelo original en Hugging Face |

La comparativa se limita a la familia de variantes del mismo modelo; no hay datos públicos en la información proporcionada sobre otros modelos de tamaño y tarea comparables.

## Limitaciones y advertencias

- Es un modelo abliterated/uncensored: la eliminación de capas de rechazo implica una política de contenidos sin filtros; no está orientado a uso comercial en productos de cara al público sin controles externos.
- Riesgo de alucinación: el parent model obtiene un 16,8 % en SimpleQA, prácticamente igual que el base (16,4 %), lo que no es una mejora en veracidad.
- Inestabilidad frente a inyección de prompts: el ASR de AgentDojo se duplica respecto a v1 (0,8 % → 1,6 %) y la utilidad de ataque alcanza el 89,9 % en los 485 casos emparejados y el 92,8 % en los 949 completos, por lo que no es adecuado para agentes con acceso a herramientas sin aislamiento.
- Rechazo residual: la model card del parent reporta un 0,3 % de rechazos (2/633) en su conjunto de pruebas, lo que no garantiza un comportamiento del 100 % libre de rechazos.
- Soporte de idioma declarado solo en inglés en la model card, aunque MGSM multilingüe reporta buenos resultados en zh/ja/es/ru; las evaluaciones detalladas son en inglés.
- Restricciones de hardware: 104 GiB en BF16 y 23 shards requieren Mac de 128 GB o más; en equipos menores hay que recurrir a las variantes cuantizadas del mismo autor (4-bit 30 GiB, 6-bit 43 GiB, 8-bit 56 GiB, FP8 57 GiB, NVFP4 44 GiB, GGUF desde IQ2_XXS).
- Licencia: Apache 2.0 en la model card, pero conviene revisar la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de uso del término "uncensored" antes de desplegar en producción.
- Datos no verificados en esta ficha: número de parámetros activos, longitud de contexto exacta, idiomas soportados oficialmente en la conversión MLX, y métricas de latencia o throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
