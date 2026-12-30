# spellbreak/gemma-4-12B-it-uncensored-FP8

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-FP8` es una version cuantizada en FP8 de un fine-tune "uncensored" de Google `gemma-4-12B-it`, publicado por el usuario spellbreak el 16 de diciembre de 2026. El modelo base es un modelo multimodal any-to-any (texto, imagen y audio) de unos 12.000 millones de parametros, y este repo lo redistribuye con las proyecciones lineales del decoder (`self_attn` y `mlp`) en FP8 `float8_e4m3fn`, manteniendo en BF16 el `lm_head`, los embeddings, las normalizaciones y todos los modulos multimodales.

La relevancia de esta ficha es practica: reduce el peso en disco y memoria de inferencia respecto al BF16 completo (repo de 26,1 GB frente a los ~24 GB de pesos en BF16) para despliegue en GPUs NVIDIA Ada, Hopper y Blackwell con vLLM, a cambio de una perdida de precision acotada a las capas lineales del decoder. Segun la model card, el modelo soporta modo de razonamiento (etiquetas think), decodificacion multimodal texto-imagen y una ventana de contexto nativa de 262.144 tokens, verificada en vLLM v0.34.0 sobre una unica GPU de 96 GB.

El "uncensored" del nombre indica que el fine-tune elimina parcialmente los rechazos y filtros de seguridad del modelo original. Esto lo hace util para investigacion sobre seguridad y evaluacion de alineamiento, pero lo desaconseja para despliegue orientado al publico sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (`gemma4_unified`, attention-only segun la model card del fine-tune); no se especifica que se trate de MoE |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativo, verificado en vLLM) |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`, per-channel en pesos, per-token dinamico en activaciones) en 328 proyecciones lineales del decoder; BF16 en `lm_head`, embeddings, norms y modulos multimodales. Existen versiones BF16, NVFP4 y GGUF |
| Idiomas soportados | Ingles (`en`) segun metadatos; no se declaran otros idiomas |
| Licencia | Apache 2.0, sujeta ademas a la Gemma 4 License de Google |
| Formato de pesos | safetensors (FP8), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it` (revision `43c9d014b231474fa7212dbb48a762566c2b255d`), una arquitectura transformer de tipo `gemma4_unified` con capacidad multimodal any-to-any: incluye modulos de vision y audio (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`) ademas del decoder de lenguaje. El fine-tune de spellbreak se describe como "attention-only" en la model card, es decir, el reentrenamiento se habria aplicado solo a modulos de atencion; no se detallan el volumen de datos, la composicion del dataset ni si se uso RLHF o DPO en el ajuste.

La cuantizacion se realizo con NVIDIA Model Optimizer 0.47.0 bajo la configuracion `FP8_PER_CHANNEL_PER_TOKEN_CFG`, con 512 ventanas de calibracion de 512 tokens cada una. Las 328 proyecciones lineales (`self_attn` + `mlp`) del modelo de lenguaje pasan a FP8 con escalas FP32 por canal en los pesos y cuantizacion dinamica por token en las activaciones; el `lm_head`, los embeddings, las normalizaciones y la totalidad de los modulos multimodales permanecen en BF16. En vLLM v0.34.0 la carga de pesos se verifico sin avisos, con pruebas de razonamiento textual (`enable_thinking=True`) y de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think), activable en vLLM con `--reasoning-parser gemma4`.
- Entrada multimodal texto-imagen y soporte declarado de audio (pipeline `any-to-any`), con los modulos multimodales sin cuantizar.
- Tool calling / function calling, con parser dedicado en vLLM (`--tool-call-parser gemma4`).
- Flujos de agente con contexto muy largo: hasta 262.144 tokens, lo que permite instrucciones extensas, repositorios completos o transcripciones largas en una sola sesion.
- Respuestas menos restrictivas que el modelo base en contenido sensible, por el ajuste "uncensored" (a validar caso a caso).
- Multilingue: solo ingles declarado en los metadatos; el comportamiento en castellano no esta documentado.
- Salida de texto; no se documenta generacion de imagenes ni de audio.

## Casos de uso

- Investigacion en seguridad y alineamiento: al eliminar parte de los filtros del modelo base, sirve para estudiar respuestas a prompts adversarios y para generar conjuntos de evaluacion de jailbreaks, siempre en entornos controlados y no expuestos al publico.
- Documentos e imagen de gran extension: con 262.144 tokens de contexto, se puede analizar un manual completo o un conjunto amplio de capturas de pantalla sin trocear el material ni perder referencias cruzadas.
- Asistentes tecnicos en ingles con razonamiento previo: el modo think permite mostrar el proceso antes de la respuesta en tareas de diagnostico de codigo o analisis de requisitos, usando el parser `gemma4` de vLLM para separar razonamiento y respuesta.
- Agentes con herramientas (tool calling): integracion en pipelines automatizados donde el modelo decide llamar a APIs o funciones externas y encadena varias llamadas, apoyandose en el parser de tool calls de vLLM.
- Procesamiento de audio y vision en produccion (ingles): transcripcion y resumen de reuniones con capturas de diapositivas, o clasificacion de imagenes de producto con descripcion textual, manteniendo los modulos multimodales en BF16 para no degradar esa parte.
- Servicio de inferencia con alta concurrencia en una sola GPU: la model card reporta 1.294.358 tokens de cache KV y concurrencia de 4,94x con `--limit-mm-per-prompt '{"image": 1}'` en una RTX PRO 6000 de 96 GB, adecuado para cargas de un solo servidor (asistencia interna, batch de documentos).
- Ajuste fino adicional via PEFT LoRA sobre el repo BF16: laversion BF16 publica incluye `lora/` y es la recomendada para entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de carga en vLLM v0.34.0 y la prueba de contexto nativo descrita en la seccion de hardware.

## Requisitos de hardware

- VRAM estimada: alrededor de 12-13 GB para los pesos FP8 (11,96B parametros a 8 bits) mas los modulos multimodales y el `lm_head` en BF16; la cache KV con 262.144 tokens exige mucha mas memoria (en la prueba del autor se registraron 1.294.358 tokens de cache KV en 96 GB con `--limit-mm-per-prompt '{"image": 1}'`).
- GPU recomendadas: NVIDIA Ada, Hopper o Blackwell para FP8 (RTX PRO 6000 Blackwell Max-Q de 96 GB es la configuracion verificada; H100/H200 y B200 son la opcion de datacenter). En GPUs sin FP8 nativo, usar la version GGUF o BF16.
- GPU de consumo: es plausible ejecutar con contextos moderados en GPUs de 24 GB (28 GB para la variante GGUF), pero no hay medida publicada; para contextos largos de 262k no cabe en hardware de consumo.
- Despliegue: vLLM con `--attention-config '{"backend": "TRITON_ATTN"}'`, por ejemplo `vllm serve spellbreak/gemma-4-12B-it-uncensored-FP8 --attention-config '{"backend": "TRITON_ATTN"}' --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. Para llama.cpp, Ollama o LM Studio, usar la version GGUF; para transformers, el formato safetensors de este repo.
- Latencia y throughput: no disponible de forma cuantitativa; la model card solo cita muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64` y concurrencia de 4,94x en la configuracion de 96 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | ~12B | 262.144 | FP8 (decoder) + BF16 (multimodal) | Apache 2.0 + Gemma 4 License | Hugging Face, vLLM |
| `spellbreak/gemma-4-12B-it-uncensored` (BF16) | ~12B | 262.144 | BF16 | Apache 2.0 + Gemma 4 License | Hugging Face, incluye `lora/` |
| `spellbreak/gemma-4-12B-it-uncensored-NVFP4` | ~12B | 262.144 | NVFP4 (atencion en BF16) | Apache 2.0 + Gemma 4 License | Hugging Face, vLLM en Blackwell |
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | ~12B | 262.144 | GGUF (imatrix + `mmproj-BF16` + `lora-F16`) | Apache 2.0 + Gemma 4 License | llama.cpp, Ollama, LM Studio |
| `google/gemma-4-12B-it` (base original) | ~12B | 262.144 | BF16 | Apache 2.0 + Gemma 4 License | Hugging Face |

No hay datos de rendimiento publicados para comparar numericamente estas variantes; la diferencia es de formato y precision, no de arquitectura.

## Limitaciones y advertencias

- Riesgo de conducta insegura: el sufijo "uncensored" implica que el ajuste reduce los rechazos del modelo base; en produccion para terceros conviene envolverlo con filtros propios.
- Alucinacion: como todo modelo generativo de 12B no hay evidencia publicada de su tasa de alucinacion; las cifras y citas en ingles deben verificarse.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y puede presentar errores gramaticales o mezcla de idiomas.
- Contexto: el autor verifico 262.144 tokens en vLLM v0.34 con atencion Triton, pero el uso de contextos casi completos es muy costoso en memoria (mas de 1,2 millones de tokens de cache KV en la configuracion de 96 GB) y no es viable en GPUs de consumo.
- Licencia: Apache 2.0 heredada, pero sujeta a la Gemma 4 License de Google; revisar los terminos de uso, atribucion y restricciones antes de uso comercial.
- Multimodal en FP8: la vision y el audio se mantienen en BF16, de modo que el ahorro de memoria se aplica solo al decoder; no hay benchmarks de calidad tras la cuantizacion, por lo que la degradacion numerica es desconocida.
- Repositorio pequeno en adopcion (160 descargas, 1 like al corte) y actualizado por ultima vez el 28 de diciembre de 2026; sin garantia de mantenimiento.
- El modelo procede de un fine-tune de terceros sin informe detallado del dataset de ajuste: el efecto del "uncensored" sobre otros dominios (codigo, matematicas) no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version BF16 del fine-tune: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Version NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Nota de prensa sobre el juego Spellbreak (sin relacion tecnica con el modelo): https://store.steampowered.com/news/app/1399780/view/3361394361464275094
- Proyecto comunitario del juego Spellbreak (sin relacion tecnica con el modelo): https://elefrac.com/
- Wikipedia sobre Spellbreak (sin relacion tecnica con el modelo): https://en.wikipedia.org/wiki/Spellbreak
- Epic Games Store sobre Spellbreak (sin relacion tecnica con el modelo): https://store.epicgames.com/news/spellbreak-out-now?lang=en-US
- Version comunitaria de Spellbreak (sin relacion tecnica con el modelo): https://sbcommunity.itch.io/spellbreak-community-version
