# spellbreak/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-NVFP4` es una distribucion cuantizada en NVFP4 de un ajuste fino sin censura de `google/gemma-4-12B-it`, publicado por el usuario spellbreak. El modelo hereda la arquitectura multimodal any-to-any del Gemma 4 de 12B parametros (texto, imagen y audio como entradas y salidas de texto) y aplica sobre ella una edicion orientada a eliminar los mecanismos de rechazo del modelo base. Esta version concreta esta destinada a GPUs NVIDIA Blackwell (B200, RTX PRO 6000 Blackwell) y se sirve con vLLM, SGLang o TensorRT-LLM.

La relevancia tecnica de esta ficha no reside solo en el ajuste fino, sino en la estrategia de cuantizacion aplicada: se comprimen a NVFP4 las 144 proyecciones MLP de las 48 capas, mientras que las 184 proyecciones de atencion editadas se mantienen en BF16 para preservar la edicion sin perdida. Ademas, las embeddings, la norma, el `lm_head` y todos los modulos multimodales (vision y audio) permanecen en precision completa. El resultado es un checkpoint de 23,5 GB en el repositorio que, segun la model card, soporta el contexto nativo completo de 262.144 tokens con 4,98x de concurrencia en una unica GPU de 96 GB.

El modelo es un finetune derivado de Gemma 4, por lo que sus capacidades de razonamiento, tool calling y multimodalidad reflejan las del base model, con la salvedad de que el ajuste sin censura puede degradar la adherencia a politicas de seguridad y la calidad de ciertas tareas sensibles. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 unified (attention-only, multimodal any-to-any); 48 capas segun la model card |
| Parametros totales | 12B (denominacion del checkpoint base; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto nativo verificado, 1.305.218 tokens de KV cache) |
| Tipos de cuantizacion | NVFP4 en 144 proyecciones MLP (group size 16, escalas de bloque FP8 E4M3, escalas de tensor/input FP32); BF16 en atencion, `lm_head`, embeddings, normas y modulos multimodales |
| Idiomas soportados | en (segun la model card; no se listan otros idiomas) |
| Licencia | apache-2.0, sujeta a la Gemma 4 License (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors, transformadores (`library_name: transformers`), con variantes FP8 y GGUF publicadas en repos separados |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` (revision `43c9d014b231474fa7212dbb48a762566c2b255d`) y la model card lo describe como un "uncensored attention-only fine-tune": el ajuste fino se concentra exclusivamente en las proyecciones de atencion (`self_attn.{q,k,v,o}_proj`) de las 48 capas, sumando 184 tensores editados. Sobre esa base se aplico despues una cuantizacion con NVIDIA Model Optimizer `0.47.0` usando la configuracion `NVFP4_DEFAULT_CFG` (group size 16, calibracion con 512 ventanas de 512 tokens) y la opcion `--protect-edited`, que excluye precisamente las proyecciones editadas de la cuantizacion para mantener el efecto de la edicion bit a bit.

La arquitectura base es la "gemma4_unified" de Google, de tipo any-to-any: incluye modulo de vision (`model.vision_embedder*`, `model.embed_vision*`) y de audio (`model.embed_audio*`), ademas de un modo de razonamiento activable mediante etiquetas think. No se dispone de informacion detallada sobre el dataset de entrenamiento del ajuste fino, el numero de tokens, ni si se emplearon tecnicas como RLHF o DPO en el modelo base o en la edicion.

## Capacidades

- Generacion de texto y razonamiento en modo extendido, con modo thinking habilitable (`enable_thinking=True`).
- Multimodalidad any-to-any: entrada de imagen, texto y audio; la model card indica verificacion de "vision smoke-test" en vLLM.
- Soporte de tool calling / function calling, con parser especifico (`--tool-call-parser gemma4`) y auto-tool-choice en vLLM.
- Soporte de razonamiento multi-paso mediante parser de razonamiento (`--reasoning-parser gemma4`).
- Ventana de contexto nativa de 262.144 tokens, verificada con 1.305.218 tokens de KV cache.
- Generacion en ingles como idioma declarado.
- Comportamiento "uncensored": el ajuste fino de las proyecciones de atencion altera la tendencia del modelo base a rechazar ciertas peticiones, sin que la model card documente el alcance exacto de la edicion.

## Casos de uso

- Asistente multimodal de analisis de documentos: el modelo acepta imagen, audio y texto en un mismo prompt, y con 262.144 tokens de contexto puede procesar informes extensos con figuras sin truncar; adecuado para pipelines de revision documental donde se necesita extraer datos de capturas y tablas.
- Servicio de inferencia de alto rendimiento en Blackwell: con la cuantizacion NVFP4 y vLLM se ha medido concurrencia 4,98x en una unica GPU de 96 GB, lo que permite atender varias conversaciones simultaneas con el contexto completo sin multiplexado externo.
- Razonamiento en produccion con tool calling: los parsers `gemma4` para herramientas y razonamiento permiten integrar el modelo en agentes de varias etapas que consultan APIs, ejecutan comandos y resumen resultados, todo bajo el mismo endpoint compatible con la API de OpenAI.
- Evaluacion de investigacion sobre alineacion y censura: al mantener las proyecciones atencionales editadas en BF16 y no verificar parametros de pesos, es un checkpoint util para comparar el comportamiento de un modelo con edicion de atencion frente al base; debe usarse en un entorno controlado y con datos sinteticos.
- Transcripcion y analisis de audio en combinacion con texto: los modulos `embed_audio*` se conservan en BF16, por lo que las entradas de audio no sufren la perdida de la cuantizacion; util para asistencia en centros de atencion telefonica con resumen posterior de la conversacion.
- Despliegue en entornos con presupuesto de memoria ajustado: la variante NVFP4 reduce las proyecciones MLP a 4 bits y va dirigida a GPUs Blackwell de 96 GB para servir el contexto completo; en GPU de menor memoria las alternativas GGUF/FP8 publicadas por el mismo autor son la via de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 23,5 GB; no se puede inferir el tamano de los pesos ni la VRAM necesaria a partir del recuento de parametros sin verificar (el autor omite ese dato).
- GPU recomendadas: NVIDIA Blackwell (B200, RTX PRO 6000 Blackwell Max-Q), objetivo declarado de la cuantizacion NVFP4; verificado en una unica GPU de 96 GB.
- Comportamiento en GPU consumer: no disponible en la informacion proporcionada; la variante GGUF del mismo autor apunta a llama.cpp, Ollama y LM Studio, lo que permitiria desplegarlo en equipos con menos memoria, pero el autor no da cifras de VRAM.
- Opciones de despliegue: vLLM (verificado, `v0.34.0` en Blackwell), SGLang y TensorRT-LLM como destinos declarados; llama.cpp/Ollama/LM Studio via la variante GGUF; el respaldo de atencion recomendado es `TRITON_ATTN`.
- Latencia y throughput: no disponibles; la model card solo indica concurrencia 4,98x con `--limit-mm-per-prompt '{"image": 1}'` y muestreo por defecto (temperature=1.0, top_p=0.95, top_k=64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 (esta ficha) | 12B (base) | 262.144 tokens | NVFP4 en MLP, BF16 en atencion y multimodal | apache-2.0 + Gemma 4 License | Hugging Face, 187 descargas, 5 likes |
| spellbreak/gemma-4-12B-it-uncensored (BF16) | 12B (base) | 262.144 tokens | BF16 completo | apache-2.0 + Gemma 4 License | Hugging Face, repo del autor |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 12B (base) | 262.144 tokens | FP8 | apache-2.0 + Gemma 4 License | Hugging Face, repo del autor |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | 12B (base) | 262.144 tokens | GGUF (imatrix, mmproj-BF16, lora-F16) | apache-2.0 + Gemma 4 License | Hugging Face, repo del autor |
| google/gemma-4-12B-it (base) | 12B | 262.144 tokens (segun la informacion) | BF16 | Gemma 4 License | Hugging Face, repo oficial de Google |

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar mecanismos de rechazo; no se documenta el alcance de la edicion ni se ofrecen salvaguardas, por lo que puede producir contenido que el modelo base rechazaria. Su uso en produccion exige filtros y politicas de contenido propios.
- No hay resultados de benchmarks publicados; el impacto de la edicion de atencion sobre razonamiento, codigo y multilingue no esta medido.
- El recuento de parametros es "sin verificar" segun la metadata de Hugging Face y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- La cuantizacion NVFP4 esta dirigida a GPU Blackwell y depende de vLLM/SGLang/TensorRT-LLM; en hardware no Blackwell el checkpoint no es directamente utilizable con esta configuracion.
- El idioma declarado es unicamente ingles; no hay garantias de rendimiento en castellano u otros idiomas.
- La licencia es Apache 2.0 pero queda sujeta a la Gemma 4 License, con terminos de uso comercial y aceptacion de condiciones que deben revisarse antes de desplegar.
- La documentacion no detalla el dataset ni el metodo de entrenamiento del ajuste fino, lo que dificulta evaluar sesgos y comportamiento fuera de distribucion.
- Los enlaces de la busqueda web sobre "Spellbreak" corresponden a un videojuego homonimo y no guardan relacion con este modelo; no aportan informacion tecnica valida.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version BF16: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Version FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Version GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Resultados de busqueda no relacionados (videojuego Spellbreak): https://en.wikipedia.org/wiki/Spellbreak , https://store.steampowered.com/news/app/1399780/view/3361394361464275094 , https://store.epicgames.com/news/spellbreak-out-now?lang=en-US
