# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen
Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantización en 8 bits (afín, grupo 64, normas/escalas/sesgos en BF16) del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, preparada para inferencia con MLX en Apple Silicon mediante la librería mlx-lm. El modelo original es un transformer de tipo nemotron_h con arquitectura MoE (30B parámetros totales, 3B activos por token según la nomenclatura 30B-A3B).

El problema que resuelve esta ficha es ejecutar un modelo MoE de 30B en Macs con memoria unificada de 48 a 256 GB, manteniendo una divergencia KL media de 0,004752 en WikiText-2 y un 97,17 % de acuerdo top-1 frente a la referencia BF16. Es relevante ahora porque permite disponer de un modelo de calidad cercana a la referencia BF16 en hardware Apple sin GPU dedicada y con decodificación especulativa MTP en oMLX.

Es una pieza de infraestructura de despliegue (cuantización de terceros), no un modelo entrenado desde cero. Tamaño del repositorio: 35,0 GB; 486 descargas y 0 likes en el momento de redactar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `nemotron_h`) |
| Parametros totales | 30B (nomenclatura 30B-A3B; recuento de parámetros sin verificar) |
| Parametros activos | 3B (según la nomenclatura 30B-A3B) |
| Longitud de contexto | Hasta 32K según memoria unificada (8K en 48 GB; 32K en 64/128/256 GB) |
| Tipos de cuantizacion | 8-bit afín, grupo 64, normas/escalas/sesgos en BF16; existe variante MLX 4-bit (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La arquitectura base es `nemotron_h`, un transformer con mezcla de expertos (MoE) de 30B parámetros totales y 3B activos. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición ni método de alineación (RLHF/DPO) del modelo original; para ello debe consultarse la ficha de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.

La innovación de esta versión es el proceso de cuantización: 8-bit afín con tamaño de grupo 64 y parámetros de normalización, escalas y sesgos conservados en BF16, lo que reduce drásticamente la degradación respecto a BF16 (KL de 0,004752 frente a 0,019470 de la variante 4-bit). Soporta decodificación especulativa MTP (multi-token prediction) en oMLX >= 0.8.6rc1 mediante `mtp_enabled = true`.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y generación de código: capacidad heredada del modelo base, no cuantificada en la ficha de esta cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor promociona su uso con agentes de programación, pero no detalla capacidades específicas.
- Capacidades multilingües: no disponible (idiomas no listados).
- Modo thinking: no disponible en la información proporcionada.
- Decodificación especulativa MTP en oMLX >= 0.8.6rc1.
- Ejecución nativa en Apple Silicon vía MLX (mlx-lm, oMLX).

## Casos de uso
- Inferencia local en MacBook Pro/Mac mini con 48 GB: ejecutar el modelo con contexto de 8K usando mlx-lm, adecuado para prototipado y asistentes de texto en una sola máquina sin GPU externa.
- Asistentes de código en entorno de escritorio: el autor propone integrar el modelo en agentes de programación mediante el prompt de inicio rápido para mlx-lm, aprovechando la relación calidad/tamaño del 8-bit.
- Citación y revisión de documentos de hasta 32K tokens en Mac Studio (64–256 GB): la ventana de 32K permite analizar contratos, informes o ficheros de código completos en una sola pasada.
- Evaluación y comparación de cuantizaciones: el autor publica KL y acuerdo top-1 frente a BF16, útil para decidir entre la variante 8-bit (34,98 GB) y la 4-bit (20,29 GB) en función de memoria disponible.
- Despliegue de servidor local con oMLX: `omlx serve --model-dir ./models` expone el modelo como servicio para flujos con decodificación especulativa MTP activada.
- Pipeline de pruebas de regresión de calidad: usar las métricas KL/top-1 sobre WikiText-2 y texto reservado como referencia para validar nuevas cuantizaciones del mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Reserva KL | Reserva top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín g=64, BF16) | 34,98 GB | 0,004752 | 97,17 % | 0,005568 | 97,06 % |
| Xylolabs MLX 4-bit (OBS) | 20,29 GB | 0,019470 | 94,25 % | 0,019010 | 94,65 % |

## Requisitos de hardware
- Memoria unificada (Apple Silicon): 48 GB para contexto de 8K; 64 GB, 128 GB y 256 GB para contexto de 32K, según la tabla del autor.
- Tamaño de pesos: 34,98 GB en esta cuantización 8-bit (20,29 GB la 4-bit).
- GPUs CUDA (A100, H100, RTX 4090): no soportadas por este formato MLX.
- Cabe en MacBook Pro 48 GB y Mac mini 48 GB con contexto 8K; en Mac Studio 64–256 GB con 32K.
- Despliegue: mlx-lm (`mlx_lm.generate`) y oMLX >= 0.8.6rc1 (`omlx serve`), con MTP opcional.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | 30B totales / 3B activos | hasta 32K | KL 0,004752 (WikiText-2) frente a BF16 | openmdw-1.1 | Apple Silicon, MLX |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | 30B totales / 3B activos | no disponible | KL 0,019470 (WikiText-2) frente a BF16 | openmdw-1.1 | Apple Silicon, MLX |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | referencia BF16 | openmdw-1.1 (según modelo base) | GPU CUDA |

No se dispone de datos de otros modelos comparables en el mismo formato MLX 8-bit.

## Limitaciones y advertencias
- Es una cuantización de terceros: la calidad final depende de la fidelidad respecto a BF16 (KL de 0,004752, acuerdo top-1 de 97,17 %), con un 2,83 % de desacuerdo top-1 frente al original.
- Solo ejecutable en Apple Silicon con MLX; no es directamente desplegable en vLLM, TGI, llama.cpp ni CUDA.
- El contexto efectivo está limitado por la memoria unificada: 8K en equipos de 48 GB frente a 32K en 64 GB o más, por debajo del contexto máximo del modelo original.
- Recuento de parámetros sin verificar por parte de Hugging Face; el tamaño real de pesos (34,98 GB) debe considerarse la cota de memoria.
- Idiomas soportados no disponibles; riesgo de comportamiento inferior fuera de los idiomas del modelo base.
- Riesgo de alucinación inherente a modelos de este tamaño, no cuantificado en la ficha.
- Licencia openmdw-1.1: revisar las condiciones de marca y aviso antes de uso comercial en producción.
- MTP requiere oMLX >= 0.8.6rc1; versiones anteriores no lo soportan.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
