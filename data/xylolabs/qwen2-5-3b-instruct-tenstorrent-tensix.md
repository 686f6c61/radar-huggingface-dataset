# Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-3B-Instruct-Tenstorrent-Tensix es una cuantizacion de los pesos de Qwen/Qwen2.5-3B-Instruct preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole y Wormhole). El modelo se distribuye como tiles Tensix empaquetados en dos precisiones de punto flotante por bloques: BFP4 (atencion en `bfloat8_b`, MLP en `bfloat4_b`) y BFP8 (atencion y MLP en `bfloat8_b`), manteniendo embeddings, normalizaciones y cabeza de salida en `bf16`.

El modelo base es el instruct de 3.090 millones de parametros de la familia Qwen2.5, con arquitectura transformer causal, RoPE, SwiGLU, RMSNorm, atencion con GQA (16 cabezas Q, 2 KV), 36 capas y 32.768 tokens de contexto. La cuantizacion busca habilitar inferencia de un LLM de 3B en hardware Tenstorrent con un consumo de 60-64 W por chip y una tasa de decodificacion de entre 67 y 92 tokens por segundo en batch 1.

Es relevante porque demuestra que el ecosistema de cuantizacion especifica para NPUs (block floating point nativo de Tensix) puede mantener calidad cercana a BF16 (KL de 0,00184 en BFP8 y 0,06836 en BFP4, con top-1 del 97,74 % y 87,45 % respectivamente) en un formato empaquetado listo para `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion QKV con bias y GQA (16 cabezas Q, 2 KV); 36 capas |
| Parametros totales | 3,09 mil millones (2,77 mil millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | Block floating point Tensix: BFP4 (atencion `bfloat8_b`, MLP `bfloat4_b`) y BFP8 (atencion y MLP `bfloat8_b`); embeddings, norms y head en `bf16` |
| Idiomas soportados | Mas de 29 idiomas segun el modelo base (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); repo en safetensors, tamano total 5,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-3B-Instruct es un transformer causal denso de 36 capas con atencion de grupo de consultas (GQA) de 16 cabezas de consulta y 2 de clave-valor, embedding de palabras atado, RoPE para codificacion posicional, activaciones SwiGLU y normalizacion RMSNorm. Fue entrenado por Alibaba Cloud en dos fases (preentrenamiento y postentrenamiento) sobre un corpus multilingue y con modelos expertos especializados en codigo y matematicas. La model card original cita mejoras en seguimiento de instrucciones, generacion de textos largos (mas de 8.000 tokens), comprension de datos estructurados y generacion de JSON, ademas de mayor robustez frente a diversidad de system prompts.

Sobre esa base, Xylolabs aplica una cuantizacion de punto flotante por bloques adaptada a las unidades Tensix. Los pesos se reorganizan en tiles Tensix empaquetados con una precision por carpeta: en BFP4 la atencion queda en `bfloat8_b` y el MLP en `bfloat4_b`; en BFP8 todo atencion y MLP va en `bfloat8_b`. Embeddings, normalizaciones y cabeza de salida se conservan en `bf16`. La cuantizacion se evalua con divergencia KL sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano con plantilla de chat, y se verifica que la decodificacion greedy-32 coincide con `transformers` 32/32 en ambas carpetas, con PCC por capa mayor o igual a 0,999960.

## Capacidades

- Generacion de texto en mas de 29 idiomas, incluido espanol.
- Razonamiento, matematicas y generacion de codigo (mejoras atribuidas a modelos expertos del modelo base).
- Seguimiento de instrucciones y generacion de textos largos (hasta 8.192 tokens de salida).
- Comprension y generacion de datos estructurados, especialmente JSON y tablas.
- Soporte de plantillas de chat y role-play mediante `apply_chat_template`.
- Contexto largo de hasta 32.768 tokens.
- Inferencia en NPUs Tenstorrent Blackhole y Wormhole con kernel `tensix-kernels` y runtime `tensix-runner`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en edge con NPU Tenstorrent: el modelo cabe en un unico chip Blackhole p300c con 60,9 W (BFP4) y sostiene 88,18 tok/s de decodificacion en tg128, adecuado para asistentes de voz o texto con presupuesto termico y electrico reducido.
- Generacion de codigo asistida en estaciones de trabajo con acelerador Tenstorrent: el modelo base destaca en codigo y el formato empaquetado permite ejecutarlo en local sin GPU, integrándolo en editores o pipelines internos.
- Procesamiento de documentos largos: con 32.768 tokens de contexto se pueden resumir contratos, informes o articulos extensos en una sola pasada, siempre que el runtime `tensix-runner` gestione la ventana completa.
- Extraccion de datos estructurados: generacion de JSON y tablas a partir de texto libre para pipelines ETL, aprovechando la mejora del modelo base en salidas estructuradas.
- Chatbot multilingue para atencion al cliente: el modelo cubre mas de 29 idiomas y puede atender conversaciones multi-turno con plantilla de chat, desplegado en un TT-QuietBox 2.
- Evaluacion de cuantizacion en investigacion: las dos carpetas BFP4 y BFP8 permiten comparar calidad (KL 0,06836 frente a 0,00184) y rendimiento (92,62 frente a 77,55 tok/s sostenidos) en el mismo hardware, util para estudios de compromiso precision-energia.
- Prototipado de inferencia de bajo consumo: con 0,657 J/token en BFP4, es adecuado para escenarios donde la energia por token es un requisito, como despliegues en borde o en laboratorios con restricciones electricas.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 2,782 | 3,916 |
| KL media a BF16 | 0,06836 | 0,00184 |
| Top-1 | 87,45 % | 97,74 % |
| Prefill pp512 (tok/s, 1 chip Blackhole) | 7.294,20 | 6.267,89 |
| Decode tg128 (tok/s) | 88,18 | 76,33 |
| Decode d4096 (tok/s) | 78,26 | 67,93 |
| Decode sostenido tg (tok/s) | 92,62 | 77,55 |
| Potencia (W) | 60,9 | 63,7 |
| Energia (J/token) | 0,657 | 0,822 |

Mediciones en Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada simple (MTP desactivado), con `tensix-runner` commit `b4c11bd`, `tensix-kernels` commit `02d7470` y TT-NN 0.83.0. La KL se calcula sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat. La coincidencia greedy-32 con `transformers` es 32/32 en ambas carpetas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/almacenamiento: 2,782 GB empaquetados en BFP4 y 3,916 GB en BFP8; el repo completo ocupa 5,9 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Blackhole (probado en TT-QuietBox 2, p300c con limite de placa de 180 W) y Wormhole, segun la model card.
- No cabe en GPU consumer en el sentido habitual: el formato son tiles Tensix empaquetados y no pesos safetensors estandar para CUDA; para GPU habria que usar el modelo base Qwen2.5-3B-Instruct en BF16 o cuantizaciones GGUF/AWQ independientes.
- Despliegue: `tensix-runner` con `tensix-kernels` y TT-NN 0.83.0. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Consumo y rendimiento: 60,9 W y 0,657 J/token en BFP4; 63,7 W y 0,822 J/token en BFP8; 92,62 y 77,55 tok/s sostenidos en batch 1.
- Descarga: `hf download Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir ...`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix (BFP4) | 3,09 B | 32.768 | Tiles Tensix empaquetados, NPU Tenstorrent | Apache 2.0 |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 | Safetensors BF16, GPU/CPU | Apache 2.0 |
| Cuantizaciones GGUF de Qwen2.5-3B-Instruct (Q4_K_M, Q8_0) | 3,09 B | 32.768 | GGUF, llama.cpp / CPU / GPU consumer | Apache 2.0 |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Safetensors BF16, GPU/CPU | Llama 3.2 Community License |

La comparativa con Llama-3.2-3B-Instruct se ofrece como referencia de categoria por tamano; no hay datos de benchmarks en la informacion disponible para comparar directamente el rendimiento de esta cuantizacion frente a esas alternativas.

## Limitaciones y advertencias

- El formato es especifico de Tenstorrent Tensix: no es directamente cargable en `transformers`, vLLM ni llama.cpp; requiere `tensix-runner` y `tensix-kernels`.
- La cuantizacion BFP4 degrada la calidad de forma apreciable (KL 0,06836, top-1 87,45 %) frente a BFP8 (KL 0,00184, top-1 97,74 %); para tareas sensibles a precision conviene BFP8.
- El modelo base de 3B tiene menor capacidad de razonamiento y conocimiento que modelos mayores; riesgo de alucinacion inherente a su tamano.
- La model card no documenta tool calling, function calling ni modo de razonamiento extendido; no asumir su disponibilidad.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento son de batch 1 con decodificacion trazada simple y MTP desactivado; el throughput en batch mayor o con MTP no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` segun el autor (Copyright 2026 Jiyong Youn y Xylolabs Inc.).
- No hay informacion sobre sesgos especificos de la cuantizacion; los sesgos del modelo base Qwen2.5-3B-Instruct aplican.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado en los tags: https://arxiv.org/abs/2407.10671
