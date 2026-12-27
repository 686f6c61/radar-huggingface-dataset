# Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs Qwen2.5-3B-Instruct-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-3B-Instruct, empaquetada especificamente para las NPU Tensix de Tenstorrent (familia Blackhole y Wormhole). El trabajo lo firma Xylolabs (con modificaciones acreditadas a Jiyong Youn), como proyecto comunitario independiente no afiliado a Tenstorrent Inc. El modelo base es un transformer causal de 3.090 millones de parametros (2.770 millones sin embeddings), 36 capas, atencion con GQA (16 cabezas Q, 2 KV), RoPE, SwiGLU y RMSNorm.

La particularidad de esta ficha no esta en el modelo base, que es un instruct de 3B de sobra conocido, sino en el formato de pesos: tiles Tensix empaquetados con aritmetica de bloque en coma flotante (BFP). Hay dos variantes por carpeta: `bfp4-packed/`, que usa `bfloat8_b` en atencion y `bfloat4_b` en MLP (embeddings, normas y cabeza en `bf16`), y `bfp8-packed/`, con `bfloat8_b` en atencion y MLP. La primera ocupa 2,782 GB empaquetados y la segunda 3,916 GB.

Es relevante para desarrolladores que trabajan con aceleradores Tenstorrent, porque permite ejecutar un instruct de 3,09B en Blackhole con decodificacion a 88-118 tok/s segun el numero de chips, con perdidas controladas frente a BF16 (KL media de 0,06836 en BFP4 y 0,00184 en BFP8 sobre 8.188 posiciones). No es un formato util para GPU convencionales: los pesos no son safetensors estandar cargables por `transformers`, sino tiles listos para `tensix-runner` y TT-NN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, GQA y embeddings ligados |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (el material de la serie Qwen2.5 llega a 128K; el modelo base de 3B declarado aqui: 32.768) |
| Tipos de cuantizacion | BFP4 (`bfloat8_b` en atencion, `bfloat4_b` en MLP, `bf16` en embeddings/normas/cabeza) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | No disponible en esta ficha (el Qwen2.5 base soporta mas de 29 idiomas) |
| Licencia | Apache 2.0, heredada del modelo base; modificaciones reflejadas en `NOTICE` (Copyright (c) 2026 Jiyong Youn, Xylolabs Inc.) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`), formato propietario para TT-NN/tt-metal; no safetensors estandar |

## Arquitectura y entrenamiento

Arquitectura del modelo base: transformer causal de 36 capas, 16 cabezas de atencion para Q y 2 para KV (GQA), RoPE, SwiGLU, RMSNorm con sesgo en QKV y embeddings de palabra ligados. El modelo Qwen2.5-3B-Instruct se entreno en dos fases (preentrenamiento y postentrenamiento), con mejoras del autor en conocimiento, codigo, matematicas, seguimiento de instrucciones y generacion de textos largos.

Sobre el trabajo de Xylolabs: los pesos han sido cuantizados a punto flotante de bloque (`bfloat4_b`/`bfloat8_b`) y reempaquetados como tiles Tensix para ejecutarse en NPU Blackhole y Wormhole mediante `tt-metal`, `ttnn` y `tensix-runner`. No se documenta en la informacion disponible el metodo exacto de cuantizacion (no se confirma QAT ni un procedimiento concreto de calibracion) ni los datos de entrenamiento del modelo base, mas alla de la referencia al blog y al repositorio de Qwen2.5. Las metricas de fidelidad frente a BF16 se miden con KL sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, con plantilla de chat: 0,06836 (top-1 87,45 %) para BFP4 y 0,00184 (top-1 97,74 %) para BFP8.

## Capacidades

- Generacion de texto e instrucciones conversacionales en formato instruct, con soporte de `apply_chat_template`.
- Razonamiento, codigo y matematicas: el modelo base Qwen2.5-3B-Instruct incorpora expertos especializados en esos dominios.
- Generacion de textos largos (hasta 8.192 tokens de salida) y comprension de datos estructurados, en particular tablas y salidas JSON.
- Capacidad multilingue heredada del modelo base (mas de 29 idiomas), aunque esta ficha no enumera el subconjunto exacto validado.
- Resistencia a la diversidad de system prompts, que el autor presenta como mejora de rol y de condicionamiento.
- Ejecucion en NPU Tenstorrent con decodificacion trazada y opcion de paralelismo tensorial TP2/TP4 en Blackhole.
- No se documenta tool calling, vision, audio ni modo de pensamiento explicito en la informacion disponible de esta ficha.

## Casos de uso

- Inferencia en blacos Tenstorrent: despliegue del instruct en un TT-QuietBox 2 o en una placa Blackhole p300c para servicios internos de generacion de texto, aprovechando 88,18 tok/s de decodificacion a 1 chip y 112,54 tok/s en TP4 con BFP4.
- Evaluacion de precision de cuantizacion: comparar `bfp4-packed/` y `bfp8-packed/` con KL media y top-1 frente a BF16 para decidir la variante en funcion del presupuesto de memoria (2,782 GB frente a 3,916 GB) y de tolerancia a deriva.
- Generacion de codigo y automatizacion en entornos con restricciones de energia: a 0,657 J/tok (BFP4, 1 chip) el modelo permite servir peticiones de programacion en nodos de baja potencia, aunque con la perdida de fidelidad que implica BFP4.
- Extraccion y transformacion de datos estructurados: generacion de JSON y parseo de tablas en pipelines internos, aprovechando la mejora del base en salidas estructuradas.
- Atencion al cliente y chat multi-turno con prompts de sistema variados: el base esta ajustado para control de rol y resistencia a diversidad de system prompts; con 32.768 tokens de contexto caben conversaciones largas y documentos de referencia.
- Prototipado de aplicaciones agenticas en NPU: validar el comportamiento de un 3B instruct en rutas de multi-step reasoning sobre hardware Tenstorrent antes de portar a una NPU de mayor capacidad.
- Clasificacion y resumen de documentos multilingues: uso del multilingue heredado para resumenes y reescritura por lotes, ejecutando en paralelo con TP2/TP4.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (Blackhole p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Formato | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 7.294,20 | 88,18 | 78,26 | 92,62 | 60,9 | 0,657 |
| `bfp4-packed/` | 4 | 9.167,44 | 112,54 | 95,75 | 118,56 | 180,5 | 1,523 |
| `bfp8-packed/` | 1 | 6.267,89 | 76,33 | 67,93 | 77,55 | 63,7 | 0,822 |
| `bfp8-packed/` | 2 | 7.584,13 | 93,60 | 78,29 | 97,54 | 107,0 | 1,097 |
| `bfp8-packed/` | 4 | 10.064,99 | 108,04 | 92,82 | 111,37 | 195,1 | 1,752 |

Fidelidad frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs BFP4 | 2,782 | 0,06836 | 87,45 % |
| Xylolabs BFP8 | 3,916 | 0,00184 | 97,74 % |

La decodificacion greedy de 32 tokens coincide con `transformers` en 32/32 (1 chip y TP2) y 31+1/32 (TP4), con PCC minima por capa >= 0,999959. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent. El autor da cifras para Blackhole (TT-QuietBox 2, p300c con limite de 180 W) y lista distintos modelos/familias (Blackhole, Wormhole) como compatibles, pero solo publica medidas en Blackhole.
- Memoria en disco/antes de cargar: 2,782 GB (BFP4) y 3,916 GB (BFP8) empaquetados; tamanio total del repo 5,9 GB.
- Configuraciones de chips: 1, 2 y 4 chips para BFP8; 1 y 4 chips para BFP4 (con datos de TP2/TP4 citados en la nota de reproducibilidad).
- No cabe en GPU convencionales en este formato: no es un safetensors estandar, sino tiles Tensix; para GPU hay que recurrir al modelo base Qwen/Qwen2.5-3B-Instruct o a conversiones propias.
- Opciones de despliegue: `tensix-runner` (incluye el prompt de quickstart agente), TT-NN/tt-metal, y la guia del Model Zoo de Xylolabs. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: prefill pp512 de 7.294 a 10.065 tok/s; decodificacion de 76,33 a 118,56 tok/s; energia por token entre 0,657 y 1,752 J/tok segun variante y chips.
- Dependencias: TT-NN 0.83.0 y `tensix-runner` (fuentes del 2026-12-14 a 2026-12-18); para el modelo base, `transformers` >= 4.37.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Qwen2.5-3B-Instruct-Tenstorrent-Tensix | 3,09B | 32.768 | Tiles Tensix BFP4/BFP8 empaquetados | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 (hasta 128K en la serie) | Safetensors BF16 | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros cuantizados de Qwen2.5-3B-Instruct para GPU | 3,09B | 32.768 | GGUF, AWQ, GPTQ (segun autor) | Apache 2.0 | No disponible en la informacion consultada |

Datos de rendimiento comparado: el autor ofrece solo la comparacion frente a BF16 del mismo modelo (KL y top-1), no frente a otros modelos o cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion BFP4 degrada la fidelidad: KL media 0,06836 y top-1 87,45 % frente a BF16, frente a 0,00184 y 97,74 % de BFP8. Para tareas sensibles es recomendable BFP8.
- Formato no portable: los pesos no cargan en `transformers`, vLLM ni llama.cpp; requieren TT-NN y `tensix-runner` sobre NPU Tenstorrent. El titulo de la ficha habla de lineas de contexto de la serie; el modelo base de 3B declarado en la informacion disponible es de 32.768 tokens, no de 128K.
- El contexto y la generacion maxima declarados en la model card son 32.768 tokens y 8.192 tokens de salida; las cifras de 128K corresponden a la serie Qwen2.5 y no deben asumirse para este 3B.
- Licencia Apache 2.0 con modificaciones acreditadas en `NOTICE`; es un proyecto comunitario independiente y no hay afiliacion ni respaldo de Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion tipico de un 3B instruct: la cuantizacion no elimina las limitaciones de un modelo pequenio, y BFP4 las acentua.
- Los datos de benchmarks se miden en WikiText-2 y Wikipedia en coreano con plantilla de chat; no hay evaluacion de tareas (codigo, matematicas) publicada para este paquete.
- Las cifras de rendimiento dependen de versiones concretas (TT-NN 0.83.0, `tensix-runner` de diciembre de 2026) y de las condiciones de la placa p300c; no hay garantia de reproducibilidad en otras versiones.
- No se documentan idiomas validados ni comportamiento con tool calling o agentes en esta ficha; no asumir soporte de function calling sin verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Articulo referenciado en tags: arXiv:2407.10671
