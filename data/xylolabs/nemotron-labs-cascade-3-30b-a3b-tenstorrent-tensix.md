# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix es un empaquetado de pesos cuantizados para hardware Tenstorrent Tensix (Blackhole) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es permitir la inferencia del modelo híbrido Mamba-2/MoE de NVIDIA directamente sobre aceleradores Blackhole sin depender de GPUs convencionales.

El modelo base tiene 30B parámetros totales con 3B activos (arquitectura MoE) y 52 capas: 23 bloques Mamba-2, 23 bloques MoE de 128 expertos y 6 capas de atención GQA. Este repositorio ofrece dos variantes de cuantización: `bfp8-packed/` (34,2 GB, mayor fidelidad, pensada para configuraciones de 2 o 4 chips) y `bfp4-packed/` (19,6 GB, cabe en un solo chip Blackhole de 32 GB GDDR6).

Es relevante porque demuestra la viabilidad de ejecutar modelos híbridos de última generación en silicio no-GPU con cuantización de bloques de precisión personalizada (bfloat8_b y bfloat4_b) mediante GPTQ, con métricas de divergencia KL y rendimiento medido sobre hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 23 capas Mamba-2, 23 capas MoE (128 expertos), 6 capas GQA (52 capas totales) |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat8_b (GPTQ) y bfloat4_b (GPTQ + búsqueda exponencial); lm_head, embeddings y normas en bf16 |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | OpenMDW-1.1 (pesos y arquitectura upstream); layout y metadatos del empaquetado con copyright de Jiyong Youn y Xylolabs Inc. |
| Formato de pesos | Safetensors empaquetados para Tenstorrent Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida Nemotron-H que combina capas Mamba-2 (modelos de espacio de estados) con capas MoE de 128 expertos y capas de atención GQA. Esta mezcla busca reducir el coste computacional de la atención completa manteniendo capacidad de modelado de largo alcance. El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de este repositorio es el empaquetado específico para Tensix: cuantización GPTQ a formatos de bloque `bfloat8_b` y `bfloat4_b` propios del hardware Tenstorrent, con búsqueda exponencial para la variante de 4 bits en los expertos MoE enrutados, mientras que expertos densos y compartidos permanecen en `bfloat8_b`. El repositorio reporta verificación de equivalencia eager frente a trazado (32/32 configuraciones coincidentes) y métricas de divergencia KL frente a BF16.

## Capacidades

- Generación de texto en inglés y coreano (evaluación KL sobre WikiText-2 y Wikipedia en coreano).
- Razonamiento con modo "thinking" (etiquetas think), verificado con 7/7 aciertos en la comprobación de respuestas.
- Capacidad de respuesta normal verificada con 28/33 (bfp8) y 29/33 (bfp4) aciertos frente a 27/33 de la referencia BF16.
- Ejecución en hardware Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Soporte de paralelismo tensorial (TP2 y TP4) entre chips Blackhole.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo sobre Blackhole p300c (TT-QuietBox 2) para entornos que priorizan eficiencia energética (0,830 J/tok en bfp8 con 2 chips) frente a GPUs convencionales.
- Despliegue en un solo chip: la variante `bfp4-packed/` (19,6 GB) permite ejecutar el modelo completo en un único Blackhole de 32 GB GDDR6, útil para prototipado y entornos de borde con presupuesto de memoria limitado.
- Evaluación de cuantización en silicio no-GPU: investigadores que comparan fidelidad (KL de 0,017 en bfp8 frente a 0,072 en bfp4) y rendimiento (hasta 155 tok/s sostenidos en bfp8 TP2) para estudiar el compromiso precisión-eficiencia.
- Generación de texto multilingüe inglés-coreano: el modelo mantiene divergencia KL baja en ambos idiomas (0,01752 EN / 0,01685 KO en bfp8), adecuado para aplicaciones bilingües.
- Razonamiento con modo thinking: tareas que requieren cadenas de razonamiento explícitas, con verificación de 7/7 en el modo thinking.
- Investigación en arquitecturas híbridas SSM+MoE: base para experimentos sobre modelos de espacio de estados combinados con mezcla de expertos en hardware alternativo.
- Benchmarking de kernels Tensix: el repositorio sirve como referencia para validar kernels de decodificación trazada y paralelismo tensorial en Blackhole.

## Benchmarks y rendimiento

Fidelidad de cuantización (KL frente a BF16, 8.188 tokens de WikiText-2 y Wikipedia coreana):

| Carpeta | Precisión | Tamaño (GB) | EN KL | KO KL | Mean KL | Answer check |
|---|---|---:|---:|---:|---:|---|
| `bfp8-packed/` | bfloat8_b (GPTQ), head/embed/norms bf16 | 34,241 | 0,01752 | 0,01685 | 0,01718 | 28/33 normal, 7/7 thinking |
| `bfp4-packed/` | MoE enrutado bfloat4_b, densos bfloat8_b, head bf16 | 19,554 | 0,06920 | 0,07478 | 0,07199 | 29/33 normal, 7/7 thinking |

Referencia BF16: 27/33 normal, 7/7 thinking.

Rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sust tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 2 (TP2) | 960,39 | 139,90 | 141,47 | 155,35 | 128,9 | 0,830 |
| `bfp8-packed/` | 4 (TP4) | 1.004,92 | 145,18 | 142,17 | - | - | - |
| `bfp4-packed/` | 1 (1c) | 890,19 | 92,14 | 90,06 | - | - | - |
| `bfp4-packed/` | 2 (TP2) | 1.018,72 | 112,28 | 110,86 | 121,16 | 114,6 | 0,946 |
| `bfp4-packed/` | 4 (TP4) | 963,82 | 126,01 | 123,16 | 144,47 | 199,7 | 1,382 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (p300c, TT-QuietBox 2); no está pensado para GPU convencional.
- `bfp8-packed/` (34,2 GB): requiere 2 o 4 chips Blackhole (TP2 o TP4).
- `bfp4-packed/` (19,6 GB): cabe en un único chip Blackhole de 32 GB GDDR6; también soporta TP2 y TP4.
- Despliegue: `tensix-runner` (>= eabf478) y `tensix-kernels` (>= be7b4e2), con ttnn 0.83.0.
- Throughput: hasta 1.018,72 tok/s en pp512 y 155,35 tok/s sostenidos en bfp8 TP2; 92,14 tok/s en decodificación con un solo chip en bfp4.
- Eficiencia energética: 0,830 J/tok en bfp8 TP2; 0,946 J/tok en bfp4 TP2; 1,382 J/tok en bfp4 TP4.
- No hay datos de VRAM para GPU ni opciones de despliegue en vLLM, llama.cpp o Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Este repositorio (Cascade-3-30B-A3B Tenstorrent Tensix) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | Tenstorrent Blackhole (1-4 chips) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / 3B activos | No disponible | OpenMDW-1.1 | GPU convencional (formato original) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

La comparación directa relevante es con el modelo base de NVIDIA: este repositorio añade cuantización GPTQ a formatos Tensix y empaquetado para Blackhole, con una pérdida de fidelidad medida (KL medio de 0,017 en bfp8 y 0,072 en bfp4). No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La cuantización introduce degradación medible: la variante bfp4 tiene un KL medio 4,2 veces mayor que bfp8 (0,07199 frente a 0,01718), con mayor impacto en coreano (0,07478 frente a 0,01685).
- La comprobación de respuestas muestra 28/33 (bfp8) y 29/33 (bfp4) aciertos en modo normal, por debajo o cerca de la referencia BF16 (27/33); existe riesgo de errores en tareas sensibles.
- El rendimiento reportado se midió con batch 1 y decodificación trazada sin MTP; no hay datos de latencia en batch grande ni de contexto largo.
- No hay información sobre sesgos, idiomas soportados más allá de inglés y coreano, ni sobre el proceso de entrenamiento del modelo base.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el layout y los metadatos del empaquetado tienen copyright de Jiyong Youn y Xylolabs Inc.
- El despliegue requiere hardware Tenstorrent Blackhole y las herramientas `tensix-runner` y `tensix-kernels`; no es compatible con stacks GPU estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: disponible en el repositorio de Hugging Face (ruta relativa `./BENCHMARKS.md`)
