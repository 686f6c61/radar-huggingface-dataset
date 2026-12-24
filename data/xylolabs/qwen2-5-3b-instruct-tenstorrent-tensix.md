# Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix

## Resumen
Qwen2.5-3B-Instruct-Tenstorrent-Tensix es una cuantizacion del modelo Qwen2.5-3B-Instruct desarrollada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole), mediante el formato block-floating-point y pesos empaquetados en tiles de Tensix. El modelo base, de Qwen (Alibaba Cloud), es un transformer causal de 3,09 mil millones de parámetros con contexto completo de 32.768 tokens y capacidad de generacion de hasta 8.192 tokens.

La relevancia de esta version esta en el formaro de cuantizacion especifico para hardware no GPU: en lugar de cuantizacion int8/int4 estandar de llama.cpp o vLLM, utiliza bfloat8_b y bfloat4_b por bloques, con distintos niveles de precision para atencion y MLP. La variante BFP4 reduce el peso empaquetado a 2,782 GB frente a los 3,916 GB de BFP8. El repositorio pesa 5,9 GB e integra ambas carpetas.

El modelo esta pensado para inferencia en chips Tenstorrent con el stack tt-metal/ttnn, mediante el ejecutable tensix-runner. Su licencia Apache 2.0 replica la del modelo base, y conserva el ajuste de instrucciones en 29 idiomas propios de Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, attention QKV bias y embeddings atados (Qwen2.5) |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens; generacion hasta 8.192 tokens (128K en el modelo base Qwen2.5 segun documentacion general) |
| Tipos de cuantizacion | Block-floating-point: BFP4 (atencion bfloat8_b, MLP bfloat4_b, embeddings/norms/head bf16) y BFP8 (atencion y MLP bfloat8_b, embeddings/norms/head bf16) |
| Idiomas soportados | 29 idiomas segun Qwen2.5 (espanol, ingles, chino, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, arabe, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles de Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |
| Capas | 36 |
| Cabezas de atencion | GQA: 16 cabezas de consulta, 2 de clave/valor |

## Arquitectura y entrenamiento
El modelo base Qwen2.5-3B-Instruct es un transformer causal con RoPE, activacion SwiGLU, normalizacion RMSNorm y atencion por grupos (GQA) con 16 cabezas Q y 2 KV. En esta version, Xylolabs no entrena desde cero: parte de los pesos del modelo base y aplica cuantizacion de tipo block-floating-point (BFP), documentada en el paper arXiv:2407.10671. Los pesos se empaquetan en tiles compatibles con el formato nativo de Tensix y se agrupan por nivel de precision. El repositorio incluye un NOTICE con las modificaciones, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.

El proceso de cuantizacion preserva las embeddings, las capas de normalizacion y la cabeza de salida en bf16, mientras que atencio y MLP se almacenan en precision reducida. La calidad de la cuantizacion se mide con la divergencia KL frente a bf16 en 8.188 posiciones sobre WikiText-2 y Wikipedia en coreano con plantilla de chat: 0,06836 de KL media y 87,45% Top-1 para BFP4; 0,00184 de KL media y 97,74% Top-1 para BFP8. La coincidencia de decodificacion greedy de 32 tokens con transformers es de 32/32 en un chip y TP2, y 31+1/32 en TP4, con una PCC minima por capa >= 0,999959.

## Capacidades
- Generacion de texto en modo chat mediante `apply_chat_template` de transformers.
- Razonamiento, codigo y matematicas reforzados en la familia Qwen2.5.
- Seguimiento de instrucciones mejorado y generacion de textos largos (mas de 8K tokens).
- Comprension de datos estructurados (tablas) y generacion de salida estructurada, especialmente JSON.
- Mayor robustez a variaciones de system prompt, util para role-play y chatbots.
- Multilingue en mas de 29 idiomas.
- Contexto largo de hasta 32.768 tokens, con generacion hasta 8.192 tokens.
- Ejecucion en NPU Tenstorrent Blackhole y Wormhole con el stack tt-metal/ttnn y tensix-runner.
- No se documenta soporte de tool calling, agentes, vision ni audio en esta cuantizacion.

## Casos de uso
- Inferencia local en Tenstorrent: desplegar el modelo directamente en un TT-QuietBox 2 con una o cuatro Blackhole para aplicaciones de chat on-premise, aprovechando el throughput medido de 88,18 tk/s en decode y 7.294 tk/s en prefill con BFP4 en un chip.
- Prototipado de modelos Qwen2.5 en hardware Tensix: usar bfp8-packed para mantener maximo fidelidad (97,74% Top-1) durante validacion de kernels o pipelines antes de bajar a BFP4 en produccion.
- Asistentes de chat en edge con contexto largo: los 32.768 tokens permiten conversaciones extensas con documentos largos integrados en el prompt, siempre que la app gestione el coste de memoria en los chips.
- Generacion de JSON y salidas estructuradas: usar el modelo como parser o generador de respuestas validables en una API interna, apoyandose en las mejoras de Qwen2.5 en generacion de formatos estructurados.
- Sustitucion de GPU por eficiencia energetica: con 0,657 J/token en BFP4 en un chip (60,9 W medios), el escenario es interesante para despliegues donde la energia por token sea el cuello de botella.
- Evaluacion de la propia cuantizacion: el script y las metricas de KL publicadas permiten construir comparativas internas entre BFP4 y BFP8 para tareas concretas.
- Servicios multilingues: usar el modelo en aplicaciones de atencion y soporte en espanol, frances, aleman, japones y otros idiomas de la lista Qwen2.5.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u equivalentes). Sin embargo, se publican metricas de fidelidad y rendimiento:

| Metrica | BFP4 (bfp4-packed/) | BFP8 (bfp8-packed/) |
|---|---:|---:|
| Tamano empaquetado (GB) | 2,782 | 3,916 |
| KL media frente a BF16 (8.188 posiciones) | 0,06836 | 0,00184 |
| Top-1 | 87,45% | 97,74% |
| Prefill pp512, 1 chip (tok/s) | 7.294,20 | 6.267,89 |
| Prefill pp512, 4 chips (tok/s) | 9.167,44 | 10.064,99 |
| Decode tg128, 1 chip (tok/s) | 88,18 | 76,33 |
| Decode tg128, 4 chips (tok/s) | 112,54 | 108,04 |
| Decode d4096, 1 chip (tok/s) | 78,26 | 67,93 |
| Decode d4096, 4 chips (tok/s) | 95,75 | 92,82 |
| Sustained tg, 1 chip (tok/s) | 92,62 | 77,55 |
| Sustained tg, 4 chips (tok/s) | 118,56 | 111,37 |
| Potencia 1 chip (W) | 60,9 | 63,7 |
| Potencia 4 chips (W) | 180,5 | 195,1 |
| Energia/token, 1 chip (J) | 0,657 | 0,822 |
| Energia/token, 4 chips (J) | 1,523 | 1,752 |

Mediciones en Blackhole p300c, limite 180 W por placa, batch 1, decode trazado sin MTP, TT-NN 0.83.0, tensix-runner (2026-12-14 a 2026-12-18).

## Requisitos de hardware
- GPU dedicadas: no aplica; el formato esta orientado a NPU Tenstorrent Tensix, no a CUDA.
- NPU soportadas: Tenstorrent Blackhole y Wormhole con tt-metal/ttnn; las metricas publicadas corresponden a Blackhole p300c y TT-QuietBox 2.
- Escalado multi-chip: configuraciones de 1, 2 y 4 chips con TP2/TP4 y FABRIC_1D_RING.
- Consumo: 60,9 W (1 chip, BFP4) y hasta 180,5 W / 195,1 W en TP4 (BFP4 / BFP8) segun la tabla del modelo.
- Opciones de despliegue: tensix-runner de Xylolabs; descarga via `hf download` seleccionando `bfp4-packed/*` o `bfp8-packed/*`.
- No hay constancia de soporte para vLLM, llama.cpp, Ollama o TGI con este formato empaquetado; el modelo base Qwen2.5-3B-Instruct si puede usarse en esos frameworks, pero las carpetas de este repo estan empaquetadas para Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---:|---:|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 3,09B | 32.768 | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | GPU CUDA, CPU |
| Qwen2.5-7B-Instruct | 7,6B aprox. | 32.768/128K segun config | Apache 2.0 | GPU CUDA, CPU |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community License | GPU CUDA, CPU |

La comparativa directa mas relevante es con el modelo base Qwen2.5-3B-Instruct: comparte arquitectura y licencia, pero la version de Xylolabs esta cuantizada y empaquetada para Tensix. Frente a Llama-3.2-3B-Instruct, este ultimo tiene mayor contexto (128K) pero licencia comunitaria con restricciones en lugar de Apache 2.0.

## Limitaciones y advertencias
- El repo no expone un tokenizer ni script de inferencia en transformers: los pesos estan empaquetados y requieren el stack tenstorrent (ttnn/tt-metal) y tensix-runner.
- Las metricas de calidad publicadas son de divergencia KL y Top-1 sobre dos corpus; no hay evaluaciones de benchmarks estandar como MMLU o HumanEval.
- La cuantizacion BFP4 introduce degradacion notable respecto a bf16 (Top-1 87,45% frente a 97,74% en BFP8); tareas sensibles pueden preferir BFP8.
- La coincidencia greedy es 31+1/32 en TP4 frente a 32/32 en 1c y TP2, por lo que el resultado puede variar ligeramente segun el numero de chips.
- El modelo base puede alucinar y tiene sesgos derivados de su entrenamiento; no se han documentado mitigaciones especificas en la card.
- Es un proyecto comunitario no afiliado ni respaldado por Tenstorrent; el soporte depende de Xylolabs/tensix-runner.
- El modelo base Qwen2.5-3B-Instruct tiene licencia Apache 2.0, pero conviene revisar NOTICE y condiciones del stack tt-metal por si hay terminos adicionales.
- Idiomas: la lista de 29 es del modelo base; no hay evaluacion especifica para esta cuantizacion en cada idioma.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Runner Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-tenstorrent-tensix/
- Paper de referencia (tecnica BFP): https://arxiv.org/abs/2407.10671
