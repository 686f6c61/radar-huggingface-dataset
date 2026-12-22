# tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una compilación GGUF derivada de Qwen/Qwen4-35B-A3B (Apache-2.0), publicada por tenet-lab. Se trata de un modelo MoE (Mixture of Experts) sometido a compactación mediante la técnica REAP con calibración por activaciones y destilación Teacher Top-64 Forward-KL, que reduce el número de expertos de 256 a 112. El resultado es una variante de 16B de parámetros totales con 3B activos, empaquetada en cuantizaciones GGUF listas para llama.cpp, Ollama y LM Studio.

El modelo se distribuye con un diseño de partición GPU + CPU: el backbone MoE principal reside en VRAM y una tabla dispersa PLE/Engram se ubica en RAM del host, lo que permite ejecutar una arquitectura de mayor tamaño en GPUs de consumo (el shard principal ocupa 10,10 GiB). La variante "Terse-Unslop" apunta a reducir la verbosidad y calibrar los falsos rechazos, orientándose a casos de uso de AppSec y DevSecOps con menos sobre-rechazo. Incluye además soporte de visión (pipeline image-text-to-text) y cuantización CKA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4-35B-A3B, compactada REAP (256 → 112 expertos) |
| Parámetros totales | 37.792.221.056 (según metadatos del Hub); el nombre comercial indica 16B |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de quickstart usa `-c 16384`) |
| Tipos de cuantización | GGUF: CKA-Q4_K_M, CKA-IQ3_M, IQ4_NL (tabla PLE/Engram), shard `blk.40` en Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards + `mmproj` para visión) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y aplica una compactación REAP guiada por activaciones junto con una destilación Teacher Top-64 Forward-KL que reduce el número de expertos de 256 a 112. El paquete resultante separa el backbone MoE (shard 1, 10,10 GiB, destinado a VRAM) de una tabla dispersa PLE/Engram en formato IQ4_NL (shard 2, 10,73 GiB, destinada a RAM del host mediante `-ot per_layer_token_embd=CPU`). El total CKA-Q4_K_M ocupa 20,83 GiB e incluye CKA-IQ3_M y el `mmproj` de visión.

La variante "Terse-Unslop" incorpora ajuste orientado a respuestas concisas y calibración de falsos rechazos (low-overrefusal / false-refusal-calibration). Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El autor referencia un paper v4 y un informe de sistemas con DOI de Zenodo, pero su contenido no se detalla aquí.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `conversational`).
- Capacidad de visión / image-text-to-text (incluye `mmproj`).
- Razonamiento matemático y resolución de problemas (GSM8K 0-shot reportado).
- Generación de código (HumanEval Pass@1 reportado).
- Orientación a seguridad de aplicaciones (AppSec / DevSecOps) y reducción de sobre-rechazo.
- Soporte de ejecución en llama.cpp, Ollama y LM Studio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente de revisión de código en pipelines de DevSecOps: el modelo puede analizar fragmentos de código y señalar problemas de seguridad, aprovechando su ajuste orientado a AppSec y su baja tasa de sobre-rechazo para no bloquear consultas legítimas.
- Generación de código en entornos de desarrollo local: con cuantización Q4_K_M y partición GPU+CPU, puede ejecutarse en estaciones de trabajo con GPU de consumo para autocompletado y generación de funciones.
- Razonamiento matemático asistido: los resultados reportados en GSM8K (95% 0-shot) lo hacen adecuado para resolución de problemas aritméticos y explicación paso a paso en herramientas educativas.
- Análisis de imágenes con texto asociado: gracias al pipeline image-text-to-text y el `mmproj`, puede describir o interpretar imágenes junto a instrucciones textuales en flujos de documentación técnica.
- Despliegue en edge AI / entornos air-gapped: el empaquetado GGUF y la separación GPU/RAM permiten ejecutarlo en máquinas sin conexión y con recursos limitados, relevante en auditorías de seguridad.
- Chat conversacional de contexto medio: el ejemplo de quickstart con `-c 16384` sugiere uso en conversaciones multi-turno de hasta 16K tokens en llama-server.
- Evaluación comparativa de modelos compactados: útil como referencia para investigadores que estudian técnicas de pruning de expertos MoE (REAP) y su impacto en rendimiento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 95,00% |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 88,33% |
| WikiText-2 | Perplejidad (PPL) | 2,6922 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: el shard principal Q4_K_M ocupa 10,10 GiB en GPU; el shard 2 (10,73 GiB) se descarga a RAM del host. El total CKA-Q4_K_M es de 20,83 GiB.
- GPU recomendadas: no especificadas en la información; por el tamaño del shard en VRAM, encaja en GPUs con 12 GB o más (p. ej. RTX 3060 12GB, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, con la partición GPU+CPU descrita (`-ot per_layer_token_embd=CPU`).
- Opciones de despliegue: llama.cpp (requiere versión >= #33626 según el autor), llama-server, Ollama, LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-Compact (este) | 37,8B totales / 3B activos (nombre comercial 16B-A3B) | No disponible | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Apache-2.0 | HF |
| Tenet-Qwen4-12B-A3B-UltraCompact | 12B-A3B (según nombre) | No disponible | Apache-2.0 (según colección) | GGUF en HF |
| Tenet-Gemma-4-14B-A4B-Compact | 14B-A4B (según nombre) | No disponible | Apache-2.0 (según colección) | GGUF en HF |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (GSM8K 95%, HumanEval 88,33%) son declarados por el autor y figuran como no verificados; deben tomarse con cautela.
- Al ser un modelo podado (256 → 112 expertos), puede perder capacidades respecto al Qwen4-35B-A3B original en dominios no cubiertos por la calibración.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe homogéneo.
- La longitud de contexto oficial no está especificada; el ejemplo usa 16K, pero no debe asumirse un máximo mayor sin verificación.
- El ajuste "Unslop" y la calibración de falsos rechazos pueden alterar el comportamiento de seguridad del modelo base; conviene validar en producción.
- El despliegue requiere una versión concreta de llama.cpp (>= #33626) y la opción `-ot per_layer_token_embd=CPU`; sin ella, el modelo puede no cargar correctamente.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
