# ursuswh/psmith-qwen2.5-coder-7b-rlvr-v4

## Resumen

`psmith-qwen2.5-coder-7b-rlvr-v4` es un adaptador PEFT (LoRA con rsLoRA) desarrollado por ursuswh que se aplica sobre `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, un modelo base Qwen2.5-Coder-7B-Instruct de 7.000 millones de parámetros cuantizado en 4 bits. El adaptador está especializado en generación de scripts de PowerShell dentro de un pipeline de generación aumentada por recuperación (RAG) de tres fuentes, denominado PSMITH.

El modelo resuelve un problema muy concreto: producir scripts de PowerShell sintácticamente válidos y semánticamente correctos en un contexto RAG, donde el modelo debe integrar información recuperada de varias fuentes documentales. Para ello se ha entrenado con RLVR (recompensas verificables) y GDPO (Group-Decoupled Policy Optimization), usando comprobaciones estáticas de AST con PowerShell 7.4 sin ejecutar nunca el script (`script_executed = False`).

Es relevante porque demuestra una metodología de post-entrenamiento verificable y reproducible sobre un modelo de código pequeño, con métricas detalladas de precisión y recall de comandos y parámetros. El repositorio tiene un tamaño de 0,1 GB y 28 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con adaptador PEFT LoRA rsLoRA |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-Coder-7B); adaptador de 80.792.880 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (bnb-4bit) en el modelo base; el adaptador se aplica sobre esa base |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El adaptador PEFT usa LoRA con rsLoRA (`use_rslora = true`), rango `r = 16`, `lora_alpha = 16` y `lora_dropout = 0.10`, con módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Se inicializa por continuación desde `ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3` (Auto-RAFT v3, uniform8, step 180).

El post-entrenamiento usa GRPO on-policy con GDPO y normalización z por canal de recompensa, con pesos `r_format=0.15, r_ast=0.25, r_P=0.30, r_R=0.30` y penalización KL de Schulman. Hiperparámetros: `group_size = 4`, `prompts_per_step = 4`, `epochs = 1`, `lr = 5e-6`, `beta_kl = 0.04`, `clip_eps = 0.20`, `temperature = 0.80`, `top_p = 0.95`. El conjunto de entrenamiento tiene 483 prompts selectivos sin fuga (420 difíciles de entrenamiento y 63 fáciles de replay, en 8 regímenes RAG barajados, sin solapamiento con dev/test/CodeExamples). La verificación es estrictamente estática mediante `[Parser]::ParseInput` de PowerShell 7.4, el esquema de API v2.3 y recompensas de precisión y recall de comandos y parámetros sobre el AST.

## Capacidades

- Generación de código, específicamente scripts de PowerShell.
- Generación aumentada por recuperación (RAG) con tres fuentes documentales.
- Razonamiento multi-paso dentro del pipeline PSMITH (recuperación, borrador, verificación).
- Cumplimiento de esquema de API v2.3 de PowerShell y comprobaciones de AST.
- Generación de texto conversacional (pipeline `text-generation`).
- Decodificación con beam search (`num_beams = 5`) con verificación ASTBeam5 offline.
- No se documentan capacidades de visión, audio ni tool calling explícito.

## Casos de uso

- Generación de scripts de PowerShell en entornos de administración: el modelo produce scripts válidos sintácticamente gracias al entrenamiento con comprobaciones AST de PowerShell 7.4, reduciendo errores de parseo antes de la revisión humana.
- Pipelines RAG de documentación interna: el adaptador está entrenado para integrar tres fuentes documentales simultáneas y generar código que respeta el esquema de API v2.3, adecuado para asistentes que consultan manuales y ejemplos de código.
- Automatización de tareas de administración de sistemas: el modelo genera comandos y parámetros verificados estáticamente, útil como borrador en flujos donde la ejecución se valida después por un humano o por un motor de políticas.
- Evaluación y benchmarking de modelos de código: la ficha y el repositorio incluyen métricas detalladas de F1(P,R), FULL_MATCH y Micro/Macro F1, lo que permite usar el adaptador como referencia en experimentos de RLVR sobre PowerShell.
- Asistentes de documentación técnica: el modelo puede redactar ejemplos de uso de comandos y parámetros coherentes con el esquema v2.3, útil para generar fragmentos de documentación.
- Investigación en post-entrenamiento verificable: el adaptador sirve como caso de estudio reproducible de GRPO/GDPO con recompensas verificables estáticamente, con hiperparámetros y dataset documentados.
- Generación de código en entornos con restricciones de ejecución: al entrenarse con `script_executed = False`, el modelo está orientado a escenarios donde no se puede ejecutar el script durante la generación.

## Benchmarks y rendimiento

Resultados en el test `PSStrikes` (N = 113, `script_executed = False`) con perfil de decodificación `fair-beam5-v2` (`num_beams = 5`, `max_new_tokens = 256`, `do_sample = False`) y verificación ASTBeam5 offline:

| Configuracion | HFG (P2.4) | HFG v2.3 | Composite | Static F1(P,R) | FULL_MATCH (LLM-Judge) | FULL+PART | Micro F1 | Macro F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S7-v3 + raft-v3 (ASTBeam5, P3 Baseline) | 89,38% | 92,04% | 0,7543 | 0,5814 | 69,91% (79/113) | 93,81% | 87,72% | 86,05% |
| S7-v3 + rlvr-v4 (ASTBeam5) | 89,38% | 92,04% | 0,7635 | 0,6004 | 71,68% (81/113) | 93,81% | 87,89% | 86,37% |
| S7-v4.2 + rlvr-v4 (ASTBeam5, docs-only draft) | 89,38% | 93,81% | 0,7554 | 0,5813 | 67,26% (76/113) | 95,58% (WRONG=5) | 88,63% | 86,65% |
| S7-v4.3 + rlvr-v4 (ASTBeam5, true 3-source) | 91,15% | 93,81% | 0,7444 | 0,5678 | 71,68% (81/113) | 94,69% (WRONG=6) | 88,67% | 86,61% |

La ganancia de Static F1(P,R) frente a la línea base S7-v3 es de +1,90 pp con IC del 95% [+0,0026, +0,0412]. En la selección de dev (N = 113), el step 80 se eligió por mayor Composite (0,69955 -> 0,70764), HFG v2.3 del 69,03% al 70,80% y r_ast de 0,8354 a 0,8553. El entrenamiento se detuvo temprano en el step 120 de 121.

## Requisitos de hardware

- VRAM estimada: el modelo base se carga en 4 bits NF4 con doble cuantizacion, por lo que la inferencia requiere aproximadamente 5-6 GB de VRAM para el modelo base más el adaptador (estimacion orientativa; no se proporciona cifra oficial).
- GPU recomendadas: no se especifican en la información. El modelo base Qwen2.5-Coder-7B en 4 bits es compatible con GPUs consumer de 8 GB o más.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090).
- Opciones de despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`) es el método documentado. Para beam search (`num_beams > 1`) se indica no envolver con `FastLanguageModel.for_inference()` de Unsloth. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `psmith-qwen2.5-coder-7b-rlvr-v4` | 7B (base) + adaptador LoRA | no disponible | no disponible | Especializado en PowerShell y RAG de 3 fuentes; Composite 0,7635 en PSStrikes |
| `ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3` | 7B (base) + adaptador LoRA | no disponible | no disponible | Versión previa (Auto-RAFT v3); línea base S7-v3 + raft-v3 con Composite 0,7543 |
| `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit` | 7B | no disponible | no disponible | Modelo base sin especialización en PowerShell; referencia de partida |

No se dispone de datos de benchmarks de los modelos alternativos fuera del entorno PSStrikes, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para generación de PowerShell en el pipeline PSMITH; su rendimiento fuera de ese dominio no está evaluado.
- Idioma: solo se declara inglés (`en`); no hay soporte multilingüe documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario verificar la licencia del modelo base Qwen2.5-Coder-7B-Instruct y del adaptador antes de usarlo en producción.
- Riesgo de alucinación: aunque las recompensas verifican sintaxis y esquema de API, el modelo puede generar comandos o parámetros semánticamente incorrectos; las métricas FULL_MATCH rondan el 71,68%.
- Dependencia del pipeline: los resultados dependen del perfil de decodificación `fair-beam5-v2` y de la verificación ASTBeam5; cambiar la configuración de decodificación puede alterar el rendimiento.
- Restricción de ejecución: el entrenamiento se realizó con `script_executed = False`; no hay garantía de que los scripts generados funcionen en ejecución real sin revisión.
- Tamaño del conjunto de evaluación: N = 113 en el test PSStrikes, lo que limita la significancia estadística de las diferencias reportadas.
- Repositorio con pocas descargas (28) y sin likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-rlvr-v4
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Adaptador previo (Auto-RAFT v3): https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
