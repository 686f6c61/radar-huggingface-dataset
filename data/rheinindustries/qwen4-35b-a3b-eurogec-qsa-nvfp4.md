# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, especializado mediante un adaptador LoRA (QSA, "Full QSA" de 10 capas) en corrección gramatical y traducción para 12 lenguas europeas. Lo publica RheinIndustries como artefacto de reproducibilidad de su estudio sobre colocación de n-gramas en Qwen4, y el autor lo marca explícitamente como archivado y superado por una versión v2. La relevancia actual es doble: demuestra que un ajuste quirúrgico de solo el 0,011 % de los pesos (7,4 MB de adaptador sobre un modelo de 56.823 millones de parámetros totales) puede igualar o superar al modelo completo en BF16 en tareas específicas, y lo hace caber en una única GPU de consumo RTX 5090 de 32 GiB a velocidades de hasta 309 tok/s por usuario gracias a la decodificación especulativa MTP3.

Arquitectónicamente es un transformer MoE (etiqueta qwen4_moe) con 35B de parámetros activos sobre 56,8B totales, pipeline image-text-to-text (multimodal) y una tabla de n-gramas de 20,5B parámetros en FP8. La cuantización NVFP4 se aplica a los bloques de expertos enrutados, mientras que los 50 tensores del adaptador QSA se mantienen en BF16 puro, de modo que el autor afirma error de cuantización cero en los pesos adaptados.

El modelo cubre 12 idiomas europeos (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano) y está pensado para servir con SGLang sobre GPUs Blackwell (sm120), con soporte nativo de MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text, con MTP (Multi-Token Prediction) y tabla de n-gramas |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 35B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques de expertos enrutados), FP8 (tabla de n-gramas de 20,5B), BF16 (tensores QSA adaptados) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, 53,3 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 56,8B parámetros totales y 35B activos, cuantizado a NVFP4 por RadixArk y posteriormente modificado por RheinIndustries. La innovación principal es el "surgical merge": en lugar de reentrenar o recuantizar el modelo completo, se injertan 50 tensores LoRA en BF16 (procedentes del adaptador QSA de 7,4 MB y 3,9M parámetros, que adapta 10 capas Full QSA) sobre el checkpoint NVFP4 congelado. El autor verifica que los 41 grupos cuantizados (40 bloques de expertos NVFP4 más la tabla FP8 de n-gramas) permanecen byte-idénticos por SHA-256, con 6 de 11 shards sin tocar.

Sobre esa base se añadieron los pesos oficiales MTP de Alibaba (31 tensores mtp.*, actualización 1207) injertados desde RadixArk/Qwen4-35B-A3B-NVFP4, lo que aporta entre un 15 y un 20 % de velocidad extra en decodificación especulativa. El entrenamiento del adaptador se realizó sobre el dataset RheinIndustries/EuroGEC-Real-12L (corrección gramatical real en 12 lenguas) y se evaluó también en EuroMT-Clean-12L para traducción, sin entrenamiento específico de traducción según el autor. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Corrección gramatical multilingüe en 12 lenguas europeas, con salida de edición y modo JSON explicado (ediciones justificadas).
- Traducción entre 66 pares de idiomas (132 direcciones) del ámbito europeo, incluyendo direcciones directas no inglesas X↔Y.
- Generación de texto general con retención de capacidades de código, conocimiento factual, lógica y matemáticas (95,0 % en el conjunto de retención de 40 ítems).
- Procesamiento multimodal image-text-to-text (pipeline declarado), heredado del modelo base Qwen4.
- Decodificación especulativa nativa con MTP3, que acelera la inferencia por usuario.
- Salida JSON estructurada con alta validez (98,3 % en la evaluación declarada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Corrección gramatical en producción editorial: el modelo devuelve ediciones con una tasa de sobreedición del 7,8 % en texto limpio, lo que lo hace adecuado para revisión automática de artículos en checo, alemán, polaco o neerlandés sin degradar texto ya correcto.
- Localización de documentación técnica: traducción directa entre pares no ingleses (por ejemplo, español↔italiano o alemán↔sueco) con chrF++ de 60,53 en direcciones X↔Y, útil para equipos que no pasan por el inglés como pivote.
- Asistente de escritura con explicaciones: el modo "Explained JSON" (F0.5 de 0,7470 y 98,3 % de JSON válido) permite integrar las correcciones en un editor que muestre al usuario la justificación de cada cambio.
- Servicio de bajo coste en GPU de consumo: con 31,2 GiB de VRAM y 309 tok/s por usuario en una RTX 5090, es viable montar un corrector para un equipo pequeño sin GPUs de datacenter.
- Preprocesado de corpus multilingües: normalización gramatical de textos en 12 lenguas antes de alimentar pipelines de búsqueda, embeddings o entrenamiento de otros modelos.
- Evaluación de técnicas de cuantización: como artefacto de reproducibilidad del estudio de colocación de n-gramas, sirve para investigar el impacto del injerto quirúrgico de adaptadores sobre modelos NVFP4.
- Traducción por lotes con alta concurrencia: el autor reporta 261,7 tok/s con C=16 en modo sin especulación, adecuado para procesar colas de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 1.036 filas de test público bloqueadas:

| Benchmark | Base NVFP4 (32 GB) | P0 Full BF16 (96 GB) | P0-NVFP4 (1× RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 (12 lenguas) ↑ | 0,4375 | 0,6975 | 0,7282 |
| Tasa de sobreedición en texto limpio ↓ | 40,6 % | 8,9 % | 7,8 % |
| Explained JSON F0.5 ↑ | 0,5405 | 0,7382 | 0,7470 |
| JSON válido ↑ | 83,3 % | 91,7 % | 98,3 % |
| EuroMT chrF++ 66 pares ↑ | 60,59 | 61,14 | 61,12 |
| Retención general (40 ítems) ↑ | 77,5 % | 97,5 % | 95,0 % |
| Velocidad C=1 GEC / JSON / MT (tok/s) | 303,0 / 278,5 / 245,5 | — | 309,0 / 265,9 / 265,1 |
| Velocidad por lotes sin especulación | 171,8 (C=8: 382,2) | — | 174,2 (C=16: 261,7) |

El model-index de la model card declara además Edit F0.5 de 0,7192, sobreedición del 5,56 %, Explained JSON F0.5 de 0,7429, chrF++ de 61,69 en 66 pares, chrF++ de 60,53 en X↔Y directo y 97,5 % de retención general. Estas cifras difieren ligeramente de las de la tabla del README, por lo que conviene tratarlas como dos conjuntos de mediciones del mismo autor.

## Requisitos de hardware

- VRAM estimada: 31,2 GiB en modo interactivo (C≤4) con MTP3; 29,9 GiB en modo por lotes sin especulación. El repo completo ocupa 53,3 GB, y la versión BF16 de referencia requiere 96 GB.
- GPU recomendadas: RTX 5090 (32 GiB, sm120/Blackwell) como objetivo principal; cualquier GPU Blackwell con al menos 32 GiB. Para el checkpoint BF16 harían falta A100 80 GB o H100.
- Cabe en GPU de consumo: sí, específicamente en RTX 5090 de 32 GiB. En GPUs de 24 GiB no está documentado y probablemente no quepa.
- Despliegue: SGLang es el motor recomendado por el autor. El autor advierte de no activar PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True en configuraciones de 32 GiB con MTP3.
- Latencia y throughput: 7,62 ms de latencia inter-token (ITL) y factor de aceptación especulativa τ=2,58 en GEC; 309 tok/s por usuario en C=1; 382,2 tok/s agregados con C=8 sin especulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EuroGEC F0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 | 56,8B totales / 35B activos | no disponible | 0,7282 | apache-2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B (base) | 56,8B totales / 35B activos | no disponible | 0,4375 (NVFP4) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EuroGEC-v2-NVFP4 | no disponible | no disponible | no disponible | apache-2.0 (presumible) | Hugging Face (versión recomendada por el autor) |
| Qwen4-35B-A3B-EuroGEC-QSA (BF16) | 56,8B totales / 35B activos | no disponible | 0,6975 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de corrección gramatical de otros fabricantes en la información proporcionada para una comparación cruzada.

## Limitaciones y advertencias

- Checkpoint archivado: el propio autor recomienda migrar a Qwen4-35B-A3B-EuroGEC-v2-NVFP4 para producción; este modelo se mantiene solo por reproducibilidad del estudio.
- Resultados no verificados: todas las métricas están marcadas como verified: false y proceden del autor; no hay evaluación independiente.
- Sesgos: no documentados en la información disponible, pero al estar especializado en 12 lenguas europeas y entrenado sobre un dataset concreto, puede presentar sesgos de dominio y de registro.
- Riesgo de alucinación: no cuantificado; la retención general baja del 97,5 % (BF16) al 95,0 % (NVFP4), lo que indica una ligera pérdida de capacidades generales tras la cuantización.
- Cobertura lingüística limitada: fuera de las 12 lenguas declaradas el comportamiento no está caracterizado.
- Dependencia de hardware: el formato NVFP4 y la ruta optimizada están pensados para Blackwell (sm120); en GPUs anteriores el soporte puede ser limitado o requerir descompresión.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los pesos MTP de Alibaba.
- Advertencia operativa: no usar expandable_segments con MTP3 en 32 GiB, según el autor.
- Contexto máximo no documentado, lo que impide planificar cargas con ventanas largas sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4
- Adaptador fuente QSA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Versión recomendada v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de corrección gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Código, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
