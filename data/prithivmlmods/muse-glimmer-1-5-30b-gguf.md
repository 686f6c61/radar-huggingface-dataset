# prithivMLmods/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal denso de tipo Transformer causal, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026, disenado para programacion autonoma, uso de herramientas y flujos de trabajo agenticos de larga duracion. Con aproximadamente 29.600 millones de parametros (27.854.794.240 segun los metadatos del Hub), 52 capas con atencion intercalada `[Local, Local, Local, Global]` de ventana deslizante de 2.048 tokens y un codificador visual ViT-G/14 de unos 1.800 millones de parametros, acepta entradas de texto, imagen y video con una ventana de contexto superior a 1 millon de tokens.

La relevancia de esta ficha concreta, `prithivMLmods/Muse-Glimmer-1.5-30B-GGUF`, es que ofrece el modelo en formato GGUF con un amplio abanico de cuantizaciones (desde IQ2_XXS de 7,96 GB hasta BF16 de 55,7 GB), lo que permite ejecutarlo en hardware de consumo mediante `llama.cpp`, `llama-cli` o `llama-server`. Ademas, el repositorio incluye un borrador de decodificacion especulativa DFlash-2 de unos 2.800 millones de parametros, que acelera la inferencia local prediciendo bloques completos de tokens candidatos en una sola pasada.

El modelo se distribuye bajo licencia Apache 2.0 y compite en la categoria de modelos agenticos de ~30B con contexto ultralargo, con un enfoque explicito en reducir el numero de tokens de razonamiento y de llamadas a herramientas respecto a su predecesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal, 52 capas con atencion intercalada `[Local, Local, Local, Global]` y ventana deslizante de 2.048 tokens; 32 cabezas Q / 2 cabezas KV (GQA); FFN SwiGLU; codificador visual ViT-G/14 (~1.8B) |
| Parametros totales | 27.854.794.240 (~29.6B segun la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16, NVFP4, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, Q2_K, INT4/INT8 (variantes QAD del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); BF16 y NVFP4/INT4/INT8 tambien en el modelo base |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso de 52 capas que intercala tres capas de atencion local con ventana deslizante de 2.048 tokens por cada capa de atencion global, lo que reduce el coste computacional en contextos muy largos manteniendo acceso global periodico. Usa GQA con 32 cabezas de consulta y 2 de clave/valor, y FFN con activacion SwiGLU. La parte multimodal la aporta un codificador ViT-G/14 de aproximadamente 1.800 millones de parametros que puede generar hasta 4.096 tokens visuales por imagen, con soporte adicional de entrada de video.

La model card menciona variantes cuantizadas entrenadas con QAD (quantization-aware distillation): NVFP4 con una perdida media de precision del 1,3 % e INT4/INT8 con un 2,0 %, pensadas para aceleradores NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) mediante ModelOpt. Tambien se distribuye un borrador DFlash-2 de ~2.800 millones de parametros basado en difusion de bloques para decodificacion especulativa: predice un bloque de tokens candidatos en una pasada y el modelo objetivo lo verifica en un paso, de modo que la decodificacion es sin perdida (la salida greedy coincide exactamente con la del objetivo y el muestreo preserva su distribucion). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo de razonamiento, incluido `xhigh`.
- Comprension de imagenes y video (pipeline `image-text-to-text`), con hasta 4.096 tokens visuales por imagen.
- Generacion de codigo y tareas de ingenieria de software autonoma (resultados en DeepSWE v1.1 y Terminal-Bench 4.1).
- Uso de herramientas y function calling, con secuencias de llamadas mas concisas que su predecesor.
- Flujos agenticos de larga duracion y razonamiento multi-paso, con contexto de mas de 1 millon de tokens.
- Navegacion web y busqueda profunda (DeepSearchQA, AutomationBench, OSWorld v2.1).
- Decodificacion especulativa local mediante el borrador DFlash-2 incluido en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede resolver tareas de ingenieria de software de varios pasos (74,1 en DeepSWE v1.1) manteniendo el estado de un repositorio en una ventana de 1M+ tokens, lo que permite cargar ficheros y trazas de ejecucion completos sin truncar.
- Automatizacion de terminal y DevOps: con 34,9 en Terminal-Bench 4.1 y soporte de tool calling, es adecuado para pipelines de CI/CD donde el agente ejecuta comandos, interpreta salidas e itera sobre errores.
- Agentes de navegacion web y automatizacion de escritorio: los resultados en OSWorld v2.1 (32,1) y AutomationBench (65,0) lo hacen util para tareas de RPA y pruebas end-to-end de interfaces.
- Analisis de documentos e imagenes en local: el codificador ViT-G/14 y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o escaneos sin enviar datos a la nube, ejecutando la cuantizacion IQ4_NL o NVFP4 en una GPU de consumo.
- Busqueda y sintesis profunda: DeepSearchQA de 90,7 indica buen rendimiento en tareas de investigacion multi-fuente, util para asistentes de analisis que consultan varias fuentes y consolidan respuestas.
- Asistentes de codigo en IDE con hardware limitado: las cuantizaciones IQ3_M (12,8 GB) e IQ4_NL (16 GB) caben en GPUs de 16-24 GB, permitiendo autocompletado y refactorizacion local con el borrador DFlash-2 para reducir latencia.
- Procesamiento de video para monitorizacion o accesibilidad: el soporte de entrada de video y el contexto ultralargo permiten resumir secuencias largas o responder preguntas sobre clips extensos.

## Benchmarks y rendimiento

Resultados publicados en la model card (esfuerzo de razonamiento `xhigh`):

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.2 | 34 (66,2K tokens de salida por tarea) |
| DeepSWE v1.1 | 74,1 |
| DeepSearchQA | 90,7 |
| AutomationBench | 65,0 |
| Agent's Last Exam v1.1 | 39,7 |
| Terminal-Bench 4.1 | 34,9 |
| OSWorld v2.1 | 32,1 |
| MMMU Pro | 80 |
| VideoMME v2 | 66,0 |
| Siren AgentDojo (attack pass@5) | 1,3 % |

La model card indica que el modelo usa entre 66,2K tokens de salida por tarea frente a 110K-205K de modelos comparables. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ni tablas comparativas con modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): IQ2_XXS ~8 GB; IQ2_S ~9,1 GB; IQ2_M ~9,9 GB; Q2_K ~10,7 GB; IQ3_XXS ~11,1 GB; IQ3_XS ~12 GB; IQ3_S ~12,5 GB; IQ3_M ~12,8 GB; IQ4_NL ~16 GB; NVFP4 ~16,4 GB; BF16 ~55,7 GB. El KV cache con contexto de 1M+ tokens y GQA (2 cabezas KV) anade una cantidad significativa de memoria que debe presupuestarse aparte.
- GPU recomendadas: NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) para NVFP4; A100/H100 para BF16 o cuantizaciones de 4 bits con contexto largo.
- GPU de consumo: las cuantizaciones de 3-4 bits (IQ3_M ~12,8 GB, IQ4_NL ~16 GB) caben en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 5070 Ti) y de 24 GB (RTX 4090, RTX 5090); las de 2 bits caben en GPUs de 8-12 GB con perdida de calidad apreciable.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), `muse-inference`, Transformers y text-generation-inference; el borrador DFlash-2 se carga con `-md` / `--model-draft` / `--spec-draft-model` y `--spec-type draft-dflash`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con DFlash-2 esta disenada para reducir la latencia de decodificacion en inferencia local.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de fichas de modelos comparables de la misma categoria. La model card solo menciona de forma generica "modelos comparables" que consumen 110K-205K tokens de salida por tarea frente a los 66,2K de Muse-Glimmer 1.5, sin identificarlos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este) | ~29,6B denso | 1M+ | Apache 2.0 | GGUF, BF16, NVFP4 |
| Alternativas de ~30B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de ~30B con modo de razonamiento, requiere verificacion en tareas factuales y agenticas de alto riesgo.
- Limitaciones de contexto e idioma: la ventana de 1M+ tokens implica un coste de memoria de KV cache considerable; los idiomas soportados no estan documentados, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, las variantes NVFP4 requieren hardware NVIDIA Blackwell para aprovechar su eficiencia, y el borrador DFlash-2 debe cargarse como fichero GGUF separado.
- Caveats para produccion: las cuantizaciones IQ2 e IQ3 introducen perdida de calidad notable (la model card advierte de "noticeable quality loss" en IQ2); las variantes NVFP4 e INT4/INT8 del modelo base tienen perdidas medias del 1,3 % y 2,0 % respectivamente; el pipeline es multimodal, por lo que los entornos de despliegue deben soportar procesamiento de imagen y video.
- El repositorio ocupa 546,2 GB en total, lo que exige planificar el almacenamiento antes de descargar todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fichero BF16: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.BF16.gguf
- Fichero NVFP4: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.NVFP4.gguf
- Fichero IQ4_NL: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.IQ4_NL.gguf
