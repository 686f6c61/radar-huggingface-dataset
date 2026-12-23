# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-it-GGUF es una coleccion de cuantizaciones GGUF del modelo google/gemma-4-26B-A4B-it, desarrollado por Google DeepMind. Se trata de la variante de arquitectura Mixture-of-Experts (MoE) de 26B parametros totales y 4B parametros activos de la familia Gemma 4, disenada para inferencia multimodal (texto e imagen) con soporte de razonamiento configurable y ventana de contexto de hasta 256K tokens.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de calidad frontier en hardware de consumo y estaciones de trabajo mediante llama.cpp, con cuantizaciones que van desde IQ2_M (10 GB) hasta Q8_0 (26,9 GB). El repositorio incluye proyecciones multimodales (mmproj) para entrada de imagen y un fichero imatrix de 113,89 MB que mejora la fidelidad de las cuantizaciones de baja precision.

El modelo base esta publicado bajo licencia Apache 2.0 y mantiene soporte multilingue en mas de 140 idiomas, con enfasis particular en ingles y coreano segun los materiales de evaluacion del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global completa) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medios de la familia Gemma 4) |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 ficheros en total) |
| Idiomas soportados | Mas de 140 idiomas en el modelo base; evaluacion del cuantizador en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en Q8_0 y BF16 para vision |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Esta combinacion permite manejar contextos de hasta 256K tokens con un coste computacional reducido en las capas locales. Al ser MoE, solo se activan aproximadamente 4B de los 26B parametros totales por token, lo que reduce drasticamente el coste de inferencia frente a un modelo denso equivalente.

La familia Gemma 4 se distribuye en variantes preentrenadas e instruction-tuned, con modos de razonamiento configurables (etiquetas think). El modelo base incorpora soporte nativo para el rol `system` en el chat template y capacidades de function calling. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador no detalla innovaciones adicionales mas alla de las del modelo upstream.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto e imagen con soporte de relacion de aspecto y resolucion variable; el modelo base tambien contempla video, y audio de forma nativa en las variantes E2B, E4B y 12B.
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de programacion segun la documentacion de Gemma 4.
- Soporte nativo de function calling / tool calling y flujos agenticos autonomos.
- Razonamiento multi-paso para agentes.
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol `system` en el chat template para conversaciones estructuradas.
- Ejecucion local en CUDA, Metal y CPU mediante llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 256K tokens de contexto, manteniendo el historial completo del cliente y el rol `system` para definir politicas de respuesta sin truncar informacion relevante.
- Generacion de codigo en produccion: el soporte nativo de function calling permite integrarlo en pipelines de CI/CD para revision automatica de codigo, generacion de tests y resumen de cambios en pull requests.
- Agentes autonomos multi-paso: con razonamiento configurable y tool calling, es adecuado para orquestar tareas que requieren planificacion, invocacion de herramientas externas y verificacion de resultados intermedios.
- Analisis de documentos con imagenes: la combinacion de entrada multimodal (mmproj Q8_0 o BF16) y contexto largo permite procesar capturas, diagramas tecnicos o formularios escaneados junto a texto extenso en un mismo flujo.
- Asistentes de investigacion multilingues: con soporte de mas de 140 idiomas, puede resumir, traducir y responder consultas sobre literatura tecnica en distintos idiomas dentro de la misma sesion.
- Despliegue en estaciones de trabajo y portatiles: las cuantizaciones Q4_K_M (17,7 GB) y Q5_K_M (19,9 GB) caben en GPUs de consumo de 24 GB, permitiendo ejecucion local sin dependencia de la nube para tareas de desarrollo y prototipado.
- Procesamiento de video y audio (solo si se usa el modelo base con las variantes que lo soportan nativamente): no disponible en esta cuantizacion GGUF, que se limita a texto e imagen segun el pipeline `image-text-to-text`.

## Benchmarks y rendimiento

El cuantizador publica metricas de fidelidad frente a la referencia BF16 completa en GPU, medidas sobre 8 conversaciones con chat template (4 en ingles, 4 en coreano, 8x1024 tokens):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs IQ2_M | 10,013 GB | 0,279313 | 83,32% |
| Xylolabs IQ3_XXS | 11,326 GB | 0,290664 | 82,17% |
| Xylolabs Q2_K | 11,872 GB | 0,169775 | 86,84% |
| Xylolabs Q3_K_M | 14,386 GB | 0,061478 | 92,49% |
| Xylolabs IQ4_XS | 14,965 GB | 0,030095 | 94,15% |
| Xylolabs Q4_K_S | 16,440 GB | 0,021641 | 95,38% |
| Xylolabs Q4_K_M | 17,725 GB | 0,020625 | 95,57% |
| Xylolabs Q5_K_M | 19,882 GB | 0,012776 | 96,67% |
| Xylolabs Q6_K | 23,172 GB | 0,008201 | 97,06% |
| Xylolabs Q8_0 | 26,860 GB | 0,007752 | 96,99% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo. Las cifras anteriores miden unicamente la divergencia de la cuantizacion respecto al BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde ~10 GB (IQ2_M) hasta ~27 GB (Q8_0), mas overhead de contexto KV cache que crece con la longitud de contexto configurada.
- GPUs recomendadas: A100, H100 o RTX 4090 para cuantizaciones Q6_K y Q8_0; RTX 3090/4090 de 24 GB para Q4_K_M y Q5_K_M; GPUs de 12-16 GB para Q2_K y Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M, y en GPUs de 16 GB con cuantizaciones de 3 bits o inferiores.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli), con soporte de CUDA, Metal y CPU; requiere llama.cpp en el commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para entrada multimodal es necesario pasar el sidecar `mmproj-gemma-4-26B-A4B-it-Q8_0.gguf` o `mmproj-gemma-4-26B-A4B-it-BF16.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B A4B IT (este, GGUF) | 26B totales / 4B activos (MoE) | 256K | Apache 2.0 | Hugging Face, llama.cpp |
| Gemma 4 12B | 12B (denso) | 128K | Apache 2.0 | Hugging Face, llama.cpp |
| Gemma 4 31B | 31B (denso) | 256K | Apache 2.0 | Hugging Face, llama.cpp |
| Gemma 4 E4B | 4B efectivos | 128K | Apache 2.0 | Hugging Face, llama.cpp |

La ventaja principal de la variante 26B A4B frente a la 31B densa es el menor coste de inferencia al activar solo ~4B parametros por token, manteniendo un contexto de 256K tokens. Frente a la 12B, ofrece mayor capacidad de parametros totales y contexto extendido. No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar las diferencias de calidad entre variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos de la familia Gemma heredan sesgos de los datos de entrenamiento de Google DeepMind.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en cuantizaciones de baja precision (IQ2_M, IQ3_XXS) la fidelidad al BF16 cae por debajo del 85% en top-1, lo que puede incrementar errores.
- Limitaciones de contexto o idioma: aunque el modelo base soporta mas de 140 idiomas, la evaluacion del cuantizador solo cubre ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` y la licencia upstream de Google Gemma 4 para condiciones adicionales.
- Caveat para produccion: las cuantizaciones de 2 y 3 bits presentan divergencias KL notables (hasta 0,29 en IQ3_XXS); para uso en produccion se recomienda Q4_K_M o superior.
- El soporte de audio y video mencionado en la familia Gemma 4 no esta disponible en esta cuantizacion GGUF, limitada a `image-text-to-text`.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card upstream (commit): https://huggingface.co/google/gemma-4-26B-A4B-it/blob/4d7ae4984b7db7de8f8457170b3f1a419ee76d52/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
