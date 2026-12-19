# OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M

## Resumen

OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M es una cuantizacion JANG (perfil JANG_4M) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por OsaurusAI para ejecucion en Apple Silicon mediante el runtime Osaurus (vmlx-swift, version 1.0.24 o superior). El modelo base es un vision-language de tipo image-text-to-text con capacidades de razonamiento y tool use, y esta cuantizacion aplica GPTQ con calibracion Hessiana completa sobre las proyecciones MLP para reducir el peso a 23,07 GB (21,49 GiB) repartidos en 6 shards alineados.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion mixta y selectiva: mantiene atencion, embeddings y lm_head en 8 bits afines (grupo de 64), comprime las 52x3 proyecciones MLP a 4 bits con GPTQ calibrado y deja los 809 tensores de vision en BF16 sin perdida. El resultado son 6,20 bits por peso sobre 29,78B parametros en BF16 (sin contar el drafter), lo que permite desplegar un modelo de casi 30B con vision en hardware de Apple Silicon con memoria unificada.

La cuantizacion incluye ademas un drafter especulativo DFlash-2 en BF16 sin modificar, habilitando decodificacion especulativa en el runtime. La licencia es Apache-2.0, sujeta a la politica de uso upstream de Muse Glimmer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29,78B en BF16 (sin contar el drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG_4M: 8-bit affine g64 en atencion, embeddings y lm_head; 4-bit affine g64 con GPTQ full-Hessian en 52x3 proyecciones MLP; vision en BF16 sin perdida; 6,20 bits/peso |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 (sujeta a la politica de uso upstream de Muse Glimmer) |
| Formato de pesos | safetensors (layout MLX, jang_affine), 6 shards alineados, 23,07 GB (21,49 GiB) |

## Arquitectura y entrenamiento

El modelo base es un vision-language de arquitectura transformer con pipeline image-text-to-text, orientado a razonamiento y uso de herramientas. La cuantizacion JANG_4M se aplica sobre el checkpoint BF16 original con calibracion Hessiana completa (GPTQ) en las proyecciones MLP, grupo de cuantizacion de 64, mientras que atencion, embeddings y lm_head se mantienen en 8 bits afines para preservar precision en los tensores mas sensibles. Los 809 tensores del encoder de vision se conservan en BF16 sin perdida, de modo que la degradacion se concentra en las capas MLP.

El paquete incluye bajo `dflash2/` un drafter especulativo DFlash-2 en BF16 sin modificar, lo que permite decodificacion especulativa en el runtime Osaurus. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (multilingue).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y modo de pensamiento (etiquetas think segun los tags del modelo base).
- Uso de herramientas y function calling (tag tool-use).
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido.
- Ejecucion nativa en Apple Silicon a traves del runtime Osaurus / vmlx-swift.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo procesa imagenes y texto en una sola pasada, adecuado para analisis de capturas, documentos escaneados o diagramas sin salir del equipo.
- Atencion al cliente automatizada con contexto visual: permite gestionar conversaciones multi-turno donde el usuario adjunta imagenes (productos, errores, recibos) y el modelo responde con razonamiento y tool calling.
- Automatizacion de agentes con herramientas: los tags de tool-use y razonamiento multi-paso permiten orquestar llamadas a APIs y flujos de varios pasos desde el runtime Osaurus.
- Generacion y revision de codigo asistida por capturas: el modelo puede leer capturas de pantalla de errores o interfaces y proponer parches, integrable en flujos de desarrollo local.
- Analisis de documentos y formularios: extraccion de informacion de imagenes y texto combinados con salida estructurada mediante function calling.
- Prototipado de investigacion en vision-lenguaje: al ser una cuantizacion de 6,20 bits/peso con vision en BF16, sirve para experimentar con modelos de ~30B en estaciones de trabajo Apple sin GPU dedicada.
- Despliegue de bajo consumo en portatiles Mac: el tamano de 23,07 GB permite cargar el modelo en equipos con memoria unificada de 32 GB o superior, habilitando inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 23,07 GB (21,49 GiB) en pesos; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y el drafter.
- GPU recomendadas: exclusivamente Apple Silicon (tags apple-silicon, mlx); no hay soporte declarado para CUDA ni para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en consumer GPU: si, en Mac con chip Apple Silicon y 32 GB o mas de memoria unificada; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: runtime Osaurus 1.0.24 o superior (model_version 1) sobre vmlx-swift; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter DFlash-2 esta soportada por el runtime, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M | 29,78B BF16 de origen, 6,20 bits/peso | no disponible | safetensors MLX (JANG_4M) | Apache-2.0 | Hugging Face, runtime Osaurus |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,78B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas de vision-language ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una cuantizacion del modelo base, hereda los sesgos del checkpoint original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la cuantizacion a 4 bits en MLP puede incrementar ligeramente la deriva en tareas de precision.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara pero solo el ingles figura como idioma principal.
- Restricciones de licencia: Apache-2.0, pero sujeta a la politica de uso upstream de Muse Glimmer (`USAGE_POLICY.md`); revisar antes de uso comercial.
- Caveat de produccion: requiere el runtime Osaurus 1.0.24 o superior y Apple Silicon; el campo `inference: false` en la model card indica que no se garantiza inferencia generica fuera de ese runtime.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM; el tamano real del repo es 28,6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Osaurus: https://osaurus.ai
- Contacto: eric@osaurus.ai
- Politica de uso: `USAGE_POLICY.md` en el repositorio
- Licencia: `LICENSE` en el repositorio
