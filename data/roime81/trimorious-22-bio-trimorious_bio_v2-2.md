# roime81/trimorious-22-bio-TRIMORIOUS_BIO_v2.2

## Resumen

TRIMORIOUS BIO v2.2 es un checkpoint de investigación de tipo MoE (mixture of experts) desarrollado por el usuario roime81, orientado a generación de texto en el ámbito científico. Con 1.229 millones de parámetros totales, arquitectura basada en transformer con 18 capas, atención de 16 cabezas Q y 4 KV, RMSNorm y RoPE, se distribuye en formato safetensors y BF16. Su contexto configurado es de 2.048 tokens y el tokenizador es un BPE a nivel de byte con 32.768 entradas.

El modelo no es un entrenamiento a gran escala: parte de un checkpoint previo y aplica un pilot de continuación multidisciplinar de 128 pasos de optimización sobre 32.768 tokens objetivo, con 134.588.416 parámetros entrenables y el backbone de expertos y atención congelado. Los datos proceden de documentación de software científico y artículos de texto completo con licencia abierta, con procedencia documentada.

Es relevante ahora únicamente como evidencia de ingeniería de investigación: el autor publica manifiestos de procedencia, auditorías de dataset, ablaciones de router y resultados de evaluación con hashes de fuente. No obstante, el propio autor advierte que no es un asistente científico ni clínico de producción, y que la competencia demostrada es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Top-2 SwiGLU C2, 18 capas, RMSNorm, RoPE, 16 Q / 4 KV heads |
| Parámetros totales | 1.229.301.832 |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.048 tokens (configurado) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), código de modelado custom (`trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos Top-2 y activación SwiGLU C2, 18 capas, 16 cabezas de consulta y 4 de clave/valor, normalización RMSNorm y embeddings rotatorios RoPE. El tokenizador es BPE a nivel de byte con 32.768 tokens. El contexto configurado es de 2.048 tokens y el modelo no utiliza KV cache según la model card. Los pesos se exportan en BF16, aunque el cómputo del pilot se realizó en `torch.float32`.

El entrenamiento consiste en un pilot post-migración de 128 pasos de optimizador con 32.768 tokens objetivo y 134.588.416 parámetros entrenables, manteniendo congelados el backbone de expertos y la atención. Los embeddings de tokens, la cabeza de salida y el estado C2 se inicializaron durante la migración y se entrenaron en el pilot anterior. La pérdida en held-out bajó de 9,9743 a 7,6652 sobre 9.216 objetivos. Los datos combinan documentación de software científico y artículos de texto completo con licencia abierta, con procedencia fijada y documentada; el tokenizador ya había visto el corpus de documentación de software, mientras que la colección de artículos es nueva. El autor indica explícitamente que no se trata de un preentrenamiento a gran escala. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado de `text-generation`.
- Razonamiento científico limitado: responde preguntas de opción múltiple tipo PubMedQA y GPQA Diamond, aunque con precisión baja.
- Evaluación de probabilidad de etiqueta de respuesta (answer-label likelihood) en tareas de opción múltiple.
- Generación numérica codiciosa para problemas aritméticos, sin éxito demostrado en GSM8K.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre arquitecturas MoE: el checkpoint sirve para estudiar el comportamiento de un router Top-2 con backbone congelado y parámetros entrenables reducidos, gracias a los manifiestos de ablación publicados.
- Reproducibilidad de pipelines de entrenamiento: los ficheros `training_manifest.json`, `corpus_manifest.json` y `dataset_audit.json` permiten replicar la procedencia y el protocolo de un pilot de continuación sobre corpus científico.
- Evaluación de protocolos de benchmark: el autor publica predicciones ítem a ítem en `evaluation_full.json`, útil para auditar metodologías de evaluación zero-shot con log-verosimilitud condicional.
- Estudio de migración de checkpoints: la inicialización de embeddings, cabeza y estado C2 durante la migración documentada permite analizar el impacto de reinitializar componentes en modelos pequeños.
- Docencia y experimentación académica: con 1.229 M de parámetros y pesos BF16, puede cargarse en entornos de investigación para ilustrar el funcionamiento interno de un MoE sin requerir infraestructura de gran escala.
- Análisis de limitaciones en QA científico: los resultados en PubMedQA y GPQA Diamond permiten estudiar por qué un modelo pequeño con entrenamiento mínimo falla en razonamiento científico, sirviendo como línea base negativa.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las muestras pequeñas son deterministas y no equivalen a puntuaciones oficiales de leaderboard. Los conjuntos completos incluyen identificadores ya muestreados y no constituyen una comparación held-out fresca.

| Benchmark | Antes del pilot inicial | Después del pilot inicial | v2.2 actual |
|---|---:|---:|---:|
| PubMedQA (muestra) | 6/24 | 9/24 | no disponible |
| GPQA Diamond (muestra) | 4/24 | 9/24 | no disponible |
| GSM8K (muestra) | 0/24 | 0/24 | no disponible |
| PubMedQA (completo) | 153/500 (30,60 %) | 191/500 (38,20 %) | 169/500 (33,80 %) |
| GPQA Diamond (completo) | 53/198 (26,77 %) | 52/198 (26,26 %) | 58/198 (29,29 %) |
| GSM8K (completo) | 0/1319 (0,00 %) | 0/1319 (0,00 %) | 0/1319 (0,00 %) |

Protocolo: zero-shot con log-verosimilitud condicional de etiqueta para PubMedQA y GPQA Diamond; generación codiciosa del número final con un máximo de 8 tokens nuevos y parseo numérico estricto para GSM8K. Cómputo en CPU FP32 sobre pesos BF16 publicados. Los fallos por límite de contexto y las generaciones inválidas cuentan como incorrectos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1.229 M × 2 bytes), más overhead de activaciones y del código custom; en la práctica, entre 4 y 6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para evaluación en FP32 se recomienda una GPU con 12 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y revisión fijada por SHA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el código de modelado es custom y el formato es safetensors, no GGUF.
- Latencia y throughput: no disponibles. El modelo no usa KV cache según la model card, lo que limita el rendimiento en generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| TRIMORIOUS BIO v2.2 | 1.229 M | 2.048 | apache-2.0 | Hugging Face | Checkpoint de investigación, sin KV cache, código custom |
| Galactica (1.3B) | 1.300 M | 2.048 | CC-BY-NC 4.0 | Hugging Face | Modelo científico de Meta; el autor declara no reclamar superioridad sobre él |
| TinyLlama 1.1B | 1.100 M | 2.048 | apache-2.0 | Hugging Face | Modelo generalista pequeño, ampliamente soportado en llama.cpp y vLLM |
| Phi-1.5 (1.3B) | 1.300 M | 2.048 | MIT | Hugging Face | Enfocado en razonamiento y código, con soporte estándar en transformers |

La comparación directa de rendimiento no es posible con los datos publicados: TRIMORIOUS BIO v2.2 solo reporta benchmarks parciales con protocolo no oficial y no ofrece resultados en MMLU, HumanEval ni otras tareas estándar que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Entrenamiento insuficiente para uso científico o clínico fiable, según el propio autor.
- Procedencia de datos y pesos heredados no verificada.
- GSM8K en 0/1319 en todos los checkpoints: no hay capacidad aritmética demostrada.
- PubMedQA y GPQA Diamond con precisión baja (33,80 % y 29,29 % en el conjunto completo), lejos de un uso práctico.
- Contexto limitado a 2.048 tokens y ausencia de KV cache, lo que restringe conversaciones largas y generación eficiente.
- Solo inglés; sin soporte multilingüe.
- Requiere `trust_remote_code=True` con código de modelado custom; es imprescindible revisar el código y fijar el commit exacto antes de cargarlo.
- Licencia apache-2.0, pero el autor advierte que no hay garantía global de derechos comerciales por la procedencia no verificada de datos y pesos.
- Riesgo de alucinación elevado en dominios científicos dada la escasa competencia medida.
- No se han publicado evaluaciones de sesgo ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/roime81/trimorious-22-bio-TRIMORIOUS_BIO_v2.2
- Resultados de evaluación completos: `evaluation_full.json` en el repositorio
- Resultados de evaluación del pilot: `evaluation_results.json` en el repositorio
- Manifiesto de entrenamiento: `training_manifest.json` en el repositorio
- Validación de fase 3: `phase3_validation.json` en el repositorio
- Ablación de router: `router_ablation.json` en el repositorio
- Auditoría de dataset: `dataset_audit.json` en el repositorio
- Manifiesto de corpus: `corpus_manifest.json` en el repositorio
- Checkpoint inicial: revisión `676e22128634cc795d12bc6fa8f6e3acd8525e2d`
- Checkpoint tras pilot inicial: revisión `9c2878807ce493d3363965c11e9913180fc18671`
- Checkpoint actual: revisión `6dfa6bfacb25a2009b70a7600205a98adf8d5c10`
