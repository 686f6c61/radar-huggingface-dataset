# Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix

## Resumen

Qwen3.5-0.8B-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen3.5-0.8B preparada por Xylolabs para ejecutarse en hardware Tenstorrent (arquitecturas Tensix y Blackhole) mediante el stack tt-metal/ttnn. Concretamente, pesa las capas de atencion, DeltaNet y MLP a formato de bloque bloque-flotante `bfloat4_b` empaquetado en tiles de Tensix (`bfp4-packed/`), mientras que el resto de tensores permanecen en BF16/FP32. El resultado es un checkpoint de 1,554 GB que reduce el peso del modelo base para caber en aceleradores de bajo consumo.

El modelo hereda del Qwen3.5-0.8B la tarea de generacion de texto e imagen-a-texto (`image-text-to-text`) con una ventana de contexto y arquitectura que no se detallan en la informacion disponible. Su relevancia radica en que demuestra que un LLM de ~0,8 mil millones de parametros puede cuantizarse a 4 bits de bloque y ejecutarse en una sola chip Tenstorrent Blackhole `p300c` con 180 W TDP, manteniendo 0,999978 PCC por capa y coincidencia exacta de decodificacion greedy con Transformers en 32/32 tokens.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y MLP (segun tags y carpeta de cuantizacion) |
| Parametros totales | ~0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bloque flotante, tiles Tensix empaquetados); resto en BF16/FP32 |
| Idiomas soportados | no disponibles (evaluado en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El checkpoint no entrena desde cero: toma los pesos de Qwen/Qwen3.5-0.8B y aplica cuantizacion GPTQ a bloques `bfloat4_b` (block floating point de 4 bits con exponente compartido) sobre las capas de atencion, DeltaNet y MLP. Esas capas son el grueso computacional del modelo; los tensores restantes se conservan en BF16/FP32 para preservar precision. Los tiles cuantizados se almacenan en un layout nativo de Tensix (TTHW/`bfp4-packed`) que tt-metal y tt-embeddings consumen sin conversion en tiempo de ejecucion, aunque tambien pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq.

No se informa del numero de tokens de entrenamiento original del Qwen3.5-0.8B, ni de si hubo RLHF/DPO o SFT, ni de la composicion del dataset. La evaluacion de la cuantizacion se hizo sobre 16.312 posiciones en ingles y coreano (texto plano y plantilla de chat): la media de KL frente a BF16 es 0,0864 y el Top-1 es 83,04%. En hardware Blackhole `p300c` se verifico 0,999978 PCC en las capas 0, 12 y 23, y coincidencia exacta en 32/32 tokens con decodificacion greedy de Transformers.

## Capacidades

- Generacion de texto autoregresiva en modo texto e image-text-to-text (pipeline `image-text-to-text`), aunque la parte multimodal no se describe en detalle.
- Razonamiento y conversacion con plantilla de chat (evaluado con y sin plantilla).
- Capacidad multilingue parcial: la evaluacion de cuantizacion cubre ingles y coreano; no hay lista publica de idiomas soportados.
- Compatibilidad con decodificacion especulativa (campo `MTP off` en la tabla de rendimiento).
- Inferencia batching y traced decode en tt-metal/ttnn.
- No se menciona soporte de tool calling, function calling, agentes, thinking mode ni audio.

## Casos de uso

- Despliegue en Tenstorrent Blackhole: servir un LLM de 0,8B en una sola chip `p300c` con 47,5 W de consumo sostenido y 252,74 tok/s en decodificacion, adecuado para edge e inferencia de bajo coste energetico.
- Prototipado de pipelines de agentes: con contexto de chat y decodificacion a 225-252 tok/s en batch 1, el modelo puede sostener ciclos de tool use en local para pruebas antes de portar a modelos mayores.
- Asistentes de chat multilingues en ingles y coreano: el modelo se ha evaluado con plantilla de chat en ambos idiomas; util en escenarios donde el presupuesto de VRAM es minimo y la cuantizacion a 4 bits es la unica via viable.
- Razonamiento ligero on-premise: inferencia privada en centros de datos con TT-QuietBox 2 sin GPU Nvidia, cumpliendo requisitos de residencia de datos.
- Generacion de codigo y texto en entornos CI: con `tensix-runner` se puede lanzar de forma scriptada (`tensix-runner run ...`) para tareas acotadas de autocompletado o resumen.
- Investigacion en cuantizacion: punto de partida para reproducir el pipeline tensor-aligned GPTQ de tensix-bfp-gptq y comparar KL/Top-1 frente a BF16 en otros modelos.

## Benchmarks y rendimiento

Cuantizacion frente a BF16 (16.312 posiciones en ingles y coreano, texto plano y plantilla de chat):

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Attention, DeltaNet y MLP `bfloat4_b`; resto BF16/FP32; tiles Tensix | 1,554 | 0,0864 | 83,04 |

Rendimiento medido en una chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0, tensix-runner de 2026-12-15):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.981,06 | 225,63 | 185,49 | 252,74 | 47,5 | 0,188 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad tarea en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole (probado en `p300c`, 180 W TDP) y Tensix via tt-metal/ttnn. El modelo no esta pensado para GPU convencionales.
- VRAM estimada: no disponible; el checkpoint empaquetado ocupa 1,554 GB en disco y se carga en 1 chip Blackhole.
- GPU recomendadas: suite Tenstorrent (Blackhole `p300c`, TT-QuietBox 2). No se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; la evaluacion es sobre silicio Tenstorrent.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior), tt-metal, ttnn y tt-forge. Para investigacion tambien se puede desempaquetar a BF16 con tensix-bfp-gptq.
- Latencia y throughput: 6.981,06 tok/s en prefill pp512; 225,63 tok/s en tg128 con d=0 y 185,49 tok/s con d=4096; 252,74 tok/s sostenidos; 0,188 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | ~0,8B | no disponible | bfloat4_b (bloque 4 bits) | Apache 2.0 | Tenstorrent Blackhole/Tensix |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | BF16/FP32 | Apache 2.0 | GPU/CPU generica |
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix vs llama.cpp GGUF Q4 | ~0,8B | no disponible | Q4_K_M | Apache 2.0 (heredada) | CPU/GPU |

La comparativa con versiones GGUF Q4 y con el base BF16 es directa: el checkpoint de Xylolabs no persigue calidad adicional, sino ejecutar en silicio Tenstorrent. El base Qwen3.5-0.8B es el punto de referencia para cualquier portada a metal. No se conocen otros portados a Tensix publicos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se ha publicado evaluacion de sesgos; idem para toxicidad. El modelo base Qwen3.5-0.8B hereda los suyos, no analizados aqui.
- Alucinacion: incluso con 0,0864 de KL y 83,04% de Top-1 frente a BF16, la cuantizacion a 4 bits puede degradar respuestas largas y factuales; conviene validar casos de produccion con pruebas propias.
- Idiomas: la evaluacion cubre solo ingles y coreano. El rendimiento en castellano y otras lenguas no esta documentado en la model card.
- Contexto: no disponible; la ausencia de dato impide garantizar casos con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial con atribucion; el modelo base Qwen3.5-0.8B se cita en NOTICE. Es un proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- Hardware: el checkpoint no funciona en GPU convencionales sin conversiones adicionales; el flujo previsto es tensix-runner o desempaquetar a BF16 con tensix-bfp-gptq.
- Multimodal: el pipeline declarado es `image-text-to-text`, pero no se describe la torre visual ni ejemplos con imagen; no dar por hecho que funciona sin validacion.
- Versionado: la model card fija ttnn 0.83.0 y tensix-runner posteriores a 2026-12-15; versiones anteriores pueden no cargar los tiles empaquetados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
