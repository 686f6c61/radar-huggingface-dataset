# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 es una exportación cuantizada en formato block-floating-point (BFP) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (concretamente medido en Blackhole p300c). Se trata de una variante MoE de 30B de parámetros totales y 3B activos, pensada para despliegue en hardware de Tenstorrent mediante el stack tt-metal/ttnn y el runner comunitario tensix-runner.

La relevancia de esta ficha radica en que es una de las primeras exportaciones públicas que combina cuantización block-floating-point (bfloat4_b y bfloat8_b) selectiva por capas con el formato nativo de los núcleos Tensix, reduciendo el peso empaquetado a 19,006 GB frente al BF16 de referencia. El repo incluye benchmarking medido en silicio real (pp512 y tg128 a distintas longitudes de contexto) y verificación de similitud numérica (KL media de 0,0524 frente al modelo base).

El modelo soporta generación de texto multilingüe (en, es, fr, de, ja, it) y hereda la licencia NVIDIA Nemotron Open Model License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base: 30B totales / 3B activos); combinación de atención y capas Mamba-2 según el esquema de cuantización |
| Parametros totales | 30B (según el identificador del modelo base; no verificado en esta ficha) |
| Parametros activos | 3B (según el identificador del modelo base; no verificado en esta ficha) |
| Longitud de contexto | tg128 medido hasta 4096 tokens; longitud máxima oficial no disponible |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (Mamba-2 in, expertos enrutados y compartidos up/down), bfloat8_b (atención y Mamba-2 out), resto en bf16/fp32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (cambios listados en NOTICE; scripts auxiliares bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (19,006 GB empaquetados) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base NVIDIA Nemotron-3 Nano 30B-A3B, un transformer de mezcla de expertos con capas Mamba-2 intercaladas. El esquema de cuantización de esta exportación es selectivo por tipo de capa: las proyecciones de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos se almacenan en bfloat4_b; las proyecciones de atención y la salida de Mamba-2 en bfloat8_b; el resto de pesos permanece en bf16 o fp32. El peso empaquetado final es de 19,006 GB.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La calidad de la cuantización se evalúa mediante divergencia KL media de 0,0524 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), medida frente a una referencia BF16. La versión anterior de la métrica (0,0543) se midió contra una referencia BF16 con un paso temporal mínimo de Mamba de 0,001 que el modelo oficial no utiliza, y fue corregida el 22 de diciembre de 2026.

## Capacidades

- Generación de texto autoregresiva en seis idiomas (inglés, español, francés, alemán, japonés e italiano).
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta exportación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: confirmadas por los tags del modelo (en, es, fr, de, ja, it).
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la información proporcionada.
- Ejecución en aceleradores Tenstorrent Tensix mediante tt-metal y ttnn, con trazado de kernels (`--kernels`) en el runner.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal es desplegar el modelo en Blackhole p300c o TT-QuietBox 2 usando tensix-runner; el repo incluye configuraciones validadas para 1 chip, 2 chips (TP2) y 4 chips (TP4) con métricas de rendimiento y consumo medidas.
- Despliegue con restricciones de memoria: el empaquetado bfp4-packed reduce el peso a 19,006 GB, lo que permite cargar el modelo en configuraciones de memoria más ajustadas que un BF16 completo.
- Evaluación de cuantización: la KL media de 0,0524 sobre WikiText-2 y Wikipedia en coreano sirve como referencia para comparar técnicas de cuantización block-floating-point en modelos MoE.
- Investigación en formatos bfloat4_b/bfloat8_b: utilizable como banco de pruebas para estudiar el impacto de la cuantización selectiva por capa en calidad de salida.
- Generación de texto multilingüe en entornos de borde con aceleradores Tensix: los seis idiomas soportados permiten aplicaciones de generación de contenido en inglés, español, francés, alemán, japonés e italiano.
- Experimentación con decodificación de contexto moderado: las métricas tg128 a 0 y 4096 tokens de contexto (130,04 tok/s a 4K en 1 chip) respaldan su uso en escenarios con prompts de hasta 4K tokens.
- Integración en pipelines de investigación sobre hardware no-GPU: permite validar modelos de 30B MoE en infraestructura Tenstorrent con 61,8 W medidos en 1 chip.

## Benchmarks y rendimiento

Benchmarks medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana, kernels trazados, ttnn 0.83.0; PCC por capa 0,999989 y paridad greedy 31/32):

| Configuracion | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | - | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | - | 127,17 | 127,11 | 177,8 | 1,398 |

| Metricas de cuantizacion | Valor |
|---|---|
| Precisión empaquetada | 19,006 GB |
| KL media (inglés + coreano, 8.188 posiciones) | 0,0524 |
| PCC por capa | 0,999989 |
| Paridad greedy | 31/32 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible (el repo está orientado a Tenstorrent Tensix, no a GPU NVIDIA/AMD).
- Aceleradores soportados: Tenstorrent Blackhole p300c, con validación en configuraciones de 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- ¿Cabe en GPU de consumo (RTX 4090, etc.): no disponible; el formato block-floating-point (bfp4-packed) está empaquetado para el layout de Tensix y no se ha verificado ejecución en GPUs convencionales.
- Peso en disco: 19,006 GB empaquetados en `bfp4-packed/`.
- Opciones de despliegue: tensix-runner (XylolabsInc/tensix-runner) sobre tt-metal/ttnn. vLLM, llama.cpp, Ollama y TGI no aparecen mencionados en la información proporcionada.
- Rendimiento medido: 365 tok/s en pp512 con 1 chip; 132,84 tok/s en tg128 a contexto 0; 185,60 tok/s en TP2 a contexto 0; 61,8 W en 1 chip (0,459 J/tok).
- Consumo: 61,8 W (1 chip), 111,1 W (2 chips TP2), 177,8 W (4 chips TP4) a 180 W TDP sobre Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 | 30B totales / 3B activos (identificador del base) | 4096 medidos; máximo no disponible | bfloat4_b/bfloat8_b + bf16/fp32 (19,006 GB empaquetados) | nvidia-nemotron-open-model-license | Hugging Face: Xylolabs (25 descargas, 0 likes) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B / 3B activos (identificador) | no disponible | BF16 | nvidia-nemotron-open-model-license | Hugging Face: nvidia (modelo base) |
| Nemotron-3 Nano 30B-A3B en otras cuantizaciones (GGUF/AWQ/GPTQ) | 30B / 3B activos | no disponible | 4-bit/8-bit variantes | nvidia-nemotron-open-model-license | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre esta exportación y otras cuantizaciones del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado para Tensix/tt-metal/ttnn; no se ha verificado su ejecución en GPUs convencionales ni con vLLM, llama.cpp u Ollama.
- Los parámetros totales (30B) y activos (3B) provienen del identificador del modelo base y no han sido verificados en esta ficha; el recuento de parámetros del repo es aproximado y no debe usarse para inferir VRAM.
- La cuantización bfloat4_b introduce pérdida numérica frente al BF16 de referencia: KL media de 0,0524 sobre 8.188 posiciones de texto en inglés y coreano, y paridad greedy de 31/32.
- La métrica de KL se calculó solo en inglés y coreano; el resto de idiomas (es, fr, de, ja, it) no tienen verificación de calidad publicada en la información disponible.
- La licencia es NVIDIA Nemotron Open Model License, que puede imponer restricciones adicionales al uso comercial; revisar el archivo LICENSE y NOTICE antes de desplegar en producción.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc. ni por NVIDIA; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- El rendimiento medido es batch 1; no hay métricas de throughput con lotes mayores ni de latencia bajo carga concurrente.
- El repositorio indica un tamaño total de 19,0 GB; el runner descarga el directorio `bfp4-packed/` (19,006 GB empaquetados).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (BENCHMARKS.md): disponible en el propio repositorio de Hugging Face
