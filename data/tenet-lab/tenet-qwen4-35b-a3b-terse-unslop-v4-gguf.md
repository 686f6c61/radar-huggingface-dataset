# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una cuantización GGUF publicada por tenet-lab sobre el modelo base Qwen/Qwen4-35B-A3B (licencia Apache-2.0). Se trata de una build "Terse-Unslop" calibrada por activaciones, orientada a reducir la verbosidad y los rechazos falsos del modelo original, y empaquetada con un esquema de división GPU + CPU (GPU Backbone + CPU PLE/Engram Split) pensado para ejecución en llama.cpp, Ollama y LM Studio.

El modelo conserva la naturaleza MoE del Qwen4-35B-A3B (35B parámetros con aproximadamente 3B activos por token, según el nombre) y añade capacidades de visión (pipeline image-text-to-text, con `mmproj`). El repo, de 62,9 GB, contiene dos shards GGUF principales: uno de pesos MoE en GPU (20,60 GiB) y otro con la tabla dispersa de embeddings por capa en RAM de host (10,73 GiB), para un total de 31,33 GiB en cuantización CKA-Q4_K_M.

Resulta relevante ahora por su enfoque en despliegue edge/appsec y su publicidad de métricas altas en tareas de razonamiento y código en cuantización Q4 (GSM8K 100 %, HumanEval 91,67 %), junto con una estrategia poco habitual de offloading selectivo de la capa de embeddings para encajar el modelo en GPUs de consumo con RAM de sistema amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP en `blk.40`; cuantizacion CKA-GGUF con PLE/Engram Split GPU+CPU |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B y ~3B activos |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B; sin desglose oficial disponible) |
| Longitud de contexto | No disponible en la informacion (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (shards 00001 y 00002), IQ4_NL (engram), IQ3_M (CKA), Q8_0 (shexp en MTP), imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio), con `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de tipo qwen4_moe con alrededor de 35B parámetros totales y unos 3B activos por token según la nomenclatura. tenet-lab aplica un proceso de compactación y refinamiento denominado REAP, un calibrado por activaciones (CKA, activation-calibrated) y una variante de ajuste "Terse-Unslop" orientada a reducir el exceso de explicaciones y la tasa de rechazos del modelo base. El empaquetado divide los pesos en dos ficheros GGUF: uno con la columna vertebral MoE (`00001-of-00002.gguf`, 20,60 GiB, destinado a VRAM) y otro con la tabla dispersa de embeddings por capa (`00002-of-00002.gguf` / `engram/Tenet-Qwen4-engram-IQ4_NL.gguf`, 10,73 GiB, pensado para RAM de host mediante `-ot per_layer_token_embd=CPU`). El repositorio incorpora también un `mmproj` para entrada image-text-to-text.

No se han publicado en la información disponible el detalle de tokens de entrenamiento, composición de datasets ni el pipeline de RLHF/DPO; los datos de ajuste se describen solo por el nombre de la variante (Terse-Unslop) y las etiquetas del repo (low-overrefusal, false-refusal-calibration, appsec). tenet-lab publica también un paper v4 (DOI 10.5281/zenodo.24945467) y un informe de sistemas (DOI 10.5281/zenodo.24845085) que, según la model card, documentan el método, aunque su contenido no está incluido en esta información.

## Capacidades

- Generación de texto en modo conversacional con soporte de modo pensamiento (`--reasoning on`/`off`, etiquetas think en la inferencia).
- Ajuste específico de razonamiento largo (CoT) con una receta de muestreo recomendada por el autor (`temperature 1.0`, `top_p 0.95`, `top_k 20`, `repeat_penalty 1.0` en modo thinking).
- Generación de código y razonamiento matemático (evalúa GSM8K y HumanEval en Q4_K_M).
- Capacidad imagen-texto (pipeline image-text-to-text, con fichero `mmproj`).
- Orientación a seguridad de aplicaciones y DevSecOps (etiquetas appsec, devsecops) y a reducir rechazos innecesarios ("low-overrefusal", "false-refusal-calibration").
- Integración lista para llama.cpp, Ollama y LM Studio; cifras de referencia de WikiText-2 PPL de 2,4406 en CKA-Q4_K_M.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso

- Automatización de razonamiento matemático en pipelines analíticos: el autor reporta 100 % en GSM8K (0-shot, CKA-Q4_K_M), por lo que sirve para cadenas de cálculo deterministas en entornos de oficina con GPU de consumo.
- Agentes de programación y generación de código: con un Pass@1 de 91,67 en HumanEval y soporte de modo pensamiento, puede integrarse en asistentes de codificación que requieran verificación interna antes de emitir el parche.
- Revisión de código y análisis estático en entornos DevSecOps: las etiquetas appsec/devsecops y el ajuste Unslop encajan con revisiones repetitivas donde no se desea que el modelo rechace consultas técnicas legítimas.
- Atención al cliente técnica de varias vueltas: la ventana de contexto configurable (el ejemplo usa 16384 tokens) permite mantener historial prolongado en un modelo de 3B activos con huella de GPU razonable.
- Procesamiento de documentos con imagen: la variante image-text-to-text con `mmproj` permite extraer texto y resumir capturas o escaneos dentro de flujos locales.
- Despliegue en portátiles o estaciones con GPU de gama alta y RAM amplia: la división GPU (20,6 GiB) + RAM (10,7 GiB) está pensada para hardware donde no cabe todo en VRAM de una sola vez.
- Evaluación local de aplicaciones en air-gapped: el repositorio enlaza utilidades de auditoría y el enfoque GGUF permite ejecución sin conexión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (CKA-Q4_K_M, llama-server sobre CUDA):

| Dataset / Metrica | Resultado | Verificado |
|---|---:|---|
| GSM8K (accuracy, 0-shot, CKA-Q4_K_M) | 100,00 % | No |
| HumanEval (Pass@1, CKA-Q4_K_M) | 91,67 % | No |
| WikiText-2 PPL | 2,4406 | No |

No se han publicado otros resultados de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 20,60 GiB para el shard 1 (`00001-of-00002.gguf`, Q4_K_M) en GPU; 10,73 GiB adicionales en RAM de host para el shard 2 con `-ot per_layer_token_embd=CPU`; total de pesos 31,33 GiB en CKA-Q4_K_M (incluye CKA-IQ3_M y `mmproj`).
- GPU recomendadas: no se especifican modelos concretos en la información; el layout GPU+RAM sugiere GPUs con 24 GB o más de VRAM (A100 40/80 GB, H100, RTX 4090) combinadas con RAM de sistema grande.
- ¿Cabe en GPU de consumo? Necesita al menos 24 GB de VRAM más RAM de host; no cabe completo en GPUs de 8–16 GB sin offloading adicional no documentado.
- Opciones de despliegue: llama.cpp (`llama-server`, >= #33626 según el autor), Ollama, LM Studio; el repo está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles; el autor recomienda `-ngl 99 -fa on --jinja -c 16384` y advierte que `repeat_penalty > 1.0` provoca bucles de hasta 64k tokens en GPQA/MMLU-Pro.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | 35B totales / ~3B activos | No disponible | GSM8K 100 % / HumanEval 91,67 % (autor) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible en esta informacion | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B / 3B activos | No disponible | No disponible | Apache-2.0 | GGUF 10,1 GiB |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 12B / 3B activos | No disponible | No disponible | Apache-2.0 | GGUF 7,8 GiB |

Los modelos compactos de 16B y 12B de la misma colección están pensados para GPUs de 4–16 GB o Mac; esta variante de 35B ocupa más VRAM pero con más capacidad total.

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval, PPL) son declarados por el autor y marcados como no verificados (`verified: false`); trátese como cifras autoinformadas y no como resultados reproducidos por terceros.
- El layout GPU+RAM requiere al menos 20,6 GiB de VRAM más RAM de host; no es un despliegue directo en GPUs de consumo de 8–16 GB.
- La configuración de muestreo es crítica: el autor advierte que `repeat_penalty > 1.0` desestabiliza el razonamiento y puede generar bucles de hasta 64k tokens en tareas como GPQA o MMLU-Pro.
- El ajuste "Unslop"/"low-overrefusal" reduce rechazos por diseño, lo que puede aumentar el riesgo de responder en lugar de declinar ante solicitudes sensibles; conviene probar en producción con filtros externos en dominios de seguridad.
- Riesgo de alucinación: no hay información sobre tasas de calibración ni sobre evals de veracidad aparte de GSM8K/HumanEval.
- Idiomas soportados no documentados; el modelo hereda el multilingüismo, si lo tiene, del Qwen4-35B-A3B, pero no se detalla.
- No se especifica la longitud máxima de contexto efectiva del modelo base ni del cuantizado; el ejemplo de despliegue usa 16384 tokens.
- La cuantización Q4 afecta a la precisión en tareas de razonamiento largo; los resultados autoinformados solo cubren tareas puntuales.
- Al ser un modelo GGUF de terceros sobre un modelo base, el usuario debe verificar la cadena de custodia de la cuantización (shards, hashes, `engram` y `mmproj`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub (tenet-lab): https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval (código: https://github.com/tenet-lab/SecGym-Eval)
- Edere PR Gate: https://tenet-lab.org/edere.html
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Colección Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Paquete PyPI: https://pypi.org/project/tenet-lab/
