# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Google, publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantización GGUF Q4_K_M publicada por Xylolabs, un tercero que distribuye pesos comprimidos del modelo base original (`google/gemma-4-26B-A4B`) para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base cuenta con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones) y una ventana de contexto que, según la model card, alcanza los 256K tokens en configuraciones de hardware con memoria suficiente.

El interés de esta publicación radica en que reduce el peso del modelo a 16,78 GB en cuantización Q4_K_M, lo que permite ejecutarlo en una única GPU de consumo como la RTX 4090 o la RTX 3090 (24 GB), manteniendo una divergencia KL de 0,007356 frente a BF16 en WikiText-2 y un top-1 del 96,735 %. Es, por tanto, una vía práctica para desplegar localmente un modelo MoE de 26B con contexto largo sin infraestructura de centro de datos.

La relevancia actual viene dada por la combinación de licencia permisiva (Apache 2.0), soporte nativo en llama.cpp (a partir de la build b8730) y la existencia de un imatrix publicado junto al cuantizado, lo que facilita la reproducibilidad y la evaluación de la pérdida de calidad introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Gemma 4 |
| Parametros totales | 25.233.142.046 (aprox. 25,2B) |
| Parametros activos | no disponible (el nombre "A4B" sugiere ~4B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 256K tokens en configuraciones con memoria suficiente; 64K en RTX 4090/3090 segun la tabla del autor |
| Tipos de cuantizacion | Q4_K_M (unico publicado); incluye fichero imatrix asociado |
| Idiomas soportados | en, ko (segun metadatos); el modelo base podria soportar mas, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 16,78 GB) + imatrix GGUF (55,66 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), tal como indica la nomenclatura "26B-A4B" (26 mil millones totales, aproximadamente 4 mil millones activos por token, aunque el dato exacto de parametros activos no se detalla en la informacion proporcionada). No se dispone en la documentacion consultada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El informe tecnico citado (arXiv:2607.02770, "Gemma 4 Technical Report") es la referencia recomendada por el autor para obtener esos datos.

La innovacion principal de esta publicacion concreta no esta en la arquitectura, sino en el proceso de cuantizacion: se ha generado un fichero Q4_K_M con una importance matrix (imatrix) publicada por separado, y se documentan metricas de fidelidad frente a BF16 (KL y top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out. La actualizacion del 3 de diciembre de 2026 mejora notablemente esas metricas (KL en WikiText-2 pasa de 0,050081 a 0,007356), lo que indica un reajuste del proceso de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (idiomas declarados en los metadatos).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Gemma 4.
- Ejecucion local en llama.cpp sobre CUDA, Metal y CPU, con soporte de offload de capas (`-ngl`).
- Compatibilidad con endpoints (tag `endpoints_compatible` en los metadatos de Hugging Face).
- Capacidad de contexto largo (hasta 256K tokens en hardware con memoria suficiente, 64K en GPU de 24 GB).
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking; estas capacidades dependerian del modelo base y no estan documentadas en esta ficha.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de consumo: con 16,78 GB en Q4_K_M, el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB y permite 64K tokens de contexto, adecuado para asistentes de codigo o analisis de documentos largos sin depender de la nube.
- Procesamiento de documentos extensos en local: la ventana de 256K tokens en GPU de 48 GB o superior (RTX 6000 Ada, H100, Mac Studio con memoria unificada) permite resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue en equipos Apple Silicon: la model card lista Mac Studio M5 Max y M5 Ultra como hardware compatible con contexto completo de 256K, lo que habilita prototipado y desarrollo en macOS con Metal.
- Servicio de generacion de texto autoalojado: al ser compatible con endpoints y con llama.cpp, puede exponerse como API interna para equipos que requieran confidencialidad de datos y no puedan usar APIs comerciales.
- Evaluacion y benchmarking de cuantizaciones: la publicacion incluye imatrix y metricas KL/top-1 frente a BF16, lo que la hace util como referencia para estudiar el impacto de Q4_K_M en modelos MoE de ~25B.
- Traduccion y generacion de contenido en ingles y coreano: los dos idiomas declarados permiten tareas bilingues acotadas, aunque no se garantiza cobertura de otros idiomas.
- Experimentacion academica con modelos MoE: investigadores sin acceso a clústeres pueden reproducir experimentos con un MoE de 25B en una sola GPU, gracias a la reduccion de memoria del cuantizado.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0,007356 | 0,003755 | 0,009609 |
| Top-1 accuracy | 96,735 % | 97,761 % | 96,480 % |
| Tamano | 16,783 GB | — | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite al informe tecnico de Gemma 4 (arXiv:2607.02770) para datos de rendimiento del modelo base.

## Requisitos de hardware

- VRAM estimada: 16,78 GB para los pesos en Q4_K_M; a ello hay que sumar la memoria para KV cache, que crece con el contexto.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) con contexto de 64K; RTX 5090 (32 GB) con contexto de 256K.
- GPU profesionales: RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB), todas con 256K de contexto segun la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB), todos con 256K de contexto.
- Despliegue: llama.cpp build b8730 o superior (comando de ejemplo con `llama-completion`); no se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con alternativas. A continuacion se comparan caracteristicas estructurales con otros modelos MoE de tamano similar, usando solo datos verificables:

| Modelo | Parametros totales | Contexto | Licencia | Formato disponible |
|---|---:|---|---|---|
| Gemma 4 26B A4B (esta ficha, Q4_K_M) | 25,2B | 256K (64K en 24 GB) | Apache 2.0 | GGUF |
| Modelo base google/gemma-4-26B-A4B | 25,2B | no disponible en esta ficha | Apache 2.0 | safetensors (presumiblemente) |
| Alternativas MoE de ~20-30B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables de rendimiento; la comparativa queda limitada al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce una perdida medible frente a BF16 (KL de 0,007356 en WikiText-2, top-1 del 96,735 %), aceptable para muchos usos pero no despreciable en tareas de alta precision.
- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- No se confirma soporte de tool calling, agentes, vision ni modo thinking en esta publicacion; conviene verificar en el modelo base antes de disenar pipelines que dependan de ello.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Sesgos conocidos: no documentados en esta ficha; habria que consultar el informe tecnico de Gemma 4.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que el fichero LICENSE se ha incluido manualmente porque la publicacion original de Google no aporta un fichero legal raiz; conviene revisar los terminos del modelo base antes de un despliegue comercial.
- Requiere llama.cpp build b8730 o superior; versiones anteriores pueden no cargar el GGUF correctamente.
- El contexto efectivo depende del hardware: en GPUs de 24 GB se limita a 64K, no a los 256K maximos.
- El repositorio tiene solo 2 likes y 1065 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Repositorio de codigo del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (release b8730): https://github.com/ggml-org/llama.cpp/releases/tag/b8730
- Licencia en el repositorio: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/blob/main/LICENSE
