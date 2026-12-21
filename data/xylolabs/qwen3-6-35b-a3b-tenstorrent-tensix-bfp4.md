# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs y empaquetada específicamente para los aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`).

El repositorio distribuye una única carpeta `bfp4-packed/` de 23,586 GB en la que la atención, las capas DeltaNet y los expertos enrutados y compartidos están cuantizados en `bfloat4_b` mediante point-block floating point (BFP) en mosaicos nativos de Tensix, mientras que el resto de tensores permanece en `bf16`. Se trata de una cuantización GPTQ post-entrenamiento (el repositorio de herramientas asociado es `tensix-bfp-gptq`) con una divergencia KL media de 0,05013 frente al modelo original sobre 8.188 posiciones de texto plano en inglés y coreano.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware Tenstorrent de bajo consumo (54,8 W en un solo chip Blackhole p300c, 183,9 W en configuración de 4 chips) con velocidades de generación de 80 a 117 tokens por segundo, lo que abre la puerta a despliegues de inferencia local en NPU fuera del ecosistema GPU de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención, DeltaNet y expertos enrutados y compartidos (arquitectura del modelo base Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35B (según el identificador del modelo base; no verificado en el repo) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según el identificador del modelo base) |
| Longitud de contexto | no disponible (el benchmark usa posiciones de hasta 4.096 tokens, pero no se especifica la ventana máxima) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point, formato nativo Tensix BFP) para atención, DeltaNet y expertos; `bf16` para el resto de tensores; empaquetado en mosaicos Tensix. No hay GGUF ni otros formatos |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base; cambios listados en `NOTICE`) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (23,586 GB), descomprimibles a `bf16` para Transformers con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada, no un entrenamiento nuevo. La arquitectura subyacente es la del modelo base Qwen/Qwen3.6-35B-A3B: un transformer de mezcla de expertos (MoE) que combina capas de atención clásica con capas DeltaNet (una variante de atención lineal recurrente) y expertos enrutados más expertos compartidos. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo base acepta entradas de imagen además de texto.

El proceso de cuantización es GPTQ post-entrenamiento con representación en bloque de punto flotante (`bfloat4_b`), implementado en el repositorio `XylolabsInc/tensix-bfp-gptq`. Los tensores cuantizados se empaquetan en mosaicos Tensix para su ejecución directa sobre NPU Tenstorrent mediante `tensix-runner` y `ttnn`. La calidad de la cuantización se evalúa con una divergencia KL media de 0,05013 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto), según el pipeline `image-text-to-text` del modelo base.
- Procesamiento de imagen y texto combinados (entrada visual + prompt textual).
- Ejecución de decodificación autoregresiva en NPU Tensix con kernels trazados (`--trace`, `--kernels`).
- Compatibilidad con Transformers tras descomprimir a `bf16` mediante `python -m tensix_bfp.packed unpack`.
- Soporte de paralelismo de tensor (TP2, TP4) en configuraciones multi-chip.
- Capacidades específicas del modelo base (tool calling, agentes, modo thinking) no verificadas en la información disponible para esta exportación.
- Idiomas: no confirmado explícitamente; la evaluación KL cubre inglés y coreano.

## Casos de uso

- Inferencia local en NPU Tenstorrent de bajo consumo: desplegar el modelo en un TT-QuietBox 2 (Blackhole p300c, 180 W TDP) permite generar entre 80 y 117 tokens/s con 54,8 a 183,9 W según el número de chips, adecuado para entornos donde la eficiencia energética prima sobre la disponibilidad de GPU NVIDIA.
- Servicio de chat multimodal en borde: el pipeline `image-text-to-text` permite atender consultas que combinan una imagen con una pregunta de texto (por ejemplo, descripción de documentos escaneados o análisis de capturas) en hardware local sin depender de la nube.
- Evaluación de hardware alternativo a GPU: investigadores que comparan NPU Tensix frente a GPU pueden medir energía por token (0,606 J/token en 1 chip) y throughput (hasta 116,97 tokens/s en TP4) como referencia reproducible.
- Prototipado de asistentes con contexto medio: los benchmarks cubren posiciones hasta 4.096 tokens, suficiente para conversaciones multi-turno de longitud moderada o resúmenes de documentos medianos.
- Despliegue en entornos con presupuesto térmico estricto: el consumo de 54,8 W en un solo chip hace viable la inferencia continua en cajas cerradas o racks con refrigeración limitada.
- Integración en pipelines de investigación sobre cuantización BFP: el repositorio `tensix-bfp-gptq` permite reproducir el proceso de cuantización y la descompresión a `bf16` para comparar la divergencia KL frente al modelo original.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Calidad de cuantización: divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c; Wormhole mencionado en las marcas registradas pero sin benchmarks en la información disponible).
- Configuraciones medidas: 1 chip (54,8 W), 2 chips en TP2 (103,1 W) y 4 chips en TP4 (183,9 W).
- Tamaño del repositorio: 23,6 GB; la carpeta `bfp4-packed/` ocupa 23,586 GB.
- No se especifica VRAM ni memoria de dispositivo requerida para GPU convencional; el formato está pensado para NPU Tensix, no para CUDA.
- Opciones de despliegue: `tensix-runner` (versión `2b70968` o posterior) con `tensix-kernels` `2dae43e` para TP4; `ttnn 0.83.0`; descompresión a `bf16` para Transformers con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: 1.958 tok/s en prefill de 512 tokens y 80,31 a 116,97 tok/s en generación según el número de chips (ver tabla de benchmarks).
- Soporte de imagen (`--image`) disponible en Blackhole con `tensix-runner` `75a66da` o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---:|---|
| Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | NPU Tenstorrent Blackhole | 80-117 tok/s, 0,606 J/tok (1 chip) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GPU convencional | Referencia de calidad; KL 0,05013 frente a esta cuantización |
| Otras cuantizaciones BFP/GPTQ de modelos MoE de ~35B | ~35B | no disponible | variable | GPU o NPU | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,05013 frente al modelo original; puede degradar tareas sensibles a precisión numérica.
- El formato está empaquetado para Tensix; no es directamente ejecutable en GPU NVIDIA/AMD ni en llama.cpp/Ollama sin descomprimir a `bf16`.
- Requiere `tensix-runner` `2b70968` o posterior y `tensix-kernels` `2dae43e` para TP4; versiones anteriores pueden no funcionar.
- El soporte de imagen requiere `tensix-runner` `75a66da` o posterior.
- No se especifica la longitud máxima de contexto del modelo base en la información disponible.
- Idiomas soportados no confirmados explícitamente; la evaluación KL solo cubre inglés y coreano.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios respecto al original se listan en `NOTICE`.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
