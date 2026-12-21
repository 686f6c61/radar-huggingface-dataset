# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

Este repositorio contiene una exportación cuantizada del modelo NVIDIA Nemotron-3 Nano 30B-A3B (variante BF16) realizada por Xylolabs para el acelerador Tensix de Tenstorrent. Se trata de una conversión a punto flotante en bloque (block floating point) con formato `bfloat4_b` y `bfloat8_b`, empaquetada en la carpeta `bfp4-packed/` y pensada para ejecutarse sobre hardware Blackhole mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`.

El modelo base es un modelo de lenguaje de tipo Mixture-of-Experts con 30B parámetros totales y 3B activos (de ahí el sufijo 30B-A3B), desarrollado por NVIDIA. La cuantización reduce el repositorio a 19,006 GB empaquetados con una divergencia media de KL de 0,0543 medida sobre 8.188 posiciones de texto plano en inglés y coreano. El interés de esta ficha radica en que permite ejecutar un MoE de 30B en silicio no-GPU (Tenstorrent), con métricas de rendimiento y consumo energético publicadas para 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas Mamba-2 (híbrido atención/Mamba-2) |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (Mamba-2 in, expertos routed y shared up/down), `bfloat8_b` (atención y Mamba-2 out), `bf16`/`fp32` para el resto |
| Idiomas soportados | en, es, fr, de, ja, it (la evaluación KL incluye además coreano) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (empaquetado en `bfp4-packed/`), orientado a Tenstorrent Tensix |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina bloques de atención con capas Mamba-2 (state space model), lo que da lugar a un diseño híbrido típico de los Nemotron recientes. La cuantización aplicada por Xylolabs asigna precisión diferenciada por componente: los pesos de entrada de Mamba-2 y las proyecciones up/down de los expertos (routed y shared) se almacenan en `bfloat4_b`, mientras que las proyecciones de atención y la salida de Mamba-2 usan `bfloat8_b`; el resto de tensores permanecen en `bf16` o `fp32`. Este esquema de block floating point está alineado con el formato nativo de los núcleos Tensix.

No se proporcionan detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible. La verificación de la cuantización se realizó mediante KL divergence sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano, y mediante PCC por capa (0,999989) y paridad greedy de 31/32 en el chip Blackhole p300c.

## Capacidades

- Generación de texto en inglés, español, francés, alemán, japonés e italiano.
- Razonamiento y respuesta a preguntas de propósito general (modelo base de tipo instructivo, aunque no se detalla el post-entrenamiento).
- Procesamiento de secuencias largas mediante capas Mamba-2 combinadas con atención (longitud máxima no disponible).
- Ejecución en hardware Tenstorrent Tensix (Blackhole y, presumiblemente, Wormhole) mediante `ttnn` y `tt-metal`.
- Soporte de decodificación greedy verificada (31/32 coincidencias con el modelo BF16 de referencia).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo está empaquetado específicamente para Tensix, por lo que su caso principal es desplegar un MoE de 30B en Blackhole p300c con 1, 2 o 4 chips, obteniendo 132,84 tok/s en un solo chip con 61,8 W.
- Servidores de bajo consumo energético: con 0,459 J/tok en configuración de 1 chip, es adecuado para entornos donde el presupuesto térmico o eléctrico es la restricción principal.
- Evaluación de cuantización block floating point: útil para investigadores que comparan `bfloat4_b`/`bfloat8_b` frente a BF16 usando la KL divergence publicada (0,0543) y la paridad greedy.
- Aplicaciones multilingües europeas: cubre español, francés, alemán e italiano, además de inglés y japonés, lo que permite asistentes de texto en esos idiomas.
- Prototipado de pipelines de generación con `tensix-runner`: la integración por línea de comandos (`tensix-runner run ... "prompt"`) facilita pruebas rápidas y benchmarking reproducible.
- Investigación en arquitecturas híbridas Mamba-2 + atención: el modelo sirve como banco de pruebas para estudiar el comportamiento de SSMs cuantizados en precisión reducida.
- Despliegue en clústeres TP2/TP4: con 2 chips se alcanzan 185,60 tok/s y con 4 chips 127,17 tok/s, útil para escalar throughput en inferencia batch 1.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana con kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| `bfp4-packed/` | 2 (TP2) | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| `bfp4-packed/` | 4 (TP4) | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de fidelidad de la cuantización:

| Métrica | Valor |
|---|---|
| KL divergence media (8.188 posiciones, WikiText-2 + Wikipedia coreano) | 0,0543 |
| PCC por capa | 0,999989 |
| Paridad greedy | 31/32 |
| Tamaño empaquetado | 19,006 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (y potencialmente Wormhole), no GPU convencional.
- VRAM/espacio de pesos: 19,006 GB empaquetados en `bfp4-packed/`; el repositorio completo ocupa 19,0 GB.
- Configuraciones validadas: 1 chip (61,8 W), 2 chips en TP2 (111,1 W) y 4 chips en TP4 (177,8 W).
- No cabe en GPU de consumo (RTX 4090, etc.) en su formato Tensix nativo; requeriría reconversión a otro formato.
- Despliegue: `tensix-runner` (runtime de Xylolabs) sobre `tt-metal`/`ttnn` 0.83.0; también se menciona `tt-forge`.
- Throughput: 365 tok/s en prefill (pp512) y entre 127 y 185 tok/s en decodificación según número de chips.
- Eficiencia: 0,459 J/tok con 1 chip, 0,599 J/tok con 2 chips y 1,398 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron-3 Nano 30B-A3B (BF16) | 30B totales / 3B activos | no disponible | NVIDIA Nemotron Open Model License | GPU (BF16) | Modelo base de referencia; la cuantización Tensix se valida contra él (KL 0,0543) |
| Este modelo (Tensix BFP4) | 30B / 3B activos | no disponible | NVIDIA Nemotron Open Model License | Tenstorrent Blackhole | 19 GB empaquetados, 132,84 tok/s en 1 chip |
| Otros MoE de ~30B (p. ej. variantes Qwen/Mixtral) | no disponible | no disponible | no disponible | GPU | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas directas con modelos de la misma categoría en hardware Tenstorrent en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: KL divergence de 0,0543 y paridad greedy de 31/32, no exacta respecto al BF16.
- El modelo está empaquetado para Tensix; no es directamente ejecutable en GPU o CPU sin reconversión.
- La licencia NVIDIA Nemotron Open Model License impone condiciones específicas para uso comercial; revisar el archivo `LICENSE` y `NOTICE`.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- La longitud de contexto no está especificada; las pruebas de decodificación llegan a d4096, pero no confirma el máximo soportado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El recuento de parámetros (30B/3B) procede del nombre del modelo y está marcado como no verificado.
- Solo 58 descargas y 0 likes en el momento de la consulta: adopción muy limitada, lo que implica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks completa: `BENCHMARKS.md` (en el repositorio)
- Licencia: `LICENSE` (NVIDIA Nemotron Open Model License); scripts auxiliares bajo Apache 2.0 en `CODE_LICENSE`
