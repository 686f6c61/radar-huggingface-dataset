# RXieT/Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer

## Resumen

Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer es un artefacto single-file en formato NInfer v4 que combina tres linajes derivados del modelo base meta-models/Muse-Glimmer-1.5-30B: un master afinado para codigo y razonamiento eficiente (nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink), un LoRA de solo atencion sin censura (spellbreak/Muse-Glimmer-1.5-30B-uncensored) y una torre de vision cuantizada tomada de la variante NVFP4 del modelo base. El resultado es un unico archivo de unos 20,6 GB pensado para servir con el motor NInfer en GPU de 16 y 24 GB.

Su interes radica en que consolida en un solo binario una cuantizacion mixta (imatrix MLP en Q3_LynnStyle, tabla de tokens en BF16, cabeza de salida en Q6_K, drafter DFlash-2 en Q4_K_M y torre de vision en MXFP8/NVFP4) junto con 208 proyecciones de auto-atencion fusionadas y re-cuantizadas a gguf_q8_0, de modo que la fusion del LoRA no degrade el resultado frente al modelo original. Ademas incorpora el pipeline image-text-to-text, capacidades de codigo y decodificacion especulativa integrada en el propio formato.

Tiene 0 descargas y 0 likes en el momento de la consulta y se publico el 24 de diciembre de 2026, por lo que debe tratarse como un artefacto experimental de la comunidad antes que como un modelo de produccion contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision; 52 capas segun la model card; no se indica explicitamente si es MoE |
| Parametros totales | 30B (segun el nombre del modelo); no disponible desglose confirmado |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 102.400 tokens segun el ejemplo de lanzamiento con `--max-context 102400` |
| Tipos de cuantizacion | Mezcla de precisiones: Q3_LynnStyle (imatrix) en MLP, BF16 en token embedding, Q6_K en output head, Q4_K_M en drafter DFlash-2, MXFP8/NVFP4 en torre de vision y gguf_q8_0 en las 208 proyecciones de atencion editadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v4 single-file (`.ninfer`), con libreria `ninfer`; descripcion parcial en GGUF (`gguf_q8_0`, `Q6_K`, `Q4_K_M`) |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B (licencia Apache-2.0) y hereda del linaje Coder393-EfficientThink la receta de post-entrenamiento orientada a codigo y al modo EfficientThink. La torre de vision procede de meta-models/Muse-Glimmer-1.5-30B-NVFP4 en precisiones MXFP8/NVFP4, lo que da soporte image-text-to-text. El trabajo de este artefacto no es principalmente de entrenamiento, sino de fusion y cuantizacion: las 208 matrices de auto-atencion (`q_proj`, `k_proj`, `v_proj` y `o_proj` en las 52 capas) del LoRA de spellbreak se fusionaron en FP32 sobre el master BF16 sin perdida mediante la formula W_bf16 + (alpha/r) * B @ A, y despues se cuantizaron a gguf_q8_0, siguiendo la recomendacion `--protect-edited` del autor del LoRA para evitar degradacion en bits bajos.

El resto de los tensores (419 en total: MLPs, `attn_gate`, normas, embedding BF16, output head Q6_K, torre de vision y drafter DFlash-2) se mantienen byte a byte del build Q3_LynnStyle de Coder393. El formato NInfer v4 incluye soporte explicito para decodificacion especulativa (`--spec dflash2`, `--draft-tokens 4`), graph CUDA y KV cache en int8, motores de inferencia donde el modelo puede convivir con una GPU de 24 GB o, con embedding en host, incluso de 16 GB.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y asistencia sobre codigo (herencia del linaje Coder393), incluyendo la CPU de pensamiento eficiente del modo EfficientThink, que en la model card se menciona de forma implicita.
- comprension de imagenes junto con texto (pipeline image-text-to-text) gracias a la torre de vision MXFP8/NVFP4.
- Decodificacion especulativa con drafter DFlash-2 integrado en el archivo, orientada a reducir latencia de generacion.
- Produccion de respuestas sin censura (linaje uncensored de spellbreak), con implicaciones de riesgo que se detallan mas abajo.
- Compatible con KV cache en int8 para ahorrar memoria a contextos largos (hasta 102.400 tokens).
- Ejecución orientada a GPU consumer de 16 y 24 GB (etiquetas `16gb-vram` y `24gb-vram`).
- Soporte de tool calling y agentes: no disponible de forma explicita en la model card; debe verificarse en el modelo base.

## Casos de uso

- Atencion al cliente automatizada multi-turno: con un contexto configurable de hasta 102.400 tokens, el modelo puede mantener conversaciones largas sin recomprension constante de la historia; el prompt de arranque (`ninfer-serve` con `--kv-dtype int8`) permite incluso mantener el embedding en host para GPU de 16 GB.
- Generacion de codigo en produccion: el linaje Coder393 esta afinado para programacion, y la decodificacion especulativa con DFlash-2 y `--draft-tokens 4` reduce la latencia, lo que lo hace apto para integrarse en pipelines de CI/CD de revisión y autocompletado.
- Asistente de desarrollo en estacion local: la cuantizacion mixta Q3_LynnStyle con attn en Q6_K/Q8_0 cabe en GPU de 16-24 GB, permitiendo un asistente de codigo privado sin enviar codigo a terceros.
- Revision de codigo con capturas: al soportar image-text-to-text, puede recibir una captura de error en pantalla o un diagrama de arquitectura junto con el codigo y comentar inconsistencias.
- Analisis de documentos con imagenes escaneadas: la torre de vision integrada permite extraer informacion de capturas, diagramas y tablas fotografiadas como contexto para tareas de extraccion y resumen.
- Entornos de investigacion y red-teaming: el modelo integra un LoRA uncensored que permite estudiar comportamientos de modelos sin las restricciones habituales de seguridad, siempre que se respeten los terminos de la licencia Apache-2.0 y las politicas internas.
- Servicio de inferencia multimodal auto-hospedado: `ninfer-serve` expone un endpoint HTTP en el puerto 8080 apto para pruebas en entornos aislados o detras de un proxy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 20,6 GB; las etiquetas del autor apuntan a ejecucion en GPU de 16 GB y 24 GB, aunque no se detallan cifras exactas de VRAM pico en inferencia.
- GPU recomendadas: el ejemplo de arranque menciona NVIDIA L4 y GPUs de 24 GB y 16 GB. No hay recomendaciones explicitas para A100, H100 o RTX 4090.
- GPU consumer: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) y, con `--embedding-residency host`, en tarjetas de 16 GB; la segregacion exacta de memoria no se especifica.
- Despliegue: motor NInfer (`ninfer-serve`) del repositorio iamwavecut/ninfer-all. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: con `--cuda-graph`, `--spec dflash2` y `--draft-tokens 4` se espera mejora de latencia por decodificacion especulativa, pero no se publican cifras de throughput o TTFT.
- Concurrencia: el ejemplo usa `--max-concurrency 1`, lo que sugiere un despliegue de un unico concurso por instancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer (este) | 30B | hasta 102.400 tokens | sin benchmarks | Apache-2.0 | NInfer v4, repo de 20,6 GB |
| meta-models/Muse-Glimmer-1.5-30B | 30B (base del linaje) | no disponible | no disponible | Apache-2.0 | HF |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | no disponible (mismo linaje 30B) | no disponible | no disponible | Apache-2.0 | HF |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | no disponible (mismo linaje 30B) | no disponible | no disponible | Apache-2.0 | HF |

No se dispone de datos de rendimiento cuantitativos para comparar entre familias (Qwen, Llama, etc.) porque la informacion proporcionada no los incluye.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: el LoRA de spellbreak elimina restricciones de seguridad y censura, lo que facilita contenido incorrecto o sensible; debe desplegarse con filtros y politicas de guardarrailes propios si se expone a usuarios.
- Al ser una fusión de tres linajes no se han validado benchmarks, por lo que no hay garantia de que la combinacion preserve el rendimiento del base o del Coder393 original.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.
- La cuantizacion mixta Q3_LynnStyle en MLPs y Q6_K/Q8_0 en proyecciones criticas introduce una perdida dificil de cuantificar sin evaluaciones comparativas publicadas.
- No hay datos sobre idiomas soportados, sesgos conocidos ni evaluciones especificas en castellano; no se puede asumir calidad multilingue.
- La licencia Apache-2.0 permite uso comercial, pero es responsabilidad del usuario la conformidad con normativas locales derivadas del contenido no filtrado que puede generar.
- El formato `.ninfer` es propietario de NInfer; la portabilidad a otros motores (vLLM, llama.cpp, Ollama, TGI) no esta documentada.
- El modelo base, el linaje Coder393 y el LoRA de spellbreak son proyectos comunitarios sin publicacion de benchmark en la informacion disponible; piloto antes de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RXieT/Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Linaje Coder393-EfficientThink: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- LoRA uncensored de spellbreak: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Repositorio del motor NInfer: iamwavecut/ninfer-all (mencionado en la model card; no se proporciona URL directa en la informacion disponible)
