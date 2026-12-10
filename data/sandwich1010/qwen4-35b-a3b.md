# sandwich1010/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo Mixture-of-Experts (MoE) de la familia Qwen4, disenado para inferencia eficiente: activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones, a los que se suman 20.000 millones de parametros de embedding n-gram y 2.000 millones del modulo de prediccion multi-token (MTP). El repositorio de Hugging Face, alojado por el usuario `sandwich1010`, contiene los pesos en formato Transformers y safetensors (113,7 GB).

La arquitectura Qwen4 combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un layout hibrido de 40 capas, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora ademas embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste computacional adicional, y un modulo MTP de una capa entrenado con multiples pasos para acelerar la generacion.

El modelo esta orientado a tareas agenticas de largo horizonte: flujos de trabajo de conocimiento profesional, desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales. Su pipeline declarado es `image-text-to-text`, por lo que admite entradas multimodales de imagen y texto. Es relevante ahora porque traslada las tecnicas del modelo insignia Qwen4-Max a la serie abierta, con una eficiencia de tokens mejorada y niveles de esfuerzo de razonamiento mas separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE, con codificador de vision |
| Parametros totales | 35B (activos: 3B) + 20B de embedding n-gram + 2B de MTP; total real en safetensors: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, un transformer causal hibrido de 40 capas con un layout de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128); el presupuesto de atencion es de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El embedding de tokens es de 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas insertados en la capa 2, lo que mejora la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de una capa entrenada con multiples pasos y se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales ni la calidad de salida. El modelo paso por preentrenamiento y postentrenamiento; la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento mas concisos y claramente separados entre niveles.
- Comprension y generacion multimodal imagen-texto (pipeline `image-text-to-text`), con evaluacion en el benchmark ChartoGraphy usando `min_pixels` de 4096×32×32.
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas en multiples pasos con menor numero de rondas de interaccion.
- Generacion de codigo orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interaccion y pensamiento mas conciso por ronda.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y trayectorias agenticas muy largas.
- Compatibilidad con motores de servicio de produccion (vLLM, SGLang, TokenSpeed) y con la API gestionada de Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (la API oficial menciona herramientas integradas, pero no se detalla en la model card).

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones e imagenes de referencia, gracias a su codificador de vision y a su capacidad de codigo orientada a entregables visuales.
- Modelado 3D y desarrollo de videojuegos: integrado en herramientas profesionales, puede producir scripts y assets procedurales en flujos de trabajo creativos de largo horizonte.
- Agentes autonomos de tareas prolongadas: su contexto de 1M tokens y su eficiencia de tokens permiten mantener trayectorias agenticas extensas con menos rondas y menor coste por tarea.
- Analisis de documentos e imagenes de gran extension: la ventana nativa de 1.048.576 tokens permite procesar manuales, informes o capturas sin truncamiento agresivo.
- Asistencia profesional de conocimiento: tareas de productividad industrial y profesional evaluadas en el benchmark interno Work360, como redaccion tecnica, resumen y extraccion estructurada.
- Despliegue self-hosted eficiente: con solo 3B parametros activos, es adecuado para servir en infraestructura propia con vLLM o SGLang, reduciendo coste de computo frente a modelos densos de tamano similar.
- Automatizacion de flujos con herramientas: aunque el tool calling no se detalla en la model card, la API oficial ofrece herramientas integradas, lo que sugiere su uso en pipelines de automatizacion.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no proporciona los valores numericos en texto. No se han publicado cifras concretas de benchmarks en la informacion disponible; los datos solo estan accesibles como imagen en la model card original.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parametros reales en safetensors, los pesos en precision completa (BF16) requieren aproximadamente 114 GB de VRAM; en FP8, unos 57 GB; en cuantizaciones de 4 bits, alrededor de 28-30 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: para BF16, multiples A100/H100 (por ejemplo, 2×H100 80 GB o 2×A100 80 GB); para FP8, una H100 80 GB o A100 80 GB puede ser suficiente segun el lote y el contexto.
- Cabe en GPU de consumo: con cuantizacion de 4 bits podria caber en una RTX 4090 (24 GB) de forma ajustada, aunque el contexto de 1M tokens y el codificador de vision incrementan la memoria de activaciones; no confirmado.
- Opciones de despliegue: vLLM, SGLang y TokenSpeed son los motores recomendados por el autor para produccion y alto throughput; Transformers para uso basico. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor indica que varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hibrido atencion lineal + dispersa, vision, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso para agentes de largo horizonte |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Precursor de la arquitectura Qwen4 citado en la model card |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria; la model card no incluye cifras textuales de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado por el autor; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en tareas de largo horizonte.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto nativo es de 1.048.576 tokens, pero el rendimiento mas alla de esa ventana no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (codificador de vision, tokenizer) y las politicas de Qwen Cloud si se usa la API.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicacion reciente o no verificada por la comunidad; el autor del repositorio (`sandwich1010`) no es el equipo oficial de Qwen, por lo que se recomienda validar la integridad de los pesos frente a la publicacion oficial.
- El modulo MTP se actualizo el 7 de diciembre de 2026; versiones anteriores del modulo pueden ofrecer menor velocidad de generacion.
- No se detalla el soporte de tool calling ni de agentes multi-paso en la model card, aunque la API oficial menciona herramientas integradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandwich1010/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
