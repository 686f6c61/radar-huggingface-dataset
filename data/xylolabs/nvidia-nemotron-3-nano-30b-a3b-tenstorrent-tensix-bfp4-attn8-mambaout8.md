# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

Este repositorio contiene una exportacion cuantizada en formato block-floating-point para hardware Tenstorrent Tensix del modelo NVIDIA-Nemotron-3-Nano-30B-A3B, un transformer MoE de la familia Nemotron 3 de NVIDIA. El modelo original se distribuye en BF16, pero esta variante, preparada por Xylolabs, reformatea los pesos para su ejecucion en aceleradores Tenstorrent (Tensix, Blackhole y Wormhole) mediante el stack tt-metal/ttnn.

El problema que resuelve es permitir la inferencia de un MoE de 30B totales con solo 3B parametros activos sobre hardware no-GPU de Tenstorrent, usando precisiones reducidas bfloat4_b/bfloat8_b para los pesos clave. El empaquetado `bfp4-packed/` ocupa 19,0 GB y reporta una divergencia media de KL de 0,0524 respecto al modelo BF16 de referencia.

Es relevante ahora porque muestra un camino practico para desplegar modelos abiertos de NVIDIA en aceleradores dedicados de IA con bajo consumo energetico, con benchmarks medidos en Blackhole p300c a 180 W TDP y throughput de decodificacion de 130-185 tok/s segun el numero de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Mamba-2 y atencion (base NVIDIA-Nemotron-3-Nano-30B-A3B) |
| Parametros totales | Segun nombre del modelo base: 30B (sin verificar en esta ficha) |
| Parametros activos | Segun nombre del modelo base: 3B (sin verificar en esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point: `bfloat4_b` (Mamba-2 in, expertos enrutados y compartidos up/down), `bfloat8_b` (atencion y Mamba-2 out), resto `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, ja, it (la evaluacion KL incluye tambien coreano) |
| Licencia | nvidia-nemotron-open-model-license (otra, con terminos privativos); scripts auxiliares Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/`, formato especifico para Tenstorrent Tensix (`ttnn`/`tt-metal`) |

## Arquitectura y entrenamiento

El modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` es un Mixture-of-Experts (MoE) con 30B parametros totales y 3B activos, que combina bloques de atencion con bloques Mamba-2 segun se desprende de la descripcion de la cuantizacion (Mamba-2 in/out y capas de atencion diferenciadas). La cuantizacion aplicada es block-floating-point (BFP): los tensores mas sensibles, como los expertos enrutados y compartidos y las proyecciones de entrada de Mamba-2, se almacenan en `bfloat4_b`, mientras que la atencion y la salida de Mamba-2 usan `bfloat8_b` para limitar la degradacion; el resto de tensores permanece en `bf16`/`fp32`.

La evaluacion de calidad se realizo comparando el modelo BFP4 frente al BF16 de referencia, con una divergencia media de KL de 0,0524 sobre 8.188 posiciones de texto plano en ingles y surcoreano (WikiText-2 y Wikipedia en coreano). Detailos sobre datos de entrenamiento, tokens, composicion del dataset o metodos de alineacion (RLHF/DPO) no se proporcionan en la informacion disponible.

## Capacidades

- Generacion de texto autoregressiva en seis idiomas europeos y asiaticos (en, es, fr, de, ja, it, con evaluacion adicional sobre coreano).
- Razonamiento y generacion de codigo heredados del modelo base Nemotron 3, aunque no se detallan en la model card de esta exportacion.
- Inferencia en hardware Tenstorrent Tensix mediante el stack `ttnn`, `tt-metal` y `tt-forge`.
- Ejecucion con trazas (`--trace`) y kernels personalizados (`tensix-kernels`) para optimizar decodificacion.
- Compatibilidad parcial con modelos de 32 capas (se reporta paridad de 31/32 en decodificacion greedy frente al BF16).
- Soporte de paralelismo de tensor (TP2, TP4) medido en Blackhole p300c.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extenido en esta exportacion especifica.

## Casos de uso

- Despliegue en equipos Tenstorrent dedicados (TT-QuietBox 2, Blackhole p300c): el modelo cabe en una o varias tarjetas Tensix y ofrece 130-185 tok/s de decodificacion con 61-111 W de consumo, ideal para laboratorios con hardware Tenstorrent.
- Investigacion en cuantizacion BFP para hardware no-GPU: permite reproducir los resultados de KL 0,0524 frente a BF16 y estudiar el impacto de `bfloat4_b`/`bfloat8_b` en capas MoE y Mamba-2.
- Inferencia de bajo consumo energetico en entornos edge o embebidos con Blackhole: 0,459 J/token en single-chip lo hace competitivo para despliegues con presupuesto termico bajo (180 W TDP).
- Servicio de generacion de texto multilingue (ingles, espanol, frances, aleman, japones, italiano) en aplicaciones internas con hardware Tenstorrent, usando `tensix-runner` o `oTensix` como runtime.
- Evaluacion comparativa de MoE en hardware alternativo a GPU: util para benchmark de stacks Tenstorrent frente a vLLM/llama.cpp sobre el mismo modelo base.
- Integracion en prototipos de asistentes conversacionales de 30B activando solo 3B por token, con coste por inferencia reducido.
- Experimentacion con paralelismo de tensor TP2/TP4 para escalar throughput en clusters Tensix sin degradar la energía por token en exceso.

## Benchmarks y rendimiento

Mediciones sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, `--kernels` con traza, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| 2 (TP2) | - | 185,60 | 182,76 | 111,1 | 0,599 |
| 4 (TP4) | - | 127,17 | 127,11 | 177,8 | 1,398 |

Metricas de calidad de la cuantizacion: KL medio 0,0524 sobre 8.188 posiciones en ingles y coreano; paridad PCC 0,999989 por capa; 31 de 32 salidas greedy coinciden con el BF16 de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional, ya que el modelo esta orientado a hardware Tenstorrent Tensix; el paquete `bfp4-packed/` ocupa 19,006 GB en disco.
- GPU recomendadas: no disponibles para este formato; la ejecucion documentada es sobre Tenstorrent Blackhole p300c (TT-QuietBox 2). En GPUs habria que usar el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`.
- Compatibilidad con consumer GPU: no documentada en esta exportacion; el formato BFP es especifico de Tensix.
- Opciones de despliegue: `tensix-runner` (v0.4.0 de `tensix-kernels`), `oTensix` (nombre corto `nemotron3-nano:30b`), stack `ttnn`, `tt-metal` y `tt-forge`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no son aplicables a este empaquetado.
- Latencia y throughput: ver tabla de benchmarks mas arriba; primer arranque incluye compilacion de kernels y es mas lento.
- Paralelismo: soporta TP2 y TP4; TP2 da el mayor throughput (185,6 tok/s) a coste de 0,599 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (Nemotron 3 Nano BFP4 para Tensix) | 30B/3B activos (nombre) | no disponible | KL 0,0524 vs BF16; 130-185 tok/s en Blackhole p300c | nvidia-nemotron-open-model-license | Hugging Face (12 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B/3B activos | no disponible | Referencia BF16 | nvidia-nemotron-open-model-license | Hugging Face |
| Nemotron 3 Nano en precision completa sobre GPUs | 30B/3B activos | no disponible | No documentado en esta ficha | nvidia-nemotron-open-model-license | Hugging Face |
| Alternativas MoE de ~30B (Mistral, Qwen, Mixtral) | ~homologo | no disponible | No comparado en la model card | varian; many open | no disponible |

## Limitaciones y advertencias

- El formato de pesos es especifico para Tenstorrent Tensix (`bfp4-packed/`); no es portable a GPUs ni a otros aceleradores sin reconversion.
- La cuantizacion a `bfloat4_b`/`bfloat8_b` introduce degradacion medible (KL 0,0524 frente a BF16); no apta si se requiere maxima fidelidad numerica.
- La paridad de generacion greedy es 31/32 frente al BF16; puede haber diferencias en algunas salidas.
- Divergencia media de KL evaluada solo sobre texto en ingles y coreano; la calidad en el resto de idiomas (es, fr, de, ja, it) no esta evaluada.
- La licencia `nvidia-nemotron-open-model-license` no es open source en sentido estricto; revisar restricciones para uso comercial y redistribucion antes de producción.
- Solo se evalua en Tenstorrent Blackhole p300c; el comportamiento en Wormhole u otras generaciones de Tensix no esta reportado.
- Pendiente de verificar el throughput con prompts largos; solo se mide tg128 con contexto d0 y d4096.
- La model card indica explicitamente que el proyecto es independiente y no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de Tenstorrent Inc.
- El numero de descargas (12) y likes (0) indica que la exportacion es muy reciente y poco adoptada; usar con precaucion en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (tag v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
