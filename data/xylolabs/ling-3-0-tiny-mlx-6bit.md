# Xylolabs/Ling-3.0-tiny-MLX-6bit

## Resumen

Ling-3.0-tiny-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, preparada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un MoE hibrido de razonamiento con 7,9 mil millones de parametros totales y solo 1,3 mil millones activados por token, disenado para despliegue local y en el borde con coste de inferencia reducido. Esta version concreta aplica cuantizacion OBS/GPTQ especifica para MLX, con pesos en safetensors y mapas de precision mixta que preservan determinadas capas en BF16.

La relevancia de esta variante radica en que permite ejecutar un modelo MoE de casi 8B con arquitectura de atencion hibrida en un MacBook o Mac mini, manteniendo una divergencia KL muy baja respecto al modelo BF16 de referencia (0,0168 en WikiText-2 y 0,0086 en chat de texto plano). Xylolabs publica ademas variantes de 4 y 8 bits para ajustar el equilibrio entre tamano y fidelidad numerica.

El modelo base integra atencion lineal KDA (Kimi Delta Attention) alternada 3:1 con MLA (Multi-Head Latent Attention) y un FFN MoE disperso de 128 expertos enrutados, con modo de razonamiento configurable por peticion mediante `enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido lineal con atencion KDA + MLA (3:1) y FFN disperso de 128 expertos; etiqueta `bailing_hybrid` en MLX |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token |
| Longitud de contexto | no disponible (la model card menciona un consumo pico de 8,34 GiB a 8K de contexto, pero no declara el maximo) |
| Tipos de cuantizacion | 6 bits con precision mixta (afin de grupo 64); variantes adicionales de 4 y 8 bits publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 6,6 GB |
| Libreria | mlx-lm (mencionado mlx-lm 0.32.2 en las pruebas) |
| Modelo base | inclusionAI/Ling-3.0-tiny (relacion: quantized) |

## Arquitectura y entrenamiento

Ling-3.0-tiny emplea una arquitectura de atencion hibrida lineal: bloques de 4 capas con 3 capas KDA (Kimi Delta Attention) seguidas de 1 capa MLA (Multi-Head Latent Attention). El FFN es un MoE disperso con 128 expertos enrutados donde cada token activa 8 expertos enrutados y 1 experto compartido. Esta combinacion busca equilibrar modelado de contexto largo y coste computacional con solo 1,3B parametros activos por token.

La cuantizacion de Xylolabs usa un mapa de precision mixta. Las proyecciones `embed_q` y `unembed_out` de las capas de atencion 3, 7, 11, 15, 19 y 23, junto con normas y convoluciones, permanecen en BF16/FP32 sin perdida para mantener compatibilidad con mlx-lm estandar. `lm_head`, las MLP de las capas y las proyecciones de atencion no especiales se cuantizan a 8 bits afin con group_size 64. Los `word_embeddings` y las proyecciones `switch_mlp` del MoE en las 23 capas se cuantizan a 6 bits afin con group_size 64. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con pipeline `text-generation`.
- Razonamiento hibrido: la model card del base indica soporte de respuestas rapidas y razonamiento multi-paso mediante modo pensamiento configurable por peticion con `enable_thinking`.
- Capacidades agenticas: el base declara desempeno en tareas de agente generales y seguimiento de instrucciones.
- Codigo y razonamiento matematico y cientifico, segun la descripcion del modelo base.
- Procesamiento de contexto largo mediante atencion lineal KDA combinada con MLA.
- Inferencia eficiente al activar solo 1,3B parametros por token.
- Idiomas y soporte explicito de tool calling/function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente local en portatil Apple Silicon: ejecucion de tareas multi-paso con modo pensamiento activable por peticion sobre mlx-lm, aprovechando que solo se activan 1,3B parametros por token y que el repositorio ocupa 6,6 GB.
- Asistente de programacion offline en MacBook: integracion via `mlx_lm.generate` o API local para autocompletado y explicacion de codigo sin conexion a servicios externos.
- Razonamiento matematico y cientifico de escritorio: uso del modo pensamiento para descomponer problemas complejos en un entorno local con 8,34 GiB de memoria pico a 8K de contexto.
- Prototipado de flujos agenticos en DGX Spark: la model card del base reporta 100-105 tokens/s en FP8 sobre DGX Spark, lo que permite iterar sobre pipelines de agentes sin depender de GPUs de centro de datos.
- Chat conversacional de bajo coste: el benchmark interno de chat en texto plano muestra un 96,29 % de acuerdo top-1 con el modelo BF16, lo que respalda su uso en conversacion multi-turno.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia de punto medio (6 bits) frente a las variantes de 4 y 8 bits para decidir el equilibrio entre 5,5 y 8,9 GB de disco.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion respecto al BF16 de referencia publicados por Xylolabs (WikiText-2 80x512, chat 37x512, prosa reservada 40x512; top-1 es acuerdo de prediccion, KL es divergencia):

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Reservado KL | Reservado top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (este repo) | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| MLX 8-bit | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |
| MLX 4-bit | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |
| BF16 (referencia) | — | — | — | — | — | — | — | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 6,6 GB; con precision mixta y overhead de ejecucion, se recomienda al menos 8 GB de memoria unificada en Apple Silicon dedicados al modelo.
- La model card del base reporta aproximadamente 8,34 GiB de memoria pico a 8K de contexto, lo que encaja en equipos Apple Silicon con 16 GB o mas de memoria unificada.
- Hardware validado para el modelo base: NVIDIA DGX Spark, Apple Silicon MacBook y Mac mini.
- Rendimiento reportado para el modelo base en FP8: 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un M4 Pro MacBook. No se han publicado cifras de rendimiento especificas para esta cuantizacion de 6 bits.
- Despliegue: libreria MLX (`mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-6bit`), con soporte en mlx-lm 0.32.2. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan declaradas para este formato safetensors/MLX.
- En GPUs consumer NVIDIA no es directamente desplegable este repositorio MLX: para esas plataformas el modelo base ofrece pesos BF16, FP8 e INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-6bit | 7,9B | 1,3B | no disponible | KL 0,0168 WikiText-2 vs BF16; 6/7 answer check | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-MLX-8bit | 7,9B | 1,3B | no disponible | KL 0,0111 WikiText-2; 6/7 answer check | MIT | Hugging Face (MLX) |
| Ling-3.0-tiny-MLX-4bit | 7,9B | 1,3B | no disponible | KL 0,0612 WikiText-2; 6/7 answer check | MIT | Hugging Face (MLX) |
| inclusionAI/Ling-3.0-tiny (BF16/FP8/INT4) | 7,9B | 1,3B | no disponible | referencia BF16 (6/7 answer check) | no disponible en la informacion proporcionada | Hugging Face y ModelScope |

No se ha aportado informacion sobre modelos de otras familias con los que comparar.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible frente al BF16: el KL de WikiText-2 pasa de 0,0111 en 8 bits a 0,0168 en 6 bits, y a 0,0612 en 4 bits.
- La exactitud de las proyecciones `embed_q` y `unembed_out` se mantiene en BF16 por compatibilidad con mlx-lm; el resto de componentes pierde precision de forma no uniforme.
- El formato safetensors MLX y la etiqueta `bailing_hybrid` requieren versiones recientes de mlx-lm; no hay soporte declarado para otros motores de inferencia.
- El modelo base no publica idiomas soportados; no se puede asumir cobertura multilingue sin validacion propia.
- No se dispone de datos de sesgo, riesgo de alucinacion ni evaluaciones de seguridad para el modelo base o esta cuantizacion.
- La licencia MIT facilita el uso comercial, pero conviene verificar los terminos del modelo base inclusionAI/Ling-3.0-tiny, cuyo texto de licencia no aparece en la informacion proporcionada.
- Las cifras de throughput citadas (100-105 tokens/s en DGX Spark y 86-90 tokens/s en M4 Pro) corresponden al modelo base en FP8, no a esta cuantizacion de 6 bits.
- El recuento de parametros de 7,9B procede de la model card del base; el campo de parametros de Hugging Face no esta verificado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope de inclusionAI: https://modelscope.cn/organization/inclusionAI
- OpenRouter (Ling-3.0-tiny, tier gratuito): https://openrouter.ai/inclusionai/ling-3.0-tiny:free
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: disponible en el repositorio como BENCHMARKS.md, sin URL directa en la informacion proporcionada
