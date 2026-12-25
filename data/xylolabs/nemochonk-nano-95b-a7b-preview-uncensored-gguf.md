# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin los filtros de rechazo habituales) del modelo Mistral 5 Nano Preview, desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. El modelo original es un Mixture-of-Experts (MoE) de 95.200 millones de parametros totales con solo 6.700 millones activos por token, lo que permite servir un modelo de clase frontier en una unica GPU H100 o H200.

La relevancia de esta publicacion reside en dos factores: primero, ofrece cuantizaciones GGUF calibradas con imatrix que van desde MXFP4_MOE (53,38 GB) hasta IQ1_S (21,53 GB), permitiendo ejecutar un modelo de 95B en hardware consumer o en configuraciones de VRAM muy reducida; segundo, elimina los mecanismos de rechazo del modelo base, lo que interesa a investigadores que necesitan evaluar el comportamiento sin restricciones de alineacion. El modelo conserva la ventana de contexto de 1M tokens del base y el soporte multimodal texto e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con componentes de atencion y SSM segun la model card |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (expertos MoE); atencion, SSM, proyecciones latentes y embeddings en Q8_0 a Q5_K |
| Idiomas soportados | Aproximadamente 50 segun la model card del modelo base; no disponible el listado detallado |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp), dividido en shards en las cuantizaciones mayores |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k tokens |
| Precisión de referencia | MXFP4 + BF16 |
| Modos de razonamiento | reasoning_effort: low, high (por defecto), max |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano Preview es un MoE con 95,2B parametros totales y 6,7B activos, disenado para mantener un coste de inferencia bajo en cargas de alta concurrencia. Segun la model card, la arquitectura combina mecanismos de atencion con modulos SSM (state space models), y las cuantizaciones GGUF preservan las capas de atencion, SSM, proyecciones latentes y embeddings en precision alta (Q8_0 a Q5_K) mientras comprimen los expertos MoE en rangos que van desde MXFP4_MOE hasta IQ1_S. Fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition.

El proceso de "abliteration" (variante Uncensored) elimina los comportamientos de rechazo del modelo base, lo que introduce degradaciones medibles: en MMLU (5-shot) la precision pasa de 83,43% a 81,61% (-1,82 pp), en GSM8K estricto de 93,86% a 92,65% (-1,21 pp) y en GSM8K flexible de 91,51% a 81,73% (-9,78 pp). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con esfuerzo de razonamiento ajustable (low, high, max).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generacion de codigo y asistencia en tareas de programacion.
- Traduccion y comprension en aproximadamente 50 idiomas.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones de agente prolongadas.
- Compatibilidad con llama.cpp, incluido tool calling a traves de plantilla Jinja (`--jinja --chat-template-file chat_template.jinja`).
- Modo de razonamiento con etiquetas think (el archivo GGUF no incluye plantilla de chat; es obligatorio cargar chat_template.jinja para que las respuestas terminen correctamente).
- Variante sin restricciones de rechazo (abliterated/uncensored), orientada a investigacion.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentacion de soporte adjunta sin truncar informacion.
- Copilotos de codigo en produccion: los 6,7B parametros activos reducen el coste por token en volumen alto, y el soporte de tool calling permite integrarlo en pipelines de CI/CD y agentes de codigo.
- Procesamiento de documentos largos: analisis de informes, contratos o expedientes de cientos de miles de tokens en una sola pasada gracias a la ventana de 1M.
- Traduccion multilingue: cubre aproximadamente 50 idiomas, adecuado para plataformas de contenido internacional.
- Analisis de imagenes con salida de texto: descripcion de capturas, extraccion de informacion de diagramas o documentos escaneados en flujos de trabajo de agente.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, con metricas de degradacion conocidas.
- Despliegue en hardware limitado: las cuantizaciones IQ1_S (21,53 GB) e IQ2_XXS (28,21 GB) permiten ejecutar el modelo en GPU consumer de 24 GB o en configuraciones multi-GPU economicas, a costa de mayor divergencia (KL de 1,14 y 0,54 respectivamente).

## Benchmarks y rendimiento

Datos de la model card, evaluados sobre los archivos MXFP4_MOE con decodificacion greedy (temperature=0), reasoning_effort="low", etiquetas think cerradas y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Calidad por cuantizacion medida con llama-perplexity (160x512 tokens sobre WikiText-2, Mistral v15 chat y texto held-out) frente a la referencia MXFP4 + BF16:

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 53,38 GB | 4,49 | 0,04279 | 91,78% | 7/7 |
| Q3_K_XL | 45,53 GB | 3,83 | 0,06522 | 89,81% | 7/7 |
| IQ3_XXS | 40,60 GB | 3,41 | 0,09622 | 87,75% | 7/7 |
| IQ2_XS | 32,44 GB | 2,73 | 0,35171 | 76,59% | 7/7 |
| IQ2_XXS | 28,21 GB | 2,37 | 0,53645 | 71,01% | 7/7 |
| IQ1_M | 24,74 GB | 2,08 | 0,83815 | 64,46% | 5/7 |
| IQ1_S | 21,53 GB | 1,81 | 1,13719 | 58,99% | 5/7 |

## Requisitos de hardware

- Modelo base sin cuantizar: 1x H100 o 1x H200 (FP8/MXFP4) segun la model card.
- MXFP4_MOE (53,38 GB): requiere al menos dos GPU de 48 GB (A6000, L40S) o una GPU de 80 GB (H100/H200/A100 80GB) segun overhead.
- Q3_K_XL (45,53 GB): una A100/H100 80 GB con margen amplio, o dos RTX 4090 (48 GB combinados con overhead justo).
- IQ3_XXS (40,60 GB): una GPU de 48 GB (L40S, RTX A6000) es posible con contexto reducido.
- IQ2_XS (32,44 GB) e IQ2_XXS (28,21 GB): adecuadas para una RTX 5090 de 32 GB o dos GPU de 24 GB; en una RTX 4090/3090 de 24 GB solo con offloading parcial.
- IQ1_M (24,74 GB) e IQ1_S (21,53 GB): disenadas para caber en una unica GPU consumer de 24 GB (RTX 4090, 3090) con contexto moderado.
- Despliegue: llama.cpp (b13439 o posterior), con llama-server; opciones de descarga via `hf download` y offload total con `-ngl 99`; el repo incluye plantilla chat_template.jinja y soporte para `-fit off -c 8192` como ejemplo de arranque.
- Throughput y latencia: no se han publicado cifras concretas de throughput o latencia en la informacion disponible; por arquitectura MoE con 6,7B activos se espera un coste de decodificacion cercano a un modelo denso de ~7B por token.
- El repo completo ocupa 246,4 GB; descargar solo la cuantizacion deseada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF en Hub | Abliterated; MMLU 81,61% en MXFP4_MOE |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos del modelo base | Referencia alineada; MMLU 83,43% |
| Modelos MoE abiertos de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible | No consta comparativa publicada en la informacion disponible |

Los datos de benchmarks comparativos con otros modelos de la misma categoria no estan disponibles en la informacion proporcionada; la unica comparacion publicada es frente al propio modelo base.

## Limitaciones y advertencias

- La variante Uncensored elimina los filtros de rechazo: puede generar contenido danino, ilegal o sensible; no es apta para uso en produccion orientado al publico sin moderacion adicional.
- Degradacion medible frente al base: -1,82 pp en MMLU, hasta -9,78 pp en GSM8K flex. El modelo es menos fiable en matematicas tras la abliteration.
- Riesgo de alucinacion presente como en cualquier LLM; la supresion de rechazos puede aumentar la confianza en respuestas incorrectas.
- Las cuantizaciones por debajo de 2,4 bpw (IQ2_XXS, IQ1_M, IQ1_S) divergen significativamente de la referencia: KL de 0,54 a 1,14 y Top-1 agreement inferior al 71%; no son recomendables para tareas exactas como matematicas o codigo.
- Los archivos GGUF no incluyen plantilla de chat: sin `--jinja --chat-template-file chat_template.jinja` las respuestas no terminan. Advertencia critica para despliegues automatizados.
- Licencia Mistral 5 Ecosystem Open-Weight: verificar terminos del archivo LICENSE.md antes de uso comercial, ya que restringe algunos usos y el etiquetado "other" del Hub implica condiciones distintas de las licencias permisivas estandar.
- Datos de entrenamiento, composicion del dataset, sesgos conocidos y evaluacion de seguridad de la variante abliterated: no disponibles en la informacion proporcionada.
- La model card del base indica que no esta disenado para diagnostico medico ni asesoria legal.
- Idiomas: aunque se mencionan aproximadamente 50 idiomas soportados, no hay evaluacion detallada por idioma disponible.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- chat_template.jinja: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/chat_template.jinja
- Licencia LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF/blob/main/LICENSE.md
- Repositorio Xylolabs Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
