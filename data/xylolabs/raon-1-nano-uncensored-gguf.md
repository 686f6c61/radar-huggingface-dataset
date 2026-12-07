# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano Uncensored GGUF es una version cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3.130.811.440 parametros (aproximadamente 3,13 mil millones) desarrollado originalmente por KRAFTON. Esta variante, publicada por Xylolabs, aplica una modificacion de tipo abliteration sobre los pesos del modelo base: elimina una direccion de rechazo detectada en la capa 16, de modo que el modelo deja de negarse a responder ante determinadas peticiones. El resultado son ficheros GGUF listos para su uso con llama.cpp.

La relevancia de esta ficha reside en dos factores. Por un lado, el modelo base es un modelo pequeno (3,13 B) que cabe holgadamente en GPUs de consumo y permite contextos muy largos (hasta 256K segun la model card). Por otro, la version Uncensored elimina el comportamiento de rechazo, algo que interesa a investigadores que estudian alineamiento, seguridad y mecanismos de refusal en modelos de lenguaje, asi como a desarrolladores que necesitan un modelo sin filtros para tareas creativas o de generacion de contenido sensible.

El modelo esta publicado bajo licencia Apache 2.0 y soporta coreano e ingles. Requiere una bifurcacion especifica de llama.cpp mantenida por KRAFTON (rama `raon-1-nano`) y compilacion con CUDA, ya que la compilacion solo-CPU falla al cargar estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KRAFTON/Raon-1-nano; incluye bloque MTP en el original, eliminado en esta variante GGUF) |
| Parametros totales | 3.130.811.440 (aproximadamente 3,13 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens (segun tabla de hardware de la model card, con KV en f16) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con importance matrix propia) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3,13 mil millones de parametros. La model card indica que el original incluye un bloque MTP (multi-token prediction), que en esta variante GGUF se ha eliminado. La modificacion aplicada por Xylolabs consiste en una unica direccion de rechazo tomada en la capa 16, con el canal 746 puesto a cero, proyectada fuera de las proyecciones de salida de atencion, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22 (51 tensores en total). El embedding, la cabeza de salida y el bloque MTP no se modifican.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card consultada no los detalla. La unica innovacion tecnica documentada es la propia abliteration selectiva por capas y la inclusion de una importance matrix (`Raon-1-nano-Uncensored.imatrix`) para guiar la cuantizacion. El modelo conserva la capacidad de razonamiento con etiquetas think, tal como se desprende de las pruebas de la model card, que se ejecutan con "thinking off".

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento con modo de pensamiento (etiquetas think), desactivable.
- Respuesta sin rechazo ante peticiones que el modelo base rechazaria (segun la model card, 0,0-0,5 % de rechazo en HarmBench y Alpaca para las cuantizaciones Q8_0 a IQ4_XS).
- Soporte de contexto largo de hasta 256K tokens.
- Capacidad de ejecucion en llama.cpp mediante la bifurcacion de KRAFTON, con soporte de plantilla Jinja (`--jinja`).
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y refusal: el modelo permite estudiar como una unica direccion de rechazo proyectada fuera de 51 tensores altera el comportamiento del modelo, comparando directamente con el modelo base sin modificar.
- Evaluacion de seguridad de modelos abliterated: util para medir la tasa de rechazo (HarmBench, Alpaca) y analizar que tipos de peticiones dejan de bloquearse, con fines de auditoria.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue, usando la cuantizacion Q8_0 en una RTX 4090 o superior.
- Despliegue en hardware de consumo: con ficheros de 1,58 a 3,39 GB, el modelo cabe en GPUs de 8-24 GB y permite contextos largos, adecuado para prototipos locales de asistentes conversacionales.
- Procesamiento de documentos largos en coreano e ingles: la ventana de 256K tokens permite resumir o extraer informacion de documentos extensos en ambos idiomas.
- Experimentacion con cuantizacion: la model card publica metricas de KL y top-1 por cada nivel de cuantizacion, lo que permite elegir el compromiso tamano/calidad adecuado para cada despliegue.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para adaptaciones especificas, aunque el fine-tuning sobre GGUF es limitado y requeriria convertir a otro formato.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL divergence y top-1 agreement respecto a los pesos BF16 originales), no benchmarks de capacidad estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas | HarmBench rechazado | Alpaca rechazado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 (BF16: 6/7) | 3,0 % | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0) solo para los pesos; la KV cache en f16 para 256K de contexto requiere memoria adicional significativa.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y 256K de contexto; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones bajas; la model card confirma RTX 4090/3090 y RTX 5090 con Q8_0 y 256K.
- Tambien soportado en memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB).
- Despliegue: exclusivamente mediante la bifurcacion `krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilada con CUDA. La compilacion solo-CPU falla con una asercion al cargar los ficheros.
- Comando de ejemplo: `./build/bin/llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de capacidad para comparar directamente con alternativas. La model card menciona "rivals" en el fichero BENCHMARKS.md, pero no se detallan en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano Uncensored (este) | 3,13 B | hasta 256K | Apache 2.0 | GGUF | Abliterated, requiere fork de llama.cpp |
| KRAFTON/Raon-1-nano (base) | 3,13 B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin abliteration |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa en la informacion |

## Limitaciones y advertencias

- Modelo abliterated: elimina deliberadamente el comportamiento de rechazo, lo que puede producir contenido danino, ofensivo o inseguro. No es adecuado para aplicaciones de produccion orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de 3,13 B, la fiabilidad factual es limitada; no se han publicado evaluaciones de veracidad.
- Cobertura idiomatica limitada: solo coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Dependencia de un fork no estandar de llama.cpp: la compilacion solo-CPU falla; se requiere CUDA y una rama concreta del repositorio de KRAFTON, lo que complica el despliegue y el mantenimiento.
- La cuantizacion Q2_K degrada notablemente la calidad (KL 0,287, top-1 73,49 %) y ademas reintroduce cierto rechazo (3,0 % en HarmBench); no se recomienda para uso serio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; conviene revisar el fichero NOTICE con los cambios realizados.
- El bloque MTP del modelo original se ha eliminado, por lo que no se puede aprovechar la decodificacion multi-token especulativa del base.
- No hay soporte documentado de tool calling ni de agentes; no asumir estas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
- Repositorio original de llama.cpp: https://github.com/ggml-org/llama.cpp
