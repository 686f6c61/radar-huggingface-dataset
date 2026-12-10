# RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4

## Resumen

Qwen4-35B-A3B-EuroMT-v2-NVFP4 es una cuantización NVFP4 de un especialista en traducción automática europea y corrección gramatical, derivado de Qwen/Qwen4-35B-A3B y afinado por RheinIndustries sobre el dataset EuroMT-Clean-12L. El modelo cubre 12 idiomas europeos (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano) en 66 pares (132 direcciones) de traducción, además de corrección gramatical con salida JSON explicada. La relevancia actual reside en que es un modelo MoE de gran tamaño servible en una única GPU de consumo (RTX 5090, 32 GB GDDR7, sm_120a) gracias a la cuantización NVFP4 quirúrgica, sin pérdida de calidad en los expertos enrutados.

La arquitectura es Qwen4 MoE (qwen4_moe / qwen4_exp) con capacidades multimodales image-text-to-text, Mamba SSM y predicción multi-token (MTP). El checkpoint declara 56.823.261.843 parámetros totales en safetensors, aunque el nombre comercial hace referencia a 35B-A3B (35B totales, 3B activos por token en el modelo base). La model card indica que el merge preserva byte a byte (SHA-256 verificado) 6 de 11 shards NVFP4 MoE y la tabla PLE FP8 de 20.5B de la capa 1, con 0 % de error de cuantización en expertos enrutados.

El modelo está pensado para despliegue en producción con SGLang y FlashInfer sobre SM120, con decodificación especulativa MTP3 NEXTN verificada como sin pérdida (294,8 tok/s en GEC con concurrencia 1, 256,5 tok/s en MT, 178,7 tok/s agregados con C=16). La licencia es Apache 2.0 y el formato de pesos es safetensors en NVFP4/FP8/BF16 mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe / qwen4_exp), multimodal image-text-to-text, con Mamba SSM y MTP |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 8.192 tokens (configuración de servido verificada en SGLang) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), FP8 (tabla PLE de 20.5B de la capa 1), BF16 (módulos no cuantizados, KV y Mamba SSM) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4/FP8/BF16 mixto) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con mezcla de atención y Mamba SSM y cabezas de predicción multi-token (MTP). RheinIndustries aplica un ajuste fino con rsLoRA (134 matrices) sobre el dataset EuroMT-Clean-12L para especializarlo en traducción europea y corrección gramatical, y posteriormente realiza un "surgical merge" sobre RadixArk/Qwen4-35B-A3B-NVFP4: los shards NVFP4 de expertos MoE y la tabla PLE FP8 se conservan byte a byte (6 de 11 shards, SHA-256 verificado, 0 % de error de cuantización), mientras que las 134 matrices rsLoRA y 62 módulos BF16 se fusionan en tensores BF16 puros (mean_rel_delta_norm = 0,058605). En la actualización del 7 de diciembre de 2026 se injertan 31 tensores `mtp.*` oficiales de Alibaba (commit `1207`) procedentes de RadixArk, lo que aporta entre un 15 % y un 20 % más de velocidad en decodificación especulativa manteniendo el backbone bit-exacto.

La innovación técnica principal es la preservación de la cuantización NVFP4 en los expertos enrutados durante el merge, lo que permite servir un MoE de ~57B parámetros totales en una sola RTX 5090 con ~29,67 GiB de VRAM, descargando la tabla PLE de 20.5B a memoria host pinned (`--ple-offload-embedding --ple-offload-backend pinned`). El pipeline de servido verificado combina MTP3 NEXTN con KV en BF16 y Mamba SSM en BF16; la model card advierte explícitamente de que FP8 KV (−1,09 F0.5) y el PLE+NGRAM desenrollado (58,3 % de paridad greedy por desincronización del ring-history ante tokens draft rechazados) no son recetas sin pérdida.

## Capacidades

- Traducción automática en 66 pares (132 direcciones) entre 12 idiomas europeos, incluyendo pares directos no ingleses (X↔Y) con chrF++ de 61,46 y pares con inglés (EN↔X) con 69,61.
- Corrección gramatical multilingüe con métrica Edit F0.5 de 0,6993 y precisión del 80,1 % sobre EuroGEC-Real-12L.
- Salida JSON explicada para corrección gramatical (F0.5 de 0,4938, 47,5 % de JSON válido).
- Procesamiento multimodal image-text-to-text (heredado del modelo base Qwen4).
- Decodificación especulativa MTP3 NEXTN verificada sin pérdida (294,8 tok/s en GEC, 256,5 tok/s en MT).
- Retención de capacidades generales (código, hechos, lógica, matemáticas) con 97,5 % de precisión en el conjunto Public General Retention 40.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible (el modelo base Qwen4 lo soporta, pero la model card no lo detalla).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Localización de productos y documentación en la UE: el modelo traduce directamente entre pares no ingleses (por ejemplo, de→fr o pl→cs) con chrF++ de 61,46, lo que evita la pivote por inglés y reduce pérdida semántica en cadenas de localización multilingüe.
- Traducción jurada o corporativa asistida: con 132 direcciones cubiertas y ventana de 8.192 tokens, permite procesar contratos y memorias completas por bloques manteniendo coherencia terminológica dentro del mismo documento.
- Corrección gramatical en herramientas de escritura: con Edit F0.5 de 0,6993 y una tasa de sobreedición del 3,33 % en texto limpio, es adecuado para asistentes de edición que no deben alterar texto correcto.
- Generación de datos sintéticos multilingües: la salida JSON explicada (47,5 % válido) permite producir pares (original, corrección, explicación) para entrenar correctores o evaluadores automáticos en 12 idiomas.
- Atención al cliente multilingüe en Europa: el modelo puede gestionar conversaciones multi-turno en checo, griego, polaco o sueco con contexto de 8.192 tokens, sirviéndose en una sola RTX 5090 con 178,7 tok/s agregados a concurrencia 16.
- Servicio de traducción en el borde (edge) o en estación de trabajo: al caber en 32 GB de VRAM con offload de PLE, permite desplegar un traductor de 12 idiomas en una única GPU de consumo sin depender de la nube, útil para sectores con requisitos de soberanía de datos.
- Investigación en cuantización: el "surgical merge" con 0 % de error en expertos enrutados y verificación SHA-256 sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos MoE grandes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 idiomas) | Edit F0.5 | 0,6993 |
| EuroGEC-Real-12L | Precision | 0,8009 |
| EuroGEC-Real-12L | Recall | 0,4638 |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 0,0333 |
| Explained JSON GEC (120 filas) | Corrected F0.5 | 0,4938 |
| EuroMT-Clean-12L (396 filas, 66 pares) | chrF++ | 62,77 |
| EuroMT-Clean-12L (pares directos X↔Y) | chrF++ | 61,46 |
| EuroMT-Clean-12L (pares EN↔X) | chrF++ | 69,61 |
| Public General Retention 40 (Code/Fact/Logic/Math) | Accuracy | 0,975 |

Rendimiento de servido verificado en RTX 5090 (32 GB GDDR7, sm_120a): 294,8 tok/s en GEC con C=1 (p50 291,0), 256,5 tok/s en MT con C=1 y 178,7 tok/s agregados con C=16, usando MTP3 NEXTN, KV en BF16 y Mamba SSM en BF16.

## Requisitos de hardware

- VRAM estimada: ~29,67 GiB en RTX 5090 con offload de la tabla PLE de 20.5B a memoria host pinned; el repo pesa 53,3 GB en disco.
- GPU verificada: 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7, sm_120a). Requiere arquitectura Blackwell SM120 para NVFP4 nativo.
- GPU recomendadas: RTX 5090 (verificada); otras GPU Blackwell (B200, RTX PRO 6000 Blackwell) deberían ser compatibles por soporte NVFP4, aunque no están verificadas en la información disponible. A100/H100 no soportan NVFP4 nativo.
- Cabe en GPU de consumo: sí, en RTX 5090 con 32 GB. No cabe en GPU de 24 GB o menos sin cuantización adicional no documentada.
- Opciones de despliegue: SGLang (main) con FlashInfer >= 0.7.5.post1 y transformers >= 5.26.0. La model card proporciona un comando de lanzamiento verificado con `--speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`, `--mamba-ssm-dtype bfloat16`, `--mem-fraction-static 0.91` y `--max-running-requests 20`. Requiere `export MAX_JOBS=4 FLASHINFER_JIT_MAX_JOBS=4` en hosts con ≤128 GB de RAM para evitar el OOM killer durante la compilación JIT de CUTLASS.
- Latencia y throughput: 294,8 tok/s (GEC, C=1), 256,5 tok/s (MT, C=1), 178,7 tok/s agregados (C=16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroMT-v2-NVFP4 (este) | 56,8B totales / 3B activos | 8.192 | Apache 2.0 | Traducción europea 132 direcciones + GEC, NVFP4 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache 2.0 (heredada) | Modelo general multimodal | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroMT-v2 | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Traducción europea (pre-cuantización) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales / 3B activos | no disponible | no disponible | Cuantización NVFP4 base | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como `verified: false` en el model-index; no han sido validados de forma independiente.
- La ventana de contexto verificada en servido es de 8.192 tokens; no se documenta soporte para contextos mayores en esta cuantización.
- El modelo está especializado en traducción y corrección gramatical; su rendimiento en tareas generales se limita a la retención medida (97,5 % en 40 preguntas), insuficiente para extrapolar a usos generales amplios.
- La salida JSON explicada solo es válida en el 47,5 % de los casos, lo que exige validación y reintentos en pipelines de producción.
- Riesgo de alucinación y sobreedición: la tasa de sobreedición en texto limpio es del 3,33 %, aceptable pero no nula; en corrección automática conviene umbral de confianza.
- Dependencia estricta de hardware Blackwell SM120 para NVFP4 nativo; no es desplegable en A100/H100 sin recuantización no documentada.
- La receta de servido es frágil: FP8 KV degrada −1,09 F0.5 y el PLE+NGRAM desenrollado cae al 58,3 % de paridad greedy; solo MTP3 NEXTN + BF16 KV + BF16 Mamba SSM está verificado como sin pérdida.
- Requiere versiones mínimas concretas (transformers >= 5.26.0, SGLang main, FlashInfer >= 0.7.5.post1) y configuración manual de `qwen4_exp` en `config.json` para SGLang.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre EuroMT-Clean-12L, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener condiciones adicionales que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4
- Modelo base pre-cuantización: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset de traducción: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Dataset de corrección gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Estudio abierto, logs y parches: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/ (URL incompleta en la información disponible)
