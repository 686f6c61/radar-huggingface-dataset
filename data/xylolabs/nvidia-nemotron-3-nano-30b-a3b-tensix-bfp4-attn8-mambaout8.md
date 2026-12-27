# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 es una exportación cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 realizada por Xylolabs (proyecto comunitario, sin afiliación con Tenstorrent Inc.). Se trata de un empaquetado en formato block floating point (BFP) específicamente preparado para el hardware Tensix de Tenstorrent, distribuido en la carpeta `bfp4-packed/` con una precisión mixta: `bfloat4_b` en las capas Mamba-2 de entrada, expertos enrutados y expertos compartidos (up/down); `bfloat8_b` en atención y Mamba-2 de salida; y `bf16`/`fp32` en el resto de tensores.

El modelo base es de tipo MoE con nombre indicativo de 30B parámetros totales y 3B activos (A3B), aunque el recuento de parámetros del repositorio no está verificado y el autor advierte de no inferir tamaño de pesos ni VRAM a partir de él. Los pesos ocupan 19,006 GB empaquetados y la cuantización mantiene una divergencia media de KL de 0,0524 frente a la referencia BF16 (medida sobre 8.188 posiciones de texto en inglés y coreano de WikiText-2 y Wikipedia coreana).

Su relevancia radica en ejecutar un modelo MoE de esta escala sobre aceleradores Tenstorrent Blackhole con un consumo medido de 61,8 W y 132,84 tok/s en decodificación con un solo chip, lo que lo convierte en una pieza clave del ecosistema tt-metal/ttnn. La licencia es la NVIDIA Nemotron Open Model License, y los scripts auxiliares del exportador están bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con Mamba-2 y atención (transformer + SSM); empaquetado para Tensix |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (Mamba-2 in, expertos enrutados y compartidos up/down), `bfloat8_b` (atención y Mamba-2 out), `bf16`/`fp32` (resto) |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (`LICENSE`); scripts auxiliares Apache 2.0 (`CODE_LICENSE`) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (19,006 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina capas de atención con bloques Mamba-2 (SSM) y una estructura MoE con expertos enrutados y expertos compartidos. La exportación de Xylolabs aplica una cuantización de bloques floating-point pensada para las unidades de cómputo Tensix: las proyecciones de entrada de Mamba-2 y los expertos (up/down) se almacenan en `bfloat4_b`, mientras que la atención y la salida de Mamba-2 usan `bfloat8_b` para preservar mayor precisión en las rutas más sensibles. El resto de parámetros permanecen en `bf16` o `fp32`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por fases de RLHF o DPO. La cuantización se evaluó frente a la referencia BF16 obteniendo un KL medio de 0,0524 sobre 8.188 posiciones de texto en inglés y coreano; el autor corrige el valor anterior (0,0543), que se había medido contra una referencia BF16 con un paso temporal mínimo de Mamba de 0,001 que el modelo oficial no emplea. La paridad de decodificación codiciosa medida en Blackhole es de 31/32 capas y una PCC por capa de 0,999989.

## Capacidades

- Generación de texto en inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y respuesta a preguntas de carácter general.
- Ejecución optimizada en hardware Tenstorrent Tensix (tt-metal, ttnn, tt-forge) mediante `tensix-runner`.
- Decodificación de un solo token por paso (plain decode, batch 1) con dos modos reportados: `d0` y `d4096` (probablemente contextos de 0 y 4096 tokens; no confirmado en la información).
- Soporte de varios chips con tensor parallelism (TP2, TP4) para escalar throughput.
- Capacidades multilingües limitadas a los seis idiomas declarados.
- No se reporta tool calling, function calling, modo thinking ni habilidades de visión o audio en la información disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole: el empaquetado BFP está diseñado específicamente para TT-Metal/ttnn, permitiendo servir el modelo en TT-QuietBox 2 con 61,8 W y 132,84 tok/s en single-chip.
- Despliegue energéticamente eficiente en edge o centros con restricciones térmicas: 0,459 J/token a batch 1 con 1 chip lo hace adecuado para entornos con TDP limitado.
- Chat multilingüe en producción: cubre seis idiomas europeos y japonés, con respuesta en español de España y otros idiomas europeos sin cambios de tokenizador.
- Prototipado de agentes en hardware especializado: permite validar pipelines de generación textual sobre Tenstorrent antes de invertir en GPUs propietarias.
- Investigación sobre cuantización BFP: el modelo se publica como referencia reproducible de cómo `bfloat4_b`/`bfloat8_b` afectan al KL frente a BF16 en un MoE híbrido.
- Benchmarking de tensor parallelism: permite medir escalado de tg128 con TP2 (185,60 tok/s) y TP4 (127,17 tok/s) sobre Blackhole p300c.
- Evaluación de modelos MoE en entornos académicos sin GPUs NVIDIA: el formato Tensix ofrece una alternativa abierta para experimentar con modelos de 30B totales / 3B activos.

## Benchmarks y rendimiento

| Medida | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| Blackhole p300c (bfp4-packed) | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| Blackhole p300c (TP2) | 2 | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| Blackhole p300c (TP4) | 4 | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Medido en TT-QuietBox 2 (180 W TDP), batch 1, plain decode, kernels trazados con `--kernels`, ttnn 0.83.0. Calidad: PCC por capa 0,999989, paridad greedy 31/32. KL medio 0,0524 sobre 8.188 posiciones (WikiText-2 y Wikipedia coreana).

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: no disponible (el modelo está orientado a Tenstorrent Tensix, no a GPUs CUDA).
- GPU recomendadas: no aplica a este export; el hardware objetivo es Tenstorrent Blackhole p300c (TT-QuietBox 2).
- Consumer GPU: no está soportado en la información disponible; requiere toolchain de Tensix.
- Opciones de despliegue: `tensix-runner` (https://github.com/XylolabsInc/tensix-runner) con descarga vía `hf download`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 365 tok/s, tg128 d0 132,84 tok/s con 1 chip; 0,459 J/token y 61,8 W a batch 1 con Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño repo | Licencia | Contexto | Formato |
|---|---|---:|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 | Export BFP4/8 para Tensix | 19,0 GB | NVIDIA Nemotron Open Model License | No disponible | safetensors BFP |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | Base oficial | No disponible | NVIDIA Nemotron Open Model License | No disponible | BF16 safetensors |
| Otros modelos 30B MoE de la misma categoría | MoE 30B/3B activos | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable en la información es el modelo base BF16 oficial, del que este export deriva; no se dispone de más comparables en la documentación.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado: no inferir tamaño de pesos ni VRAM a partir de él.
- Solo soporta seis idiomas (en, es, fr, de, ja, it); no se declara cobertura de otros, incluidos chinos, árabes o ruso.
- La cuantización introduce una divergencia KL media de 0,0524 frente a BF16; puede degradar tareas sensibles a precisión numérica (matemáticas, código, razonamiento de varios pasos).
- Requiere hardware Tenstorrent Tensix y la toolchain tt-metal/ttnn (versión 0.83.0 en los benchmarks); no se puede ejecutar en GPUs CUDA, Apple Silicon ni CPU convencional sin portabilidad adicional.
- El proyecto es comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia NVIDIA Nemotron Open Model License no es una licencia OSI estándar: revisar los términos antes de uso comercial.
- El modelo puede presentar sesgos, alucinaciones y errores factuales propios de un modelo de 3B parámetros activos; no se reportan evaluaciones de seguridad en la documentación.
- El benchmark se limita a batch 1 y plain decode; no hay datos de concurrencia, batch > 1 ni consumos en producción prolongada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio del empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8/blob/main/BENCHMARKS.md
