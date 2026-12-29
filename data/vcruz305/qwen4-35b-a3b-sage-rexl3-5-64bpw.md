# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-5.64bpw es una cuantizacion de tipo EXL3/REXL3, realizada por el usuario vcruz305, del modelo multimodal Qwen4-35B-A3B de Qwen. El resultado pesa 5,64 bits por peso y ocupa unos 25,66 GiB (27,55 GB) en GPU, ademas de una tabla n-gram BF16 sin cuantizar de 38,15 GiB (40,96 GB) que reside en host o se transmite desde NVMe. Esta pensada para GPUs de 32 GB (RTX 5090), 48 GB (RTX 6000 Ada / L40S) y para una DGX Spark con contexto de hasta 1M de tokens.

La arquitectura subyacente es un MoE multimodal Qwen4MoeForConditionalGeneration (qwen4_moe) de 40 capas con atencion hibrida: 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion completa dispersa QSA. El MoE tiene 256 expertos enrutados con top-8 y un experto compartido; ademas incorpora un codificador de vision ViT y una cabeza MTP integrada para decodificacion especulativa. El modelo usa etiquetas think para razonamiento explicito.

Su relevancia practica es que permite ejecutar un modelo multimodal MoE de gran contexto en hardware de consumo de alta gama y en estaciones de 48 GB, con una fidelidad medida frente al checkpoint BF16 original de 94,95 % de acuerdo top-1 y una divergencia KL media de 0,0256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE hibrido de 40 capas (30 Gated DeltaNet + 10 QSA full attention), 256 expertos enrutados top-8 + 1 compartido, ViT multimodal, MTP y tabla n-gram PLE |
| Parametros totales | 35B de nombre en el base model; no se especifica el desglose exacto ("no disponible") |
| Parametros activos | 3B de nombre en el base model; no se especifica desglose ("no disponible") |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576 de forma nativa |
| Tipos de cuantizacion | EXL3 SAGE mixed-precision a 5,64 bpw (metodo parametrizado por tensores con distintos valores K); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards de tronco + mixer patch MTP + ngram_embedding.safetensors) |

## Arquitectura y entrenamiento

El modelo empaqueta la arquitectura Qwen4MoeForConditionalGeneration del checkpoint base Qwen/Qwen4-35B-A3B, de 40 capas. El tronco combina 30 capas de atencion lineal Gated DeltaNet, cuyo estado recurrente y de convolucion ocupa unos 0,10 GiB fijos por slot independientemente del contexto, con 10 capas de atencion completa dispersa QSA. La cache KV de esas 10 capas mas la capa MTP tiene `num_key_value_heads=2` y `head_dim=256`, con un plano de indice QSA de 704 B/token adicionales. El bloque MoE contiene 256 expertos enrutados con top-8 y un experto compartido. El modelo incluye un codificador de vision ViT, una cabeza MTP integrada para decodificacion especulativa y una tabla n-gram de embeddings PLE sin cuantizar en BF16. No se dispone de datos sobre corpus, numero de tokens de entrenamiento ni metodos de alineacion como RLHF o DPO.

La innovacion principal de este repositorio es la cuantizacion SAGE, un metodo de precision mixta propio del autor sobre EXL3. El autor indica que el metodo no esta publicado y que los tensores usan distintos valores K de EXL3. Sobre el BF16 original se midieron 94,95 % de acuerdo top-1 con decodificacion greedy y una divergencia KL media de 0,0256, calculadas con logits en float64 y vocabulario completo.

## Capacidades

- Generacion de texto conversacional con contexto muy largo (262K nativo, hasta 1M).
- Razonamiento multi-paso con etiquetas think integradas.
- Capacidad multimodal de image-text-to-text mediante el codificador de vision ViT.
- Decodificacion especulativa nativa con la cabeza MTP integrada; el recetario documentado tambien contempla DFlash2 como draft.
- Generacion de codigo y tareas tecnicas, segun las mediciones del autor en dominios de codigo y devops.
- MoE con 256 expertos y top-8 enrutados mas un experto compartido para eficiencia computacional.
- Atencion lineal Gated DeltaNet que reduce el estado recurrente a un coste fijo por slot.
- Multilingue sobre base principal en ingles.

## Casos de uso

- Analisis de repositorios y bases de codigo extensas: con ventana de hasta 262K o 1M tokens, el modelo puede recibir un repositorio parcial, archivos de configuracion y logs en un solo prompt. Las mediciones del autor muestran 193,6 tok/s en codigo con DFlash2, lo que lo hace viable en revisiones iterativas.
- Asistentes conversacionales de larga duracion: el estado recurrente de las capas Gated DeltaNet ocupa unos 0,10 GiB por slot y no crece con el contexto, por lo que conversaciones extensas con muchos turnos no inflan el estado del modelo. Es adecuado para soporte tecnico multi-turno.
- Documentacion y resumen de informes extensos: el contexto nativo de 262K cubre la mayoria de informes empresariales o文章 tecnicos sin fragmentar; la precision de 5,64 bpw mantiene una fidelidad de 94,95 % frente al BF16.
- Copiloto de terminal y scripting devops: las mediciones del autor dan 89,2 tok/s en dominios devops con DFlash2 t=0, suficiente para generacion y explicacion de comandos en flujos interactivos.
- Asistente multimodal en escritorio: el codificador ViT permite analizar capturas, diagramas o imagenes junto a texto, y el peso total de 25,66 GiB cabe en una RTX 5090 de 32 GB con contexto reducido.
- Procesamiento por lotes en estacion de 48 GB: con una RTX 6000 Ada o L40S se puede sostener 1M de contexto en Q4 o Q8, idoneo para indexacion semantica o clasificacion de corpus amplios.
- Servicio concurrente en DGX Spark: el recetario del autor reporta hasta 168,4 tok/s con concurrencia C=4 en DFlash2 t=0, util para un endpoint interno de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas estándar como MMLU, HumanEval o GSM8K. El autor solo publica metricas de fidelidad frente al checkpoint BF16 y velocidades de inferencia.

| Metrica | Valor |
|---|---|
| Acuerdo top-1 greedy | 94,95 % |
| KL divergencia media | 0,0256 |

Rendimiento medido en una DGX Spark (GB10) con KV BF16 de 262.144 tokens, SLOTS=4, tabla n-gram en ram:

| Modo | Codigo | Devops | Prosa | Prefill frio 12K / 67,5K | Concurrencia C=2 / C=4 |
|---|---:|---:|---:|---|---|
| DFlash2 (4,00 bpw, t=0) | 193,6 tok/s (max 193,8) | 89,2 tok/s | 87,5 tok/s | 2.502 / 2.304 tok/s | 128,5 / 168,4 tok/s |
| DFlash2 (4,00 bpw, t=1,0) | 183,8 tok/s (max 184,1) | 88,1 tok/s | 84,4 tok/s | no disponible | 127,5 / 166,5 tok/s |
| MTP integrado (t=0 / t=1,0) | 140,7 / 129,7 tok/s | 92,8 / 81,9 tok/s | 89,6 / 80,1 tok/s | no disponible | 116,8 / 144,4 tok/s (t=0) |
| Sin draft (t=0) | 58,7 tok/s | 58,9 tok/s | 58,9 tok/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM de pesos: 25,66 GiB (27,55 GB) con vision, o 24,82 GiB solo texto. Se suma una cache KV de 7.744 B/token en Q4, 12.012 B/token en Q8 y 23.232 B/token en FP16, mas unos 1,75 GiB fijos de estado GDN, scratch y runtime para un slot activo.
- Tabla n-gram: los 38,15 GiB (40,96 GB) de `ngram_embedding.safetensors` no consumen VRAM discreta por defecto; se transmiten desde NVMe o residen en RAM del host (64 GB o mas).
- GPU de 32 GB (RTX 5090, ~30,8 GiB utiles): maximo contexto estimado de ~459K en Q4 y ~295K en Q8; 524K solo texto en Q4. A 131K cabe incluso FP16 (30,2 GiB), y a 262K cabe Q8 (30,3 GiB) o Q4 (29,3 GiB).
- GPU de 48 GB (RTX 6000 Ada / L40S, ~46,5 GiB utiles): 1M completo en Q4 (35,0 GiB) o Q8 (39,1 GiB), y hasta ~840K en FP16.
- DGX Spark / 96 GB: 1M en FP16 (50,1 GiB), Q8 (39,1 GiB) o Q4.
- Despliegue: el modelo esta en formato EXL3, pensado para exllamav3, con recetario propio de serving en https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun las tablas anteriores en DGX Spark; el prefill frio alcanza 2.502 tok/s a 12K y 2.304 tok/s a 67,5K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Rendimiento/medicion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3 5.64bpw (este) | 35B total / 3B activos | 262K nativo, hasta 1M | EXL3 5,64 bpw | Apache-2.0 | 94,95 % top-1, KLD 0,0256 frente al BF16 |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B total / 3B activos | 262K nativo, hasta 1M | BF16 | Apache-2.0 | Referencia de fidelidad |
| Qwen4-35B-A3B con cuantizacion EXL3 4,00 bpw mencionada en el recetario (DFlash2) | 35B total / 3B activos | no especificado en la informacion | EXL3 4,00 bpw | no especificada | Se usa como draft en las mediciones de velocidad; fidelidad no disponible |

No se dispone en la informacion de comparativas con otros modelos de la misma categoria y no se inventan datos.

## Limitaciones y advertencias

- La cuantizacion a 5,64 bpw introduce una deriva de ~5 % en acuerdo top-1 y KLD media de 0,0256 frente al BF16; en tareas sensibles a precision exacta conviene validar con muestra propia.
- El metodo SAGE no esta publicado, por lo que no se puede auditar la tecnica de precision mixta ni reproducirla fuera del autor.
- El modelo esta pensado para exllamav3; otros runtimes pueden no soportar los tensores EXL3 o la tabla n-gram y la cabeza MTP.
- Los 38,15 GiB de tabla n-gram sin cuantizar añaden requisitos de almacenamiento y ancho de banda (NVMe o RAM de host) que no aparecen en la cifra de VRAM.
- La ventana de 1M exige GPUs de 48 GB o superiores en Q8/FP16; en 32 GB se limita a ~459K en Q4.
- El modelo base declara ingles y multilingue, pero no hay cobertura detallada por idioma; el rendimiento en castellano no esta medido.
- Licencia Apache-2.0 permite uso comercial, pero el modelo puede heredar sesgos y riesgo de alucinacion del checkpoint base, sin datos publicados sobre mitigaciones.
- El recuento de parametros procede del nombre del base model y no esta verificado; no se usa para inferir pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recetario de serving (DGX Spark y RTX 4090): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
