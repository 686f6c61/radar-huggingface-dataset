# pewdsiepie/Ajax-9B

## Resumen

Ajax-9B es un ajuste fino (finetune) de Qwen/Qwen3.5-9B orientado a tareas de agente y uso de herramientas (tool calling), publicado por el usuario pewdsiepie el 29 de diciembre de 2026. El modelo se ha entrenado específicamente para búsqueda web y tareas de agente de múltiples pasos, y está optimizado para ejecutarse junto al framework Odysseus, aunque expone una arquitectura estándar compatible con `transformers` y con endpoints de vLLM. Se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 19,8 GB, lo que coincide con pesos en precisión completa más un adaptador LoRA de aproximadamente 0,35 GB.

La propuesta técnica combina una ablación de pesos para eliminar rechazos, un modelo enrutador de herramientas de 0,8 B parámetros (Ajax-Router) que selecciona las 8 mejores herramientas en cada paso, un conjunto de datos sintético de 5.360 filas derivado de fuentes reales y resuelto por DeepSeek V4 Flash, tres rondas de LoRA y una etapa de GRPO con 336 tareas y 8 intentos cada una. El resultado, según la model card, mejora de forma notable los benchmarks de agente respecto a la base en Odysseus: GAIA sube de 39,7 a 54,7, BrowseComp de 13,0 a 31,0 y WideSearch (item F1) de 44,3 a 51,3. La model card no detalla la arquitectura interna ni el contexto efectivo del backbone Qwen3.5-9B más allá de los parámetros de despliegue mostrados en el comando de vLLM (contexto máximo configurado de 262.144 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-9B; finetune); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible (el tamaño del repo es de 19,8 GB; la model card indica 19,3 GB para la versión completa, sin desglose de parámetros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (valor configurado en el comando de vLLM de la model card) |
| Tipos de cuantizacion | Full precision (bfloat16), GPTQ Int4 (74 capas sensibles en 16-bit), GGUF (5,8 GB y 9,8 GB), MLX 4-bit y MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio `transformers`); variantes GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (relación `finetune`). Sobre esa base se aplicó una ablación de pesos que eliminó los rechazos del modelo, con una divergencia KL de 0,042 sobre prompts inocuos según la model card. El entrenamiento se construyó a partir de un conjunto sintético de 5.360 filas generadas desde fuentes reales con respuestas derivadas por código; DeepSeek V4 Flash resolvió el 98 % de las filas y solo se conservaron las ejecuciones correctas. El ajuste se realizó con tres rondas de LoRA (LLaMA-Factory) seguidas de una fase de GRPO con 336 tareas y 8 intentos por tarea, recompensando las respuestas correctas. Incluye un adaptador LoRA de 0,35 GB que forma parte del despliegue y un modelo enrutador de herramientas de 0,8 B parámetros (Ajax-Router, basado en Qwen 3.5 0.8B) que expone al modelo de 9 B las 8 herramientas más adecuadas en cada paso.

El comando de despliegue de la model card indica soporte de decodificación especulativa mediante MTP (multi-token prediction) con 2 tokens especulativos, atención con backend TRITON_ATTN, backend de prefill GDN en Triton (propio de atenciones lineales del backbone), caché KV en fp8 y prefix caching. El parser de tool calls es `qwen3_coder` con `--enable-auto-tool-choice`, lo que confirma soporte nativo de function calling en el servidor. No se detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de múltiples pasos y uso de herramientas (tool calling / function calling) con parser `qwen3_coder`.
- Comportamiento de agente para tareas que requieren planificación y selección dinámica de herramientas, apoyado por el Ajax-Router de 0,8 B.
- Búsqueda web integrada en flujos de agente (evaluada en BrowseComp, GAIA y WideSearch).
- Entrada de imagen y texto (`image-text-to-text` en la metadata de Hugging Face), heredada de la base Qwen3.5-9B.
- Capacidades multilingües: no documentadas en la model card ni en la metadata; no disponibles.
- Modo de razonamiento o etiquetas think: no documentado de forma explícita; la metadata no lo indica.
- Capacidades de audio: no documentadas.
- Alineación de rechazos eliminada mediante edición de pesos (comportamiento intencionado, no una capacidad funcional adicional).

## Casos de uso

- Agentes de búsqueda web autónomos: el modelo integra la selección de herramientas mediante el Ajax-Router de 0,8 B y fue entrenado con tareas de búsqueda reales; los resultados reportados en BrowseComp (31,0) y WideSearch (item F1, 51,3) lo hacen adecuado para flujos de investigación de varios pasos con recuperación de fuentes.
- Asistentes de investigación y respuestas con citación: la combinación de contexto configurado de 262.144 tokens y parser de herramientas permite mantener historiales largos de búsqueda y recuperación de evidencia dentro de Odysseuss o de un servidor vLLM compatible.
- Automatización de tareas en entornos tipo GAIA: con 54,7 en GAIA, el modelo está pensado para orquestar herramientas heterogéneas (APIs, shell, navegador) en tareas de agente de varios pasos.
- Generación de código asistida en flujos de agentes: el parser `qwen3_coder` permite emitir llamadas a funciones de forma estructurada en pipelines de desarrollo, con soporte de tool calling activado en vLLM.
- Despliegue en equipos de desarrollo con una sola GPU de 48 GB: la versión completa de 19,3 GB (más el adaptador de 0,35 GB) cabe en tarjetas de 48 GB, por lo que se puede usar como backend de agente en entornos de I+D con una única GPU.
- Inferencia local en Mac: las variantes MLX 4-bit (7,5 GB) y MLX 8-bit (10,4 GB) y las GGUF (5,8 o 9,8 GB) permiten ejecutar el modelo en Apple Silicon y en tarjetas de menor capacidad mediante llama.cpp.
- Evaluación y desarrollo de agentes: dado que la model card proporciona el comando exacto de vLLM 0.36.0 con `--enable-prefix-caching` y decodificación especulativa MTP, es un punto de partida reproducible para experimentos con agentes de múltiples pasos.
- Procesamiento de documento con imagen y texto: la pipeline `image-text-to-text` permite incorporar capturas o diagramas dentro de los flujos de agente; no obstante, la model card no describe el entrenamiento específico de visión.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Base en OpenClaw | Base en Odysseus | Ajax 9B | Ajax 4-bit |
|---|---|---|---|---|
| GAIA | 26,2 | 39,7 | 54,7 | 52,2 |
| BrowseComp | 8,0 | 13,0 | 31,0 | 35,3 |
| WideSearch (item F1) | 32,3 | 44,3 | 51,3 | 49,3 |

La model card aclara que «Base» es Qwen 3.5 9B con rechazos eliminados y sin entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB de pesos más el adaptador de 0,35 GB, más caché KV (configurada en fp8) y overhead; la model card indica una tarjeta de 48 GB para la versión completa.
- VRAM estimada para variantes cuantizadas: GPTQ Int4 (11,9 GB), GGUF (5,8 GB o 9,8 GB), MLX 4-bit (7,5 GB), MLX 8-bit (10,4 GB).
- GPU recomendadas: tarjetas de 48 GB para la versión completa; tarjetas NVIDIA para la variante GPTQ Int4; Apple Silicon con MLX para las variantes MLX.
- Cabe en GPU de consumo en las variantes cuantizadas si la VRAM efectiva supera el tamaño indicado (por ejemplo, GGUF de 5,8 GB o GPTQ Int4 de 11,9 GB); la model card no enumera modelos concretos de GPU de consumo.
- Opciones de despliegue: vLLM 0.36.0 (comando proporcionado en la model card, con miniaturizador FlashInfer desactivado mediante `VLLM_USE_FLASHINFER_SAMPLER=0`), llama.cpp (GGUF), MLX (Apple) y, mediante Cookbook, el framework Odysseus, que gestiona también el router.
- El comando de vLLM utiliza CUDA graphs implícitos con backend TRITON_ATTN, `gpu-memory-utilization 0.80`, `max-num-seqs 8`, `max-model-len 262144`, prefix caching y decodificación especulativa MTP con 2 tokens.
- Latencia y throughput: no disponibles en la model card. No se han publicado métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ajax-9B (este modelo) | 9B (base Qwen3.5-9B) | 262.144 tokens (configurado en vLLM) | Finetune de agente y búsqueda web con router de herramientas | apache-2.0 | Hugging Face: full, GPTQ Int4, GGUF, MLX |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en la ficha | Modelo base multilingüe con visión; en GAIA 39,7 y BrowseComp 13,0 con Odysseus según la tabla de Ajax | no disponible en la información | Hugging Face |
| Ajax-Router | 0,8B | no disponible | Enrutador de herramientas del sistema Ajax | no disponible en la información | Hugging Face |

Comparación numérica con modelos alternativos de la misma categoría: no disponible en la información proporcionada. La única comparación referenciada es la base Qwen3.5-9B sin entrenamiento, cuyos resultados aparecen en la tabla de benchmarks (GAIA 39,7 frente a 54,7; BrowseComp 13,0 frente a 31,0; WideSearch 44,3 frente a 51,3).

## Limitaciones y advertencias

- Alucinación: no se han publicado evaluaciones específicas de tasa de alucinación en la model card. El uso intensivo de búsqueda y herramientas en el entrenamiento reduce el riesgo en tareas web, pero no lo elimina en preguntas cerradas.
- Sesgos conocidos: no documentados. La base Qwen3.5-9B no desglosa sesgos en la información disponible, y el dataset sintético proviene de DeepSeek V4 Flash, lo que puede introducir los sesgos del modelo profesor.
- La edición de pesos para eliminar rechazos (divergencia KL de 0,042 en prompts inocuos) implica que el modelo no aplicará políticas de seguridad estándar; es responsabilidad del operador añadir filtros o moderación externa en producción.
- Idiomas: la model card no documenta el conjunto de idiomas soportados ni la calidad por idioma. Para uso fuera del inglés conviene evaluar antes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia de Qwen/Qwen3.5-9B y de los componentes auxiliares (Ajax-Router, adaptador LoRA) porque la model card no adjunta una compilación de licencias.
- Dependencia del ecosistema: el mejor rendimiento se reporta dentro de Odysseus con el router de 0,8 B; la model card no mide el modelo sin el router ni sin Odysseus, por lo que los resultados pueden degradarse fuera de ese stack.
- Versión de vLLM: la model card advierte de que versiones anteriores a 0.36.0 pueden «perder el prompt» con el comando recomendado.
- El modelo está pensado para flujos de agente con llamadas a herramientas. Su uso fuera de ellos (por ejemplo, generación de texto libre) no está evaluado.
- El tamaño del repositorio (19,8 GB) y el repositorio de pesos completos requieren planificación de almacenamiento y de VRAM; las variantes cuantizadas reducen el requisito pero pueden alterar el rendimiento en tareas de agente (Ajax 4-bit: GAIA 52,2, BrowseComp 35,3, WideSearch 49,3).
- No hay datos sobre puntos de corte de entrenamiento, por lo que el conocimiento del modelo no está acotado temporalmente en la documentación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pewdsiepie/Ajax-9B
- Versión cuantizada GPTQ Int4: https://huggingface.co/pewdsiepie/Ajax-9B-GPTQ-Int4
- Versión GGUF: https://huggingface.co/pewdsiepie/Ajax-9B-GGUF
- Versión MLX 4-bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/pewdsiepie/Ajax-9B-MLX-8bit
- Modelo enrutador: https://huggingface.co/pewdsiepie/Ajax-Router
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base del router: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Framework Odysseus: https://github.com/odysseus-dev/odysseus
- LLaMA-Factory (entrenamiento LoRA): https://github.com/hiyouga/LLaMA-Factory
- llm-compressor (cuantización 4-bit): https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX: https://github.com/ml-explore/mlx
- Repositorio de Jeff (base del router): https://github.com/firelex/jeff
- Heretic (eliminación de rechazos, versión ARA): no se proporciona enlace en la información disponible.
- DeepSeek V4 Flash (modelo profesor): no se proporciona enlace en la información disponible.
