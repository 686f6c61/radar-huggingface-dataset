# RXieT/Qwen4-35B-A3B-Agentic387-Spellbreak-NInfer

## Resumen

Qwen4-35B-A3B-Agentic387-Spellbreak-NInfer es un artefacto de inferencia en un solo fichero (formato NInfer v4) que empaqueta el modelo MoE Qwen4-35B-A3B de Alibaba Qwen, afinado por nerkyor (Agentic387) y fusionado con un LoRA de "uncensoring" de spellbreak que solo afecta a proyecciones de atencion y Gated DeltaNet. El resultado es un modelo de texto e imagen con cuantizacion UD-IQ4_XS, pensado para caber en una GPU NVIDIA L4 de 24 GB (22,5 GiB con ECC) sin descargar expertos a disco. El problema que resuelve es el despliegue de un MoE de 35B con vision, MTP especulativo y contexto de 131K en hardware de gama media profesional, manteniendo la calidad del master BF16 en las proyecciones modificadas. Es relevante ahora porque el autor publica un procedimiento reproducible de mezcla en FP32 de un LoRA sobre un artefacto de inferencia ya cuantizado, una practica poco documentada y de interes para quien despliega modelos abiertos en produccion con presupuestos de VRAM ajustados. El repo pesa 33,1 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 256 expertos por capa, 40 capas, hibrida: 30 capas con Gated DeltaNet (GDN) y 10 capas de atencion completa; torre de vision BF16; bloque MTP (multi-token prediction) integrado |
| Parametros totales | 35B (A3B, segun ID y tag del modelo) |
| Parametros activos | 3B (A3B, segun ID y tag del modelo) |
| Longitud de contexto | 131.072 tokens (max-context configurado en el ejemplo; encabezado de propuesta de 131K) |
| Tipos de cuantizacion | UD-IQ4_XS (MoE, calibrada con imatrix), Q6_K (embedding y head de salida), Q8_0 (hyper-connections y las 100 proyecciones de atencion/GDN fusionadas), IQ4_NL (tabla PLE/N-gram de 11,5 GB), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v4 de un solo fichero (`Qwen4-35B-A3B-Agentic387-Spellbreak-UD-IQ4_XS.ninfer`); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un Mixture of Experts de 40 capas y 256 expertos, con 3B parametros activos. La capa se alterna entre 30 capas de Gated DeltaNet (un mecanismo de estado lineal con compuertas, tipo SSM/linear attention) y 10 capas de atencion completa; esta mezcla reduce el coste del cache KV en contexto largo. Encima se aplica el post-training Agentic387 de nerkyor, orientado a tareas de agente, y un bloque MTP para decodificacion especulativa, ademas de una torre de vision en BF16 y una tabla PLE/N-gram de 11,5 GB para compresion de embeddings. El procedimiento de mezcla consistio en fusionar 100 matrices (proyecciones `in_proj_qkv` y `out_proj` de las 30 capas GDN, y `q,k,v,o_proj` de las 10 capas de atencion) desde el master BF16 de Agentic387 en FP32, con la formula `W_bf16 + (alpha/r) * B @ A`, y cuantizar el resultado a `gguf_q8_0`; `in_proj_z` se re-cuantizo igual para conservar los kernels fusionados `[q,k,v,z]`. Los 256 expertos IQ4_XS, el embedding/head Q6_K, las hyper-connections Q8_0 y la torre de vision se conservaron byte a byte. El LoRA origen es de tipo `zerosft_ipo`, sin modificar expertos. No se publican cifras de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modo agente (post-training Agentic387).
- Entrada multimodal de imagen y texto (`pipeline: image-text-to-text`, torre de vision BF16).
- Tool calling y uso como agente multi-paso, segun el linaje Agentic387.
- Decodificacion especulativa integrada via bloque MTP (multi-token prediction) y lookups N-gram.
- Contexto de hasta 131.072 tokens, con KV cache en fp8 segun la configuracion recomendada.
- Modo "uncensored" parcial: los LoRA intervienen solo en atencion y GDN, no en expertos.
- Capacidades multilingues: no disponibles (la model card no declara lista de idiomas).
- No se documenta soporte de audio ni de salida multimodal.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 131K tokens de historial, encajables en una L4 con expertos en GPU y tabla PLE en RAM del host.
- Agentes de automatizacion de escritorio o navegador: el post-training Agentic387 y el bloque MTP estan orientados a bucles multi-paso; `--spec mtp --draft-tokens 2` reduce la latencia por token sin salir de 24 GB.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite pasar capturas, formularios o graficos junto al texto; `--vision-residency overlay` evita mantenerla residente.
- Generacion y revision de codigo en CI/CD: el contexto largo permite cargar repositorios pequenos o diffs extensos y emitir cambios dentro de un pipeline que expone `ninfer-serve` por localhost.
- Investigacion en flujos de trabajo sin filtros editoriales: la variante Spellbreak elimina las restricciones de rechazo afinadas en las proyecciones de atencion, util para estudiar comportamiento en dominios sensibles (con las advertencias legales y eticas pertinentes).
- Servicio de inferencia con concurrencia baja en una sola GPU: `--max-concurrency 1` y KV en fp8 permiten servir una instancia dedicada en NVIDIA L4 para equipos o prototipos.
- Evaluacion comparativa de cuantizaciones: el fichero preserva byte a byte los pesos base y permite medir el efecto de la mezcla LoRA en Q8_0 frente a un GGUF de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: ~19 GiB de pesos en GPU con `--ple-placement host`, que mantiene la tabla PLE/N-gram de 11,5 GB en RAM del host; el repo ocupa 33,1 GB en disco.
- GPU objetivo: NVIDIA L4 de 24 GB (22,5 GiB con ECC), "sweet spot" declarado por el autor, con margen para KV cache largo y decodificacion especulativa.
- No se documenta su ajuste en GPU de consumo (RTX 4090 de 24 GB no aparece probada); con el mismo esquema de residencia en host seria esperable a priori, pero no esta verificado en la informacion disponible.
- Motor de inferencia: `ninfer-serve` (libreria NInfer v4, converter `iamwavecut/ninfer-all`); no se ofrece GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM y TGI no son aplicables sin reconversion.
- Opciones recomendadas en la card: `--embedding-residency host`, `--kv-dtype fp8`, `--fast-prefill-kernel`, `--cuda-graph`, `--spec mtp --draft-tokens 2`, `--lookup-ngram 4`, `--gumbel-sampling`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RXieT/Qwen4-35B-A3B-Agentic387-Spellbreak-NInfer | 35B totales / 3B activos | 131.072 | NInfer v4 (UD-IQ4_XS) | Apache-2.0 | Fusion de Agentic387 + LoRA Spellbreak; multimodal; MTP |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors (master) | Apache-2.0 | Modelo base sin post-training agentico ni LoRA |
| nerkyor/Qwen4-35B-A3B-Agentic387 | 35B / 3B | no disponible | UD-IQ4_XS (master BF16 referenciado) | Apache-2.0 | Post-training agentico; sin LoRA de uncensoring |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B / 3B | no disponible | LoRA sobre base | Apache-2.0 | LoRA `zerosft_ipo` en atencion y GDN; sin post-training agentico |

Los datos de contexto y rendimiento de los modelos comparables no figuran en la informacion proporcionada; se indica "no disponible" en lugar de estimar.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes y creado horas antes de esta ficha: sin validacion comunitaria ni evaluaciones publicas.
- El "uncensoring" reduce las negativas aprendidas en atencion/GDN; puede aumentar la generacion de contenido sensible y debe filtrarse en produccion.
- Riesgo de alucinacion propio de modelos de 3B parametros activos, especialmente en tareas de agente con muchos pasos; conviene verificar acciones antes de ejecutarlas.
- La cuantizacion UD-IQ4_XS afecta a todos los expertos MoE y puede degradar tareas de razonamiento matematico fino frente al master BF16.
- Dependencia de un motor propietario (NInfer v4 / `ninfer-serve`); no hay GGUF ni safetensors en el repo, lo que limita la portabilidad a otras herramientas.
- Requiere 11,5 GB adicionales de RAM del host si se usa `--ple-placement host`; el consumo total del sistema no es 19 GiB.
- Licencia Apache-2.0 en todos los componentes citados (base, Agentic387 y LoRA), pero el propio modelo advertiza que la mezcla modifica el comportamiento de seguridad respecto al base; revisar condiciones de uso antes de comercializar.
- Idiomas soportados no declarados; el rendimiento multilingue no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/RXieT/Qwen4-35B-A3B-Agentic387-Spellbreak-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Post-training Agentic387: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- LoRA Spellbreak: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Motor de inferencia (referenciado): https://github.com/iamwavecut/ninfer-all
- Paper, blog y demo: no disponibles en la informacion proporcionada.
