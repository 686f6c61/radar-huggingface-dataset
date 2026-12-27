# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen
Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo de lenguaje Ornith 1.5 35B A3B (desarrollado por ornith-ai), preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole). El paquete contiene unicamente el decodificador de texto, con pesos empaquetados en formato de coma flotante por bloques (block-floating-point): `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atencion, expertos compartidos y cabeza LM, con el resto de tensores en BF16.

El modelo base es un transformer de tipo MoE (mixture of experts) de 35B de parametros totales con aproximadamente 3B activos por token, segun la nomenclatura A3B. Esta cuantizacion busca hacer viable la inferencia de ese tamano sobre hardware Tensix con un coste energetico reducido: el repo pesa 21,2 GB empaquetados y la perdida media medida en KL frente a BF16 es de 0,058 sobre 8.188 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B en NPUs Tenstorrent Blackhole (hasta TP4 chips) con throughput de decodificacion de 76 a 108 tok/s segun configuracion, ofreciendo una alternativa especifica de hardware frente al ecosistema GPU habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), decodificador de texto |
| Parametros totales | 35B (segun nomenclatura 35B-A3B del base) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se evaluo hasta 4.096 tokens en las pruebas de decodificacion) |
| Tipos de cuantizacion | Block-floating-point Tensix: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos compartidos, LM head), BF16 para tensores restantes |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT (heredando componentes Qwen3.5 bajo Apache 2.0, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Tensix tiles empaquetados (formato propietario de Tenstorrent), unpackable a BF16 con `tensix_bfp.packed unpack`; repo en safetensors |
| Tamano del repo | 21,2 GB |
| Hardware objetivo | Tenstorrent Blackhole (Tensix NPUs) |

## Arquitectura y entrenamiento
El modelo base Ornith-1.5-35B-A3B emplea una arquitectura MoE con expertos enrutados y expertos compartidos, segun se deduce de la forma en que esta cuantizado este paquete: los expertos enrutados usan `bfloat4_b` mientras la atencion, los expertos compartidos y la cabeza LM usan `bfloat8_b`. El modelo incorpora componentes heredados de Qwen3.5 (con licencia Apache 2.0), tal como declara el `NOTICE` del repo.

Este paquete en concreto es una cuantizacion post-entrenamiento realizada por Xylolabs usando su pipeline `tensix-bfp-gptq`, que convierte los pesos BF16 a formatos block-floating-point especificos de Tensix con tiles empaquetados. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF/DPO. La calidad de la cuantizacion se mide como KL divergence media frente al BF16 original (0,058006 sobre 8.188 posiciones), y se verifico que la decodificacion trazada (traced) coincide con la eager en 32 de 32 tokens greedy.

## Capacidades
- Generacion de texto en ingles y coreano.
- Modelo de tipo MoE con ~3B parametros activos, optimizado para inferencia de bajo coste.
- Capacidades de razonamiento y generacion de codigo atribuibles al modelo base (no se detallan benchmarks concretos en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales: no (el paquete contiene unicamente el decodificador de texto).
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion sobre NPUs Tenstorrent Tensix mediante `tensix-runner` (v0.2.0+), con soporte de parallelismo por tensor (TP2, TP4) y kernels trazados.

## Casos de uso
- Inferencia de bajo consumo en NPUs Tenstorrent: en escenarios donde el coste energetico importa (187,7 W y 1,722 J/token medidos en TP4), este paquete permite servir un MoE de 35B sin GPU tradicional.
- Despliegue on-premise en bastidores Tenstorrent Blackhole (por ejemplo TT-QuietBox 2): la combinacion de `tensix-runner` y `tt-metal` permite ejecutar decodificacion con throughput de 76-108 tok/s por secuencia.
- Generacion de texto en ingles y coreano: chat, resumenes y generacion de contenido en ambos idiomas, con contexto evaluado hasta 4.096 tokens.
- Investigacion en cuantizacion block-floating-point: el repo incluye `BENCHMARKS.md` con comparaciones KL por rol de tensor, util para evaluar pipelines de cuantizacion GPTQ sobre MoE.
- Prototipos de modelos de lenguaje en entornos sin GPU: util para equipos que trabajen con hardware Tenstorrent y necesiten un modelo de ~35B de referencia.
- Integracion en pipelines de agentes automatizados: puede invocarse desde scripts o runners CLI (`tensix-runner run`) en flujos de generacion por lotes.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`, `--kernels`):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.441,02 | 76,14 | 75,35 | - | - | - |
| 2 | 2.219,78 | 105,12 | 104,16 | - | - | - |
| 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 187,7 | 1,722 |

Calidad de cuantizacion: KL media frente a BF16 = 0,058006 (8.188 posiciones en ingles y coreano). Coincidencia traced vs eager: 32/32 tokens greedy.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Blackhole (chips `p300c`). No se menciona soporte para GPU, CPU ni Wormhole.
- Configuraciones soportadas: 1, 2 o 4 chips (TP1, TP2, TP4). TP4 usa `FABRIC_1D_RING` segun la nota del autor.
- VRAM/espacio: el paquete empaquetado ocupa 21,242 GB; puede desempaquetarse a BF16 con `tensix_bfp.packed unpack` (requeriria aproximadamente el doble).
- Despliegue: `tensix-runner` v0.2.0+ (CLI); tambien via `tensix-bfp-gptq` para unpack. No se indica soporte con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: ver tabla de benchmarks (pp512 de 1.441 a 2.837 tok/s; decodificacion de 76 a 108 tok/s).
- Consumo: 187,7 W en TP4; 1,722 J/token en decodificacion sostenida.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B / ~3B | no disponible | Tenstorrent Blackhole (1-4 chips) | MIT (componentes Qwen3.5 Apache 2.0) | Hugging Face, 21,2 GB |
| ornith-ai/Ornith-1.5-35B-A3B (base BF16) | 35B / ~3B | no disponible | GPU/NPU segun cuantizacion | MIT | Hugging Face |
| Otros modelos MoE ~35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo decodificador de texto: este paquete excluye cualquier componente de vision que pudiera existir en el base.
- Solo soporta ingles y coreano; otros idiomas no estan garantizados.
- Requiere hardware Tenstorrent; no es una cuantizacion generica tipo GGUF y no funciona con vLLM, llama.cpp u Ollama.
- Cuantizacion BFP4/BFP8: existe una perdida (KL 0,058 frente a BF16) que puede afectar tareas sensibles a precision.
- La verificacion de equivalencia solo cubrio 32 tokens greedy; no hay evaluaciones amplias de tareas publicadas.
- Licencia: el repo declara MIT, pero los componentes heredados de Qwen3.5 mantienen Apache 2.0 (ver `UPSTREAM_QWEN_LICENSE` y `NOTICE`). El uso comercial exige cumplir ambas condiciones y citar el modelo base.
- El modelo base Ornith debe citarse obligatoriamente segun el autor.
- No es un producto oficial de Tenstorrent; proyecto independiente sin afiliacion ni respaldo.
- El numero de descargas (2) y likes (0) sugiere que el paquete no ha sido ampliamente validado por la comunidad; conviene tratar el despliegue como experimental.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Run guide (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
