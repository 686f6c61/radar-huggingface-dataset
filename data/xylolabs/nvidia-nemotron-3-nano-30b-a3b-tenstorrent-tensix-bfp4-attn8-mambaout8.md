# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 es una exportación cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole, Wormhole). Se trata de un modelo de generación de texto de tipo MoE (30B parámetros totales, 3B activos según la nomenclatura A3B) cuantizado en formato block-floating-point propio de Tensix mediante la herramienta tensix-bfp-gptq, con precisión mixta `bfloat4_b` y `bfloat8_b` y empaquetado en la carpeta `bfp4-packed/`.

La relevancia de esta ficha radica en que no es un checkpoint genérico de Hugging Face sino un artefacto de despliegue específico para hardware no-GPU. La cuantización reduce el tamaño empaquetado a 19,006 GB y permite inferencia en Tenstorrent Blackhole p300c con 61,8 W de consumo y una tasa de generación de 132,84 tok/s en un solo chip (batch 1, plain decode, kernels trazados con ttnn 0.83.0). El modelo se distribuye bajo la NVIDIA Nemotron Open Model License y cubre seis idiomas: inglés, español, francés, alemán, japonés e italiano.

Los datos de fidelidad publicados por el autor indican un KL medio de 0,0524 frente a la referencia BF16 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), con un PCC por capa de 0,999989 y paridad greedy 31/32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer/MoE (modelo base NVIDIA Nemotron-3 Nano 30B-A3B; cuantización block-floating-point para Tensix) |
| Parámetros totales | 30B (recuento sin verificar según Hugging Face) |
| Parámetros activos | 3B (según nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block-floating-point Tensix: `bfloat4_b` (Mamba-2 in, routed y shared expert up/down), `bfloat8_b` (attention y Mamba-2 out), `bf16`/`fp32` en el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (helper scripts bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en carpeta `bfp4-packed/`; formato de ejecución Tensix vía tensix-runner |
| Tamaño del repo | 19,0 GB |
| Pipeline | text-generation |
| Librería | transformers |
| Checkpoint base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B parámetros totales con 3B activos, del que esta ficha refleja únicamente la exportación para Tensix. El proceso de cuantización aplicado por Xylolabs mediante tensix-bfp-gptq emplea precisión mixta diferencial por componente: las capas de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 se conservan en `bfloat8_b`; el resto de tensores permanece en `bf16`/`fp32`. Este reparto reduce el peso total a 19,006 GB empaquetados manteniendo un KL medio de 0,0524 frente a BF16.

No se dispone de información detallada sobre el corpus de entrenamiento original, número de tokens, composición del dataset ni si hubo RLHF/DPO. La ficha del checkpoint cuantizado no detalla innovaciones como decodificación especulativa o atención lineal. Los datos de verificación publicados se limitan a métricas de fidelidad de cuantización (KL medio, PCC por capa y paridad greedy) y a mediciones de rendimiento en hardware Blackhole.

## Capacidades

- Generación de texto multilingüe en inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y generación de código presumiblemente heredados del modelo base Nemotron-3 Nano (no se detallan capacidades verificadas en la información proporcionada).
- Ejecución optimizada en hardware Tenstorrent Tensix mediante `ttnn`, `tt-metal` y `tt-forge`.
- Inferencia en modo decode plano con kernels trazados (`--kernels`) y soporte de tensor-parallel (TP2 y TP4 probados en Blackhole p300c).
- No consta soporte de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole: el checkpoint está empaquetado específicamente para Tensix y permite servir el modelo base Nemotron-3 Nano en TT-QuietBox 2 con 61,8 W en un chip y 132,84 tok/s de generación (tg128 d0), lo que encaja en entornos con restricciones eléctricas o sin GPUs NVIDIA.
- Servicio de chat multilingüe en seis idiomas: el soporte declarado de en, es, fr, de, ja e it hace adecuado el modelo para asistentes de texto en despliegues con hardware Tensix, con la ventaja de que el runtime tensix-runner ya está integrado.
- Investigación en cuantización block-floating-point: el artefacto permite reproducir las métricas publicadas de KL (0,0524) y PCC (0,999989) frente a BF16, útil para evaluar el impacto de `bfloat4_b` y `bfloat8_b` en modelos MoE de 30B.
- Evaluación de escalado tensor-parallel en Blackhole: con TP2 se miden 185,60 tok/s (tg128 d0) frente a 132,84 tok/s en un chip, lo que permite caracterizar el coste energético (0,599 J/tok en TP2 frente a 0,459 J/tok en TP1) en despliegues de clústeres Tensix.
- Prototipado de aplicaciones de generación de texto con librería transformers: el checkpoint sigue registrado con pipeline text-generation y librería transformers, por lo que se puede cargar en herramientas estándar para validar calidad antes de pasar a tensix-runner.
- Integración en pipelines internos de inferencia con licencia corporativa: la NVIDIA Nemotron Open Model License cubre el modelo y los scripts auxiliares se publican bajo Apache 2.0, lo que facilita el uso dentro de empresas que ya operan con la licencia Nemotron.

## Benchmarks y rendimiento

Fidelidad de cuantización frente a la referencia BF16:

| Métrica | Valor |
|---|---|
| KL medio (8.188 posiciones en inglés y coreano; WikiText-2 y Wikipedia coreana) | 0,0524 |
| PCC por capa | 0,999989 |
| Paridad greedy | 31/32 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, ttnn 0.83.0):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| Grid pre-empaquetado (valores idénticos a `bfp4-packed/`) | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| Grid pre-empaquetado (idéntico) | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| Grid pre-empaquetado (idéntico) | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las tablas completas de benchmarks están referidas a `BENCHMARKS.md` en el repositorio del modelo, no incluido en la información proporcionada.

## Requisitos de hardware

- El checkpoint está empaquetado para Tenstorrent Tensix (Blackhole, Wormhole) y no está destinado a ejecutarse sobre GPUs convencionales en este formato; requiere el runtime `tensix-runner`.
- Se recomienda al menos un chip Blackhole p300c para inferencia básica (61,8 W en la medición publicada).
- TP2 (dos chips Blackhole p300c) obtiene 185,60 tok/s con 111,1 W; TP4 (cuatro chips) ofrece 127,17 tok/s con 177,8 W, por lo que TP2 es el punto dulce de throughput/energía observado.
- No hay datos de VRAM ni de ejecución en GPUs consumer (RTX, series 30/40/50) en la información disponible.
- Opciones de despliegue declaradas: `tensix-runner` (repositorio XylolabsInc/tensix-runner) y el flujo documentado en el Model Zoo de Xylolabs (`modelzoo.xylolabs.com`). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este formato empaquetado.
- Tamaño empaquetado: 19,006 GB en `bfp4-packed/`; se descarga vía `hf download ... --include "bfp4-packed/*"`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA Nemotron-3 Nano 30B-A3B (BF16, base) | 30B / 3B | no disponible | Referencia BF16 de la cuantizada | NVIDIA Nemotron Open Model License | safetensors BF16 |
| Xylolabs Tensix BFP4/Attn8/MambaOut8 (este) | 30B / 3B | no disponible | KL 0,0524 frente a BF16; 132,84 tok/s en Blackhole p300c | NVIDIA Nemotron Open Model License | safetensors empaquetados `bfp4-packed/` (Tensix) |
| Otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ para GPU) | no disponible | no disponible | no disponible | según autor de cada cuantización | no disponible |

No hay datos de otros checkpoints comparables en la información proporcionada; la única alternativa documentada es el checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Riesgo de alucinación y sesgos heredados del modelo base Nemotron-3 Nano; la ficha no publica evaluación de sesgos ni alineamiento del checkpoint cuantizado.
- La cuantización BFP4 introduce degradación medible: KL medio de 0,0524 frente a BF16 y paridad greedy 31/32, por lo que no es reproducible de forma determinista al 100 % respecto al modelo original.
- El checkpoint está empaquetado únicamente para Tensix; no funciona en GPU/CPU con vLLM, llama.cpp o transformers estándar sin conversión previa.
- La licencia es nvidia-nemotron-open-model-license, no Apache 2.0 ni MIT: es necesario revisar `LICENSE` y `NOTICE` para uso comercial y redistribución. Los scripts auxiliares sí van bajo Apache 2.0 (`CODE_LICENSE`).
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc., pese a que la ficha use sus marcas (Tenstorrent, Tensix, Blackhole, Wormhole).
- Los valores de 132,84 tok/s y 61,8 W son mediciones específicas de Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, ttnn 0.83.0) y no son extrapolables a otras configuraciones.
- La longitud de contexto no está documentada en esta ficha; la métrica tg128 d4096 se refiere al tamaño de la KV cache de prueba (4.096 tokens), no al contexto máximo soportado.
- El recuento de parámetros 30B/3B no está verificado por Hugging Face; no inferir VRAM ni tamaño de pesos a partir de él.
- Advertencia de mantenimiento: la métrica KL publicada se corrigió el 2026-12-22 (de 0,0543 a 0,0524) tras ajustar la referencia BF16, por lo que resultados históricos pueden no ser comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Tablas completas de benchmarks (referenciado en la ficha, no incluido en la información): BENCHMARKS.md en el repositorio del modelo.
