# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una version cuantizada de Qwen/Qwen3-8B-Base, el modelo base denso de 8.2B parametros de la generacion Qwen3, empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante formatos de bloque en coma flotante `bfloat4_b` y `bfloat8_b`. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente y no cuenta con afiliacion ni respaldo de Tenstorrent Inc.

El modelo resuelve un problema muy concreto: ejecutar un LLM de 8B en hardware Tenstorrent con un stack software propio (`tt-metal`, `ttnn`, `tt-forge`) sin recurrir a GPUs NVIDIA. Se ofrecen dos carpetas empaquetadas: una en BFP4 (6.404 GB, KL media de 0.04163) y otra en BFP8 (9.877 GB, KL media de 0.00161), ambas con atencion y MLP cuantizados y el resto de capas en BF16.

Es relevante porque demuestra que la cuantizacion por bloques de tipo BFP es viable en silicio Tensix con perdida de calidad medible y controlada, y porque publica datos de rendimiento reales sobre TT-QuietBox 2 (Blackhole `p300c`), incluyendo throughput, consumo y energia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32,768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point) en atencion y MLP; resto en BF16 |
| Idiomas soportados | No disponible en la ficha del cuantizado; el modelo base Qwen3 se entrena sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (desempaquetables a BF16 con `tensix_bfp.packed unpack`) |

Capas: 36. Tamano del repo en Hugging Face: 13.8 GB.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer causal denso de 36 capas con 8.2B parametros totales (6.95B sin contar embeddings), atencion con query-key layernorm y Grouped Query Attention con 32 cabezas de query y 8 de key/value. Qwen3 se preentreno sobre 36 billones de tokens en 119 idiomas con un pipeline de tres etapas: la primera centrada en modelado de lenguaje general, la segunda en razonamiento (STEM, codigo, logica) y la tercera en comprension de contexto largo, extendiendo las secuencias hasta 32k tokens. Los hiperparametros se ajustaron mediante estudios de scaling law diferenciados para modelos densos y MoE.

Sobre ese base, Xylolabs aplica una cuantizacion GPTQ con formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) orientada a la unidad Tensix de Tenstorrent. Solo se cuantizan las proyecciones de atencion y MLP; el resto de pesos permanece en BF16. La calidad se evalua con divergencia KL sobre 8,184 posiciones de texto plano en ingles y coreano: 0.04163 para BFP4 y 0.00161 para BFP8. La decodificacion greedy reproduce la salida de Transformers en 32 de 32 casos, con un PCC minimo por capa de al menos 0.999956.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3-8B-Base (sin ajuste de instrucciones: es un modelo base, no chat).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Capacidad de codigo y STEM derivada de la segunda etapa de preentrenamiento del base.
- Comprension de contexto largo hasta 32,768 tokens.
- Multilingue: el base cubre 119 idiomas; el cuantizado no declara lista propia de idiomas.
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor paralelismo (TP2 y TP4) y `FABRIC_1D_RING`.
- No incluye modo thinking, tool calling, vision ni audio: es un modelo base preentrenado, no un modelo instruct.

## Casos de uso

- Inferencia on-premise en aceleradores Tenstorrent: despliegue de un LLM de 8B en TT-QuietBox 2 (Blackhole `p300c`) usando `tensix-runner`, evitando dependencia de GPUs NVIDIA en entornos donde ya existe hardware Tensix.
- Evaluacion de cuantizacion BFP en silicio: comparar BFP4 frente a BFP8 en terminos de KL, throughput y energia por token para decidir el punto de operacion en produccion.
- Generacion de texto por lotes en contexto largo: el modelo mantiene 32,768 tokens de ventana, util para resumen o continuacion de documentos extensos en un nodo de 1 a 4 chips.
- Fine-tuning posterior sobre el base: al estar empaquetado en BFP, se puede desempaquetar a BF16 con `tensix_bfp.packed unpack` y reutilizar el checkpoint como punto de partida para ajuste especifico.
- Investigacion en formatos de bloque: el par de checkpoints BFP4/BFP8 con KL documentada sirve como referencia reproducible para estudiar el impacto de la cuantizacion por bloques en modelos densos de 8B.
- Servicio de bajo consumo energetico: con 83.9 W y 1.034 J/token en BFP4 a 1 chip, es adecuado para despliegues con restricciones termicas o de presupuesto electrico donde el throughput no es el cuello de botella.
- Benchmarking de compiladores y runtime: los datos de pp512, tg128 y decodificacion trazada permiten validar versiones de `ttnn` y `tt-metal` frente a una linea base conocida.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, clocks de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3,960.52 | 75.26 | 64.97 | 81.09 | 83.9 | 1.034 |
| `bfp4-packed/` | 2 | 4,742.52 | 106.51 | 89.02 | 117.57 | 141.9 | 1.207 |
| `bfp4-packed/` | 4 | 5,598.44 | 102.73 | 89.45 | 116.89 | 226.4 | 1.937 |
| `bfp8-packed/` | 1 | 3,303.14 | 50.73 | 45.23 | 53.71 | 87.4 | 1.628 |
| `bfp8-packed/` | 2 | 5,063.12 | 87.17 | 77.55 | 91.16 | 156.4 | 1.715 |
| `bfp8-packed/` | 4 | 5,619.20 | 95.39 | 86.39 | 103.49 | 246.0 | 2.377 |

Calidad de cuantizacion (KL media sobre 8,184 posiciones en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Attn y MLP `bfloat4_b`; resto BF16 | 6.404 | 0.04163 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto BF16 | 9.877 | 0.00161 |

Fidelidad: la decodificacion greedy coincide con Transformers en 32/32 casos, con PCC minimo por capa >= 0.999956. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c` en TT-QuietBox 2; se mencionan tambien Wormhole en las marcas registradas). No esta pensado para GPU NVIDIA ni CPU.
- Memoria: los pesos empaquetados ocupan 6.404 GB (BFP4) y 9.877 GB (BFP8); el repo completo en Hugging Face suma 13.8 GB.
- Escalado: configuraciones validadas con 1, 2 y 4 chips; TP2 y TP4 soportados con `FABRIC_1D_RING`.
- Despliegue: `tensix-runner` (>= ce67aea) sobre `ttnn`/`tt-metal`; descarga con `hf download` y desempaquetado a BF16 con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput observado: hasta 81.09 tok/s en estado estacionario con BFP4 a 1 chip y 117.57 tok/s a 2 chips; BFP8 alcanza 103.49 tok/s a 4 chips.
- Eficiencia: 1.034 J/token en BFP4 a 1 chip, frente a 1.628 J/token en BFP8 a 1 chip.
- No cabe en GPU de consumo: el formato y el runtime son especificos de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tensix-BFP8 | 8.2B | 32,768 | BFP4/BFP8 empaquetado para Tensix | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen/Qwen3-8B-Base | 8.2B | 32,768 | BF16, transformers | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8.2B | 32,768 | BF16, transformers | Apache 2.0 | Hugging Face |

La diferencia principal frente al base original es el formato de pesos y el runtime: el checkpoint de Xylolabs no se ejecuta con `transformers` directamente, sino con `tensix-runner` sobre Tenstorrent. Frente a Qwen3-8B (version post-entrenada), este es un modelo base sin ajuste de instrucciones. No se dispone de datos de benchmarks comparativos publicados para esta variante cuantizada.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni tiene formato de chat; requiere ajuste o prompting de continuacion.
- Solo se ejecuta en hardware Tenstorrent con el stack `tensix-runner`/`ttnn`; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion BFP4 introduce una divergencia KL de 0.04163, notablemente mayor que la de BFP8 (0.00161); en tareas sensibles conviene validar la calidad antes de elegir BFP4.
- La evaluacion de calidad se limita a 8,184 posiciones de texto plano en ingles y coreano; no hay cobertura documentada de codigo, matematicas ni otros idiomas.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El rendimiento medido depende de la version de `ttnn` (0.83.0) y de los commits citados; cambios en el runtime pueden alterar los numeros.
- Licencia Apache 2.0 heredada del base, con cambios documentados en `NOTICE`; revisar ese archivo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
