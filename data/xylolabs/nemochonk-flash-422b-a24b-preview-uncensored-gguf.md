# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo original cuenta con 422.100 millones de parametros totales y 24.100 millones de parametros activos por token, y ha sido modificado mediante tecnicas de abliteration (ortogonalizacion de 106 escritores del residual-stream en BF16 frente al subespacio de rechazo) para eliminar respuestas de rechazo sin tocar los expertos enrutados MXFP4.

La relevancia actual de este lanzamiento reside en que ofrece cuantizaciones calibradas (con matriz de importancia, imatrix) desde MXFP4 (4,42 bits por peso) hasta IQ1_S (1,74 bits por peso) en un repositorio de 1.061,4 GB, pensadas para ejecutar un modelo de 422B en hardware de consumo o estaciones de trabajo con llama.cpp. Incluye 7 variantes de cuantizacion con metricas de calidad (KL divergencia y acuerdo top-1) medidas contra la referencia nativa.

El modelo base declara una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y modo de razonamiento configurable (low, high, max), orientado a cargas agenticas y de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con expertos enrutados en MXFP4 nativo |
| Parametros totales | 422.100 millones (metadatos del Hub: 422.234.747.987) |
| Parametros activos | 24.100 millones |
| Longitud de contexto | 1M tokens (modelo base); los ejemplos de llama.cpp usan 32.768 tokens |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF (multishard, sin chat template embebido; se aporta chat_template.jinja) |

## Arquitectura y entrenamiento

Arquitectura MoE con 422,1B de parametros totales y 24,1B activos por token, tokenizer n4-v6 con vocabulario de aproximadamente 262k entradas y ventana de contexto de 1M tokens. El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA en el marco del Nemotron Coalition. Soporta entrada de texto e imagen con salida de texto.

Sobre el modelo base mencionado, Xylolabs aplica una modificacion de abliteration: ortogonaliza 106 escritores del residual-stream en bloques 8 a 49 (en BF16) contra el subespacio de rechazo, dejando intactos los expertos enrutados MXFP4. Las cuantizaciones GGUF se calibran con imatrix e incluyen el esquema MXFP4_MOE, que preserva los expertos nativos en MXFP4 (4,25 bits) y mantiene las proyecciones no enrutadas en Q8_0. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Modo de razonamiento configurable por peticion: `low`, `high` (por defecto) y `max`, controlado mediante `reasoning_effort`.
- Fuerte orientacion a cargas agenticas y de programacion, con uso de herramientas multi-paso y tareas de horizonte largo (segun la model card del modelo base).
- Entrada multimodal: texto e imagen, con salida de texto (en el modelo base; los GGUF se comercializan como text-generation).
- Ventana de contexto extendida de hasta 1M tokens en el modelo base.
- Modelo "uncensored"/abliterated: eliminacion parcial de respuestas de rechazo mediante modificacion de pesos.
- Soporte de chat template externo (chat_template.jinja) en llama.cpp con `--jinja`.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se especifican capacidades de audio ni tool calling detallado en los datos disponibles.

## Casos de uso

- Programacion asistida en produccion: el modelo puede actuar como copiloto de codigo en editores o pipelines de CI/CD aprovechando el modo de razonamiento y la ventana de 1M tokens del base para repositorios completos, siempre que se disponga del hardware adecuado o de cuantizaciones agresivas.
- Flujos agenticos multi-paso: la model card del base destaca la fuerza del modelo en tareas de uso de herramientas multi-paso y horizonte largo, por lo que resulta adecuado para agentes que ejecutan cadenas de acciones sobre APIs.
- Analisis de documentos extensos: con hasta 1M tokens de contexto en el modelo base, se pueden ingerir informes, libros o expedientes completos en una sola pasada (los GGUF, en la practica, se ejecutan con ventanas menores segun hardware).
- Investigacion sobre alineacion y abliteration: al ser una variante uncensored con cuantizaciones publicadas y metricas de degradacion por tamano, sirve para estudiar el compromiso entre compresion y calidad conductual.
- Despliegue local en estaciones con GPUs modestas: las cuantizaciones IQ1_S (91,70 GB) e IQ1_M (104,62 GB) permiten ejecutar el modelo en configuraciones multi-GPU consumer (por ejemplo, varias RTX 4090/5090 con offload parcial), aunque con perdida notable de calidad.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y comparativas KL/top-1, utiles para investigadores que comparan esquemas GGUF.
- Generacion creative y roleplay sin filtros de rechazo: la naturaleza abliterated enruta este uso, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Los datos publicados miden calidad de cuantizacion frente al GGUF MXFP4+BF16 abliterated nativo (llama-perplexity, 160x512 tokens en WikiText-2, Mistral v15 chat y texto reservado):

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00263 | 98,14% | 7/7 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07213 | 91,33% | 7/7 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12733 | 87,91% | 7/7 |
| IQ2_XS | 138,22 GB | 2,62 | 0,48408 | 75,47% | 7/7 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69838 | 70,07% | 7/7 |
| IQ1_M | 104,62 GB | 1,98 | 0,85075 | 67,60% | 7/7 |
| IQ1_S | 91,70 GB | 1,74 | 1,15191 | 61,78% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del base solo describe fortalezas cualitativas (agentic y coding) sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~92 GB (IQ1_S) hasta ~233 GB (MXFP4_MOE) solo para pesos; hay que sumar KV cache y buffers, que se reducen con `-fa on` (flash attention) y con ventanas de contexto menores (32.768 tokens en el ejemplo oficial).
- Hardware de referencia del modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300.
- En GPU consumer: inviable en una sola unidad; solo con reparto en varias GPUs (varias RTX 4090/5090 con offload parcial o configs multi-GPU) y usando cuantizaciones agresivas (IQ2/IQ1), con calidad degradada (top-1 61,78%-75,47%).
- Opciones de despliegue: llama.cpp (b13439 o superior para el ejemplo), con `llama-server` y flags `--jinja`, `--chat-template-file`, `-ngl 99`, `-fa on`, `-fit off`, `-c 32768`; los tags mencionan `llama.cpp`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La descarga recomendada en la model card es la variante IQ3_XXS (175,21 GB, 4 shards) junto con chat_template.jinja.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF (este) | 422,1B | 24,1B | 1M (base); 32k en ejemplo GGUF | Mistral 5 Ecosystem Open-Weight License | Hugging Face, GGUF en 7 cuantizaciones |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo original) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base de esta cuantizacion) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

Otros modelos comparables de la misma categoria no estan disponibles en la informacion proporcionada; no se dispone de cifras de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos abliterated suelen reducir los filtros de rechazo y pueden devolver contenido sensible o inapropiado; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos de lenguaje; el modelo base esta declarado como no apto para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Limitaciones de contexto e idioma: el modelo base soporta 1M tokens, pero los ejemplos practicos de llama.cpp usan 32.768; la lista de idiomas no esta disponible.
- Restricciones de licencia: se rige por la Mistral 5 Ecosystem Open-Weight License; debe revisarse LICENSE.md y NOTICE antes de uso comercial.
- Caveats de produccion: los GGUF no incluyen chat template; sin `--jinja` y `--chat-template-file chat_template.jinja` las respuestas no terminan correctamente. Requiere llama.cpp b13439 o superior.
- Las cuantizaciones por debajo de ~3 bits/peso muestran degradacion apreciable (KL 0,48-1,15; top-1 61,78%-75,47%), por lo que no se recomiendan para tareas criticas.
- El repositorio ocupa 1.061,4 GB; es necesario descargar solo la shard o cuantizacion elegida.
- El modelo esta marcado como Preview y los ids internos y hashes de commit (`9f04c09b04`) indican que puede cambiar sin aviso.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Benchmark completo: BENCHMARKS.md (en el repositorio)
- Accuracy por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Chat template: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/chat_template.jinja
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/LICENSE.md
- Notice: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/NOTICE
- Manifest de checksums: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/MANIFEST
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
