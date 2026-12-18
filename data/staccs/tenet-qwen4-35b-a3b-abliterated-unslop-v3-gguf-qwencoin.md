# staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin es una cuantizacion GGUF publicada por el usuario staccs sobre el modelo base Qwen/Qwen4-35B-A3B, a su vez derivado de una version "abliterated" y "unslop" de mr-andrey-isachenko (Tenet). El modelo es de tipo MoE (mixture of experts) segun los metadatos de la familia Qwen4MoeForConditionalGeneration, con soporte multimodal image-text-to-text y etiquetas que indican decodificacion especulativa (MTP) y uso en agentes con tool calling.

El repositorio se presenta como un "open bake" en estado inacabado: la propia model card reconoce que la construccion no ha pasado las pruebas de conformidad (gate en estado pending o fail) y que no se ha generado ningun token desde los checkpoints. La relevancia practica es limitada: no hay evidencia de que los pesos cuantizados funcionen correctamente, y la mayor parte de la informacion disponible describe trabajo pendiente mas que capacidades verificadas.

El repo ocupa 257.6 GB e incluye seis cuantizaciones GGUF (IQ3_M a Q8_0), lo que lo hace inutilizable en GPUs de consumo de 24 GB y solo viable en equipos con 36 GB o mas de VRAM o memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen4MoeForConditionalGeneration, model_type qwen4_moe) |
| Parametros totales | no disponible (el nombre sugiere 35B, dato sin verificar) |
| Parametros activos | no disponible (el nombre sugiere A3B, dato sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen4 MoE, con router aprendido sobre expertos y soporte de vision (pipeline image-text-to-text). Las etiquetas del repositorio mencionan MTP (multi-token prediction) y decodificacion especulativa, aunque no hay detalles tecnicos en la informacion disponible sobre el numero de capas, dimensiones, expertos o tokens de entrenamiento.

El modelo base fue modificado mediante tecnicas de "abliteration" (eliminacion de rechazos) y "unslop" (reduccion de respuestas genericas) por mr-andrey-isachenko. Sin embargo, la model card indica que la construccion actual no ha superado el gate de conformidad: la fila `forward-reads-circuit` figura como `fail` y el resto como `pending`. No hay datos sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational).
- Generacion de codigo (etiqueta coding).
- Uso en agentes y razonamiento multi-paso (etiqueta agentic).
- Tool calling / function calling (etiqueta tool-use).
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Decodificacion especulativa via MTP (etiqueta speculative-decoding).
- Multilingue limitado a ingles, chino y ruso.
- Comportamiento "abliterated": ausencia de rechazos en principio, aunque sin verificacion.

## Casos de uso

- Asistente de codigo en local: el modelo podria integrarse en flujos de autocompletado o revision de codigo mediante llama.cpp u Ollama, pero solo tras verificar que los pesos cargan y generan texto coherente, algo que la model card no confirma.
- Agente con tool calling: las etiquetas indican soporte de function calling, adecuado para pipelines de automatizacion, si bien la model card senala que no se ha detectado chat template ni slot nativo de herramientas upstream.
- Analisis de imagenes con texto: el pipeline image-text-to-text permitiria describir o extraer informacion de imagenes, aunque no hay ejemplos ni pruebas publicadas.
- Despliegue en hardware de 36 GB o superior: las cuantizaciones IQ3_M e IQ4_XS caben en 36 GB, lo que permitiria ejecucion local en estaciones de trabajo o en placas como Strix Halo de 128 GB.
- Experimentacion con modelos abliterated: util para investigadores que estudian el efecto de la abliteracion sobre el comportamiento del modelo, siempre que se documente que el estado del bake es incompleto.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece seis niveles de cuantizacion para comparar calidad y tamano, aunque sin benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (datos de la model card): IQ3_M 27.20 GiB totales; IQ4_XS 30.31 GiB; Q4_K_M 34.50 GiB; Q5_K_M 38.93 GiB; Q6_K 48.33 GiB; Q8_0 56.03 GiB.
- No cabe en GPU de consumo de 24 GB en ninguna cuantizacion.
- IQ3_M e IQ4_XS caben en 36 GB de VRAM; Q4_K_M y superiores requieren 128 GB (por ejemplo, Strix Halo).
- Opciones de despliegue: llama.cpp (>= b12971, PR #33626 con soporte nativo qwen4), builds HIP, Vulkan y Metal; Ollama, LM Studio y Jan aparecen como etiquetas.
- TensorFold (ROCm, MLX, MPS) esta en desarrollo con PRs abiertos y sin tokens generados desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin | no disponible (nombre sugiere 35B/A3B) | no disponible | apache-2.0 | bake incompleto, gate en pending/fail |
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre sugiere 35B/A3B) | no disponible | no disponible | modelo base upstream |
| mr-andrey-isachenko/Tenet-...-Abliterated-Unslop-v3 | no disponible | no disponible | no disponible | version abliterated previa a la cuantizacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio se declara explicitamente en estado "open bake": la fila `forward-reads-circuit` del gate figura como `fail` y las demas como `pending`; no se ha generado ningun token desde los checkpoints.
- La model card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos; no hay evidencia de que esas capacidades existan.
- No hay chat template upstream ni slot nativo de herramientas detectado, lo que complica el uso en produccion con tool calling.
- El modelo es "abliterated", lo que implica ausencia de mecanismos de rechazo y mayor riesgo de contenido inapropiado o danino.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados.
- Idiomas limitados a ingles, chino y ruso; no hay soporte declarado de castellano.
- La licencia apache-2.0 permite uso comercial, pero el estado inacabado del bake desaconseja cualquier despliegue en produccion.
- El repo ocupa 257.6 GB y ninguna cuantizacion cabe en GPU de 24 GB.
- Los enlaces de la busqueda web encontrados corresponden a un juego de cartas llamado STACCS, sin relacion con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DOI: https://doi.org/10.5281/zenodo.24705758
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (sin relacion tecnica con el modelo): https://fullstacc.fun
