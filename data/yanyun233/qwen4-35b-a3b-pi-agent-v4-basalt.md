# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt

## Resumen

Qwen4-35B-A3B Pi-Agent v4 Basalt es un empaquetado cuantizado en NVFP4 del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario Yanyun233 como un unico fichero `.basalt` (31,90 GiB) construido con la herramienta `jesdga95/basalt` a partir de la fusion FP32 de varios checkpoints: `ukisai/Swift-Qwen4-35B-A3B`, `Qwen/Qwen4-35B-A3B`, `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA`, `AtomicChat/Qwen4-35B-A3B-Pi-LoRA` y `RadixArk/Qwen4-35B-A3B-Dflash2`.

El modelo esta orientado a tareas de agente (Pi-Agent), con soporte multimodal de imagen y texto, y se distribuye en dos variantes: Standard y Uncensored (esta ultima con ajustes de pesos que reducen los rechazos). Incorpora decodificacion especulativa DFlash 2, Multi-Token Prediction (MTP) y una torre de vision ViT de 27 bloques, todo empaquetado en el mismo fichero.

Su relevancia radica en que ofrece un modelo MoE de 35B con contexto de hasta 262.144 tokens en un formato optimizado para GPUs NVIDIA Blackwell con NVFP4, lo que reduce el requisito de VRAM a unos 32 GiB frente a los ~70 GiB de una version BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision ViT de 27 bloques, MTP y DFlash 2 |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun el sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (configurado en el quickstart con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, INT8 en proyecciones densas y cabeza de salida, FP8 en hyper-connections, IQ4_NL en PLE |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (unico fichero, 31,90 GiB); existen exportaciones GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. Incluye una torre de vision ViT de 27 bloques para entrada de imagenes, Multi-Token Prediction (MTP) para acelerar la generacion y decodificacion especulativa DFlash 2.

El checkpoint publicado es el resultado de una fusion (merge) de varios modelos: `ukisai/Swift-Qwen4-35B-A3B` como base, LoRAs de Pi-Agent de `jamesarslan` y `AtomicChat` (esta ultima aplicada en la capa L39 de `q/v_proj`), y `RadixArk/Qwen4-35B-A3B-Dflash2`. La cuantizacion NVFP4 se realizo con pesos por columna ponderados por GPU (`--expert-device cuda --expert-stats v5_expert_stats.npz`), derivados de un fichero de estadisticas `v5_golden_10240.imatrix`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en LiveCodeBench v6 y MATH-200).
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text`), con torre ViT de 27 bloques.
- Soporte de agentes y razonamiento multi-paso (orientado a Pi-Agent, con When2Call para decision de llamadas a herramientas).
- Soporte de tool calling / function calling (evaluado con When2Call).
- Modo de razonamiento extendido (`high`, `xhigh` en las evaluaciones).
- Decodificacion especulativa DFlash 2 y Multi-Token Prediction para acelerar la generacion.
- Variante Uncensored con reduccion de rechazos (0/228 rechazos duros en la evaluacion del autor).
- Adaptador de harness (`harness-adapter` segun los tags).

## Casos de uso

- Agentes autonomos multi-paso: el modelo esta ajustado con LoRAs de Pi-Agent y soporta tool calling, por lo que puede encadenar llamadas a herramientas y razonamiento intermedio en tareas de automatizacion.
- Generacion de codigo en produccion: con LiveCodeBench v6 en torno al 50-53% y soporte de function calling, es adecuado para asistentes de codigo integrados en pipelines de CI/CD.
- Atencion al cliente automatizada: la ventana de contexto de hasta 262.144 tokens permite mantener conversaciones multi-turno muy largas con historial extenso.
- Analisis de documentos con imagenes: la torre ViT de 27 bloques permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento cientifico y matematico: GPQA-Diamond en torno al 85% y MATH-200 en torno al 80% lo hacen util para asistencia en dominios tecnicos.
- Despliegue en GPUs Blackwell con VRAM limitada: el formato NVFP4 de 31,90 GiB permite ejecutar un modelo de 35B en una sola GPU de 48 GB o en configuraciones de 32 GB con margen ajustado.
- Evaluacion de modelos sin censura: la variante Uncensored esta pensada para investigacion sobre comportamiento de rechazo y seguridad.
- Inferencia en Apple Silicon: existen exportaciones MLX 4-bit en repositorios hermanos para equipos con chips Apple.

## Benchmarks y rendimiento

Los datos disponibles corresponden a exportaciones GGUF construidas desde los mismos pesos BF16 fusionados; el export NVFP4 de este repositorio no ha sido re-evaluado de forma independiente en estos benchmarks, segun indica el propio autor.

| Benchmark | Variante / cuantizacion | Resultado |
|---|---|---|
| LiveCodeBench v6 (175, `high`) | v5.0-Standard Q6_K | 93/175 (53,14%) |
| LiveCodeBench v6 (175, `high`) | v5.0-Uncensored Q4_K_M | 89/175 (50,86%) |
| GPQA-Diamond (198, `xhigh`) | v5.0-Standard Q6_K | 170/198 (85,86%) |
| GPQA-Diamond (198, `xhigh`) | v5.0-Uncensored Q4_K_M | 169/198 (85,35%) |
| C-Eval | Q4_K_M | 94,23% |
| MATH-200 | Q4_K_M | 80,5% |
| MMLU-Pro | Q4_K_M | 226/280 |
| IFEval (strict) | v5.0-Uncensored | 80,96% |
| When2Call | v5.0-Uncensored | 76,33% |
| Refusal (228 bilingual harm) | v5.0-Uncensored Q4_K_M | 0/228 (0,00%) rechazos duros |

Nota: los resultados corresponden a la version v5.0 del autor, no a la v4 del identificador del repositorio. No se han publicado resultados de benchmarks especificos para el formato NVFP4 de este repositorio.

## Requisitos de hardware

- VRAM estimada: ~31,90 GiB para el fichero NVFP4, mas overhead de KV cache; con contexto de 262.144 tokens y KV en INT8 el requisito real es mayor.
- GPU recomendadas: NVIDIA Blackwell (serie B100/B200/RTX 50) por el soporte nativo de NVFP4; el quickstart usa `basalt serve` con `--kv int8`.
- Cabe en GPU consumer: si, en GPUs Blackwell con 32 GB o mas (por ejemplo RTX 5090 de 32 GB, con margen ajustado); en GPUs Ampere/Ada sin soporte NVFP4 nativo el rendimiento sera inferior.
- Opciones de despliegue: `basalt serve` (herramienta `jesdga95/basalt`), exportaciones GGUF para llama.cpp/Ollama, y MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Pi-Agent v4 Basalt (este) | 35B totales / ~3B activos | 262.144 | Apache 2.0 | `.basalt` NVFP4 | Fusion de LoRAs Pi-Agent, multimodal, DFlash 2 y MTP |
| Qwen/Qwen4-35B-A3B | 35B / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste de agente |
| ukisai/Swift-Qwen4-35B-A3B | 35B / ~3B activos | no disponible | Apache 2.0 | safetensors | Base del merge |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / ~3B activos | no disponible | Apache 2.0 | safetensors | Variante con decodificacion especulativa DFlash 2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion proporcionada.
- Limitaciones de idioma: solo ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de multiples checkpoints cuyas licencias deben verificarse individualmente.
- La variante Uncensored reduce los rechazos a 0/228 en la evaluacion del autor, lo que implica riesgo de generar contenido danino; no es adecuada para produccion sin filtros adicionales.
- El formato `.basalt` y la cuantizacion NVFP4 requieren hardware NVIDIA Blackwell; no hay soporte documentado en GPUs anteriores.
- Los benchmarks publicados corresponden a exportaciones GGUF de la version v5.0, no al fichero NVFP4 de este repositorio; el rendimiento real de esta cuantizacion puede diferir.
- El identificador del repositorio indica v4 mientras que la model card describe v5.0; existe ambiguedad sobre la version exacta empaquetada.
- El contexto de 262.144 tokens requiere KV cache en INT8 y VRAM adicional significativa.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Herramienta Basalt: https://github.com/jesdga95/basalt
- Repositorio de evaluaciones: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Exportaciones GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Exportacion MLX 4-bit Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit
- Exportacion MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit
- Coleccion v5.0: https://huggingface.co/collections/Yanyun233/qwen4-35b-a3b-pi-agent-v50-swift-edition-6b20a95d15b6d7a0e23e18b7
- Rama v4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt/tree/v4
