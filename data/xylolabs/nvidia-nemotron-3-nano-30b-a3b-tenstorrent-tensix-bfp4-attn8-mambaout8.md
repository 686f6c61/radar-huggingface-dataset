# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 es una exportación cuantizada en block floating point (BFP) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, realizada por Xylolabs para hardware Tenstorrent Tensix (Blackhole y Wormhole). El modelo base es un híbrido MoE con 30B de parámetros totales y 3B activos (de ahí el sufijo A3B), e incluye capas de atención y capas Mamba-2. Esta versión concreta redistribuye la precisión por tipo de capa para maximizar el rendimiento en el formato de datos nativo de Tensix (bfloat4_b y bfloat8_b).

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 30B en silicios de Tenstorrent con un tamaño empaquetado de 19,006 GB y una divergencia media KL de 0,0524 frente al BF16 de referencia; por otro, documenta el procedimiento y las métricas de despliegue en Blackhole p300c, con throughput medido de 132,84 tok/s (batch 1, 1 chip) y 185,60 tok/s con tensor parallel de 2 chips (TP2). El modelo base cubre seis idiomas (inglés, español, francés, alemán, japonés e italiano) y se distribuye bajo la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención y capas Mamba-2 (según el propio nombre del repo: "Attn8-MambaOut8") |
| Parametros totales | 30B (según el identificador del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16; recuento no verificado) |
| Parametros activos | 3B (MoE, según el sufijo A3B del identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (Mamba-2 in, routed y shared expert up/down), `bfloat8_b` (attention y Mamba-2 out), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | NVIDIA Nemotron Open Model License (otros); scripts auxiliares bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (tamaño empaquetado: 19,006 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina capas de atención con capas Mamba-2, con 30B de parámetros totales y aproximadamente 3B activos por token. La exportación de Xylolabs preserva esa estructura y aplica una cuantización selectiva en block floating point: las entradas de Mamba-2, las matrices up/down de los expertos enrutados y los expertos compartidos usan `bfloat4_b`; las salidas de attention y de Mamba-2 usan `bfloat8_b`; el resto se mantiene en `bf16` o `fp32`. Esta asignación por capa busca comprimir las partes tolerantes a cuantización agresiva y mantener en 8 bits las proyecciones de atención y salida de Mamba-2, donde la pérdida de precisión es más sensible.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de inferencia (decodificación especulativa, atención lineal explícita). Las métricas publicadas se centran en la fidelidad de la cuantización: divergencia media KL de 0,0524 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). La versión previa del 2026-12-22 reportaba 0,0543 porque se medía contra una referencia BF16 con un paso de tiempo mínimo de Mamba de 0,001 que el modelo oficial no utiliza.

## Capacidades

- Generacion de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y respuesta a preguntas sobre texto plain; el modelo es text-generation puro, sin modalidad de visión ni audio declarada.
- Ejecucion de decodificacion autoregresiva en hardware Tenstorrent Tensix (Blackhole pc300 y Wormhole), con soporte de tensor parallel (TP2/TP4) según los benchmarks publicados.
- Compatibilidad con el runtime `tensix-runner` de Xylolabs, invocado desde línea de comandos o mediante agentes de codificación.
- Inferencia en batch 1 documentada, con perfiles de potencia medidos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent para equipos con TT-QuietBox 2: el modelo corre con 1 chip a 132,84 tok/s y 61,8 W, y con TP2 alcanza 185,60 tok/s a 111,1 W, por lo que es adecuado para prototipos de inferencia energéticamente eficiente.
- Investigación sobre cuantización BFP en silicio: el repo expone la asignación por capa (bfloat4_b vs bfloat8_b vs bf16/fp32) y la métrica KL, lo que permite reproducir y comparar esquemas de cuantización sobre el mismo modelo base.
- Servicio multilingüe de generación de texto en inglés, español, francés, alemán, japonés e italiano, con un solo artefacto de 19,006 GB empaquetado.
- Evaluación comparativa de fidelidad: el KL de 0,0524 sobre 8.188 posiciones permite medir el impacto de la cuantización frente al BF16 oficial antes de sustituir el modelo en producción.
- Despliegue educativo y de prototipado con `tensix-runner`: la guía "Slowstart for humans" del autor muestra un flujo de dos comandos (`hf download` y `tensix-runner run`) adecuado para entornos de prueba.
- Integración en un pipeline de CI para validar que las actualizaciones de runtime (`ttnn`, `tt-metal`, `tt-forge`) no degradan la memoria o el throughput: la paridad codiciosa reportada de 31/32 y la PCC por capa de 0,999989 sirven como umbral de regresión.
- Reproducción de benchmarks de energía por token (0,459 J/token con 1 chip y 0,599 J/token con TP2) para planificación de capacidad en despliegues con presupuesto térmico de 180 W.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Mean KL (bfp4-packed frente a BF16) | 0,0524 |
| Posiciones evaluadas | 8.188 (WikiText-2 y Wikipedia en coreano) |
| Mean KL previo (hasta 2026-12-22, con t_min=0,001 en Mamba) | 0,0543 |
| Tamano empaquetado | 19,006 GB |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|
| 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Calidad observada en la evaluación en hardware: PCC por capa de 0,999989 y paridad codiciosa de 31/32. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el artefacto está pensado para memoria de aceleradores Tenstorrent Tensix; el tamaño empaquetado del repositorio es de 19,0 GB (19,006 GB para `bfp4-packed/`).
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2) con 1, 2 (TP2) o 4 (TP4) chips. La model card menciona también Wormhole como marca Tensix, pero no se publican rendimientos para esa plataforma.
- Consumo medido: 61,8 W con 1 chip, 111,1 W con TP2 y 177,8 W con TP4 sobre un TDP de 180 W.
- No cabe en GPU consumer NVIDIA en su forma distribuida: los pesos están en block floating point (bfloat4_b/bfloat8_b) para Tensix y requieren el runtime `tensix-runner` (tt-metal, ttnn, tt-forge).
- Opciones de despliegue: `tensix-runner` (único runtime documentado). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: ver tabla de benchmarks (132,84 tok/s en 1 chip, 185,60 tok/s en TP2, 127,17 tok/s en TP4; prefill de 365 tok/s en 1 chip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 | 30B totales, 3B activos (identificador del base) | no disponible | 132,84 tok/s (1 chip p300c); KL 0,0524 | NVIDIA Nemotron Open Model License | Hugging Face, solo runtime tensix-runner |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales, 3B activos (identificador) | no disponible | referencia BF16 del autor (sin cifras publicadas aquí) | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de cuantización BFP de 4/8 bits para el mismo base | 30B totales, 3B activos | no disponible | no disponible | derivada de la del base | no disponible |

No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad reducida por cuantización: la divergencia KL media de 0,0524 sobre 8.188 posiciones y la paridad codiciosa de 31/32 implican que aproximadamente 1 de cada 32 decisiones codiciosas difiere del BF16 oficial; no es un modelo apto para sustituir al base sin evaluación propia.
- Solo 텐sor parallelism documentado; no hay garantías de comportamiento en otras configuraciones ni en plataformas distintas de Blackhole p300c.
- Dependencia total del runtime `tensix-runner` y de versiones concretas de `ttnn` (0.83.0 en los benchmarks); la compatibilidad con versiones futuras no está garantizada.
- Licencia NVIDIA Nemotron Open Model License: es una licencia "other" con condiciones propias de NVIDIA; conviene revisar `LICENSE` y `NOTICE` (cambios declarados por Xylolabs) antes de uso comercial o redistribución. Los scripts auxiliares van aparte bajo Apache 2.0.
- No hay información sobre contexto máximo, tool calling, agentes, sesgos, tasas de alucinación ni calidad por idioma en la información disponible.
- La model card indica explícitamente que el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se publican benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), por lo que no hay base para evaluar calidad de razón o código más allá de las métricas de fidelidad frente al BF16.
- Descargas y popularidad muy bajas en el momento de la ficha (22 descargas, 0 likes), lo que dificulta validar la reproducibilidad por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Tablas completas de benchmarks (referenciado en la card): ./BENCHMARKS.md
- Licencia del modelo (referenciada en la card): ./LICENSE
- Cambios respecto al base (referenciado en la card): ./NOTICE
- Licencia de los scripts auxiliares (referenciada en la card): ./CODE_LICENSE
