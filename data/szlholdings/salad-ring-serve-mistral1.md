# SZLHOLDINGS/salad-ring-serve-mistral1

## Resumen

`salad-ring-serve-mistral1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `unsloth/mistral-7b-instruct-v0.2`, un Mistral 7B Instruct v0.2 afinado por Unsloth. El repositorio se presenta como un artefacto interno de un "estate" de modelos con gobernanza propia (etiquetas `szl-estate`, `szl-kind:adapter`, `szl-audit:2026-12-21`) y la propia model card lo marca como "historical/superseded frontier artifact", es decir, sustituido por una línea posterior del mismo autor.

El interés técnico es limitado: no hay información pública sobre el dataset de entrenamiento, hiperparámetros del adaptador ni evaluación de capacidades. La model card documenta únicamente que la carga del adaptador y una generación se ejecutaron en CPU el 2026-12-08, con una única muestra de salida (`'Per the estate doctrine (szl-'`). Las descargas y "likes" son 0, y la card contiene además instrucciones de carga contradictorias: la sección de 2026-12-21 menciona `Qwen/Qwen3.5-9B` como base en un ejemplo, mientras que el campo `base_model` y el quickstart verificado apuntan a `unsloth/mistral-7b-instruct-v0.2`.

Su relevancia es esencialmente de trazabilidad y auditoría de artefactos internos, no de rendimiento comparativo: no aporta benchmarks ni detalles de entrenamiento que permitan situarlo frente a alternativas públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Mistral 7B Instruct v0.2 |
| Parametros totales | No disponible (el adaptador son pesos diferenciales; el base es de ~7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Mistral v0.2 soporta 32 768 tokens) |
| Tipos de cuantizacion | No disponible (el quickstart carga en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), en subcarpetas `checkpoint-105/`, `checkpoint-200/` y `final/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre un Mistral 7B Instruct v0.2 afinado por Unsloth. La arquitectura efectiva en inferencia es la del base: transformer decoder-only con atención de ventana deslizante y RoPE heredada de Mistral. La model card no detalla rango LoRA, módulos objetivo, learning rate, número de pasos ni composición del dataset de entrenamiento; solo indica la existencia de checkpoints a 105 y 200 pasos y un `final/`.

La información de entrenamiento disponible se reduce a metadatos de gobernanza: escaneo de secretos sobre todos los ficheros de texto y el historial de git con cero hallazgos (lap108), auditoría de modelos del 2026-12-06 (lap105) y una verificación de carga y generación ejecutada en CPU el 2026-12-08T03:08:38Z. No se documentan RLHF, DPO ni innovaciones técnicas propias del adaptador.

## Capacidades

- Generación de texto en inglés heredada del base Mistral 7B Instruct v0.2; únicamente hay evidencia pública de una generación truncada en la verificación CPU.
- Razonamiento, código y matemáticas: no disponibles como capacidades verificadas para este adaptador (no hay evaluación publicada).
- Tool calling y function calling: no disponible; el adaptador no documenta plantillas de herramientas propias.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo `language` del repositorio está vacío).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Trazabilidad y auditoría: el repositorio incluye etiquetas y sellos de gobernanza (`szl-audit:2026-12-21`, `szl-kind:adapter`) que permiten verificar procedencia dentro del estate del autor.

## Casos de uso

- Evaluación de linaje de artefactos internos: el adaptador se puede cargar en un pipeline de auditoría para verificar que el checkpoint `final/` corresponde al `adapter_config.json` esperado y que la procedencia declarada (lap105/lap108) se sostiene, gracias a los sellos de gobernanza y al registro de verificación en `SZLHOLDINGS/wave-logs`.
- Reproducción de una generación en CPU: el quickstart documentado se ejecutó íntegramente en CPU con `dtype="bfloat16"`, lo que permite reproducir la comprobación de carga y generación en máquinas sin GPU como prueba de humo de despliegue.
- Base para ajuste adicional sobre Mistral 7B en entornos con VRAM limitada: al ser un adaptador PEFT, se puede combinar con el base y aplicar nuevos adaptadores o merging para experimentos de investigación con huella de memoria reducida.
- Documentación de referencia para diseño de pipelines PEFT con subcarpetas: el repositorio ejemplifica el patrón de guardar adaptadores en subcarpetas (`checkpoint-105/`, `checkpoint-200/`, `final/`), útil como caso de estudio para evitar el error habitual de cargar desde la raíz del repo.
- Pruebas de sustitución de base: si se quiere comprobar la compatibilidad del adaptador con otro base de la misma familia, se puede montar el adaptador sobre distintas revisiones de Mistral 7B y medir la degradación de la generación (por ejemplo, con la muestra `'Per the estate doctrine (szl-'` como referencia).
- Archivo histórico de experimentos: como artefacto marcado como "superseded", sirve para conservar la trazabilidad de una línea de modelos ya abandonada sin necesidad de mantener los pesos completos, al ocupar el repo 2,9 GB frente a un full fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evidencia de ejecución es una muestra parcial de generación (`'Per the estate doctrine (szl-'`) obtenida en una verificación en CPU el 2026-12-08; no se reportan MMLU, HumanEval, GSM8K ni latencias.

## Requisitos de hardware

- VRAM estimada: al cargar el adaptador PEFT debe cargarse también el base Mistral 7B Instruct v0.2. En bfloat16, el base ocupa aproximadamente 14-15 GB de VRAM más el adaptador (el repo completo ocupa 2,9 GB en disco, incluyendo tres checkpoints). En cuantización 4 bits del base, el consumo bajaría a la horquilla de 4-6 GB, aunque el adaptador lo documenta solo en bfloat16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bfloat16 sin cuantizar; dos RTX 4090 (24 GB cada una) o una única RTX 3090/4090 con cuantización del base.
- ¿Cabe en GPU de consumo? Sí, con el base cuantizado (por ejemplo, 4 bits en RTX 3060 12 GB o RTX 4070 12 GB); en bfloat16 no cabe en una GPU de 16 GB.
- Opciones de despliegue: `transformers` + `peft` (patrón documentado en la card); vLLM permite cargar adaptadores LoRA, pero el modelo tiene que fusionarse previamente con el base; llama.cpp/Ollama solo aplicables tras fusionar y convertir el resultado a GGUF.
- Latencia y throughput: no disponibles. La única medición pública es que una carga y generación se ejecutó en CPU, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/salad-ring-serve-mistral1` (adaptador sobre Mistral 7B v0.2) | 7 B efectivos (~7,24 B base) | No disponible (base: 32 768) | Sin benchmarks publicados | Apache 2.0 | HF, 0 descargas |
| `unsloth/mistral-7b-instruct-v0.2` (base) | 7 B | 32 768 | Publicados por el autor del base y evaluaciones de Mistral v0.2 (no reproducidos aquí) | Apache 2.0 | HF, ampliamente descargado |
| `mistralai/Mistral-7B-Instruct-v0.2` (original) | 7 B | 32 768 | Publicados en la card de Mistral | Apache 2.0 | HF |
| `Qwen/Qwen3.5-9B` (citado por error en la sección de carga del 2026-12-21) | 9 B aprox. | No disponible | No disponible | No disponible | HF |

No se han publicado comparativas propias del adaptador; la fila de Qwen se incluye solo porque aparece en la card como base en un ejemplo de carga, lo que constituye una inconsistencia documental relevante, no una alternativa verificada.

## Limitaciones y advertencias

- Artefacto marcado como "historical/superseded": el propio autor lo sustituye por una línea posterior; no debe usarse como referencia de estado del arte.
- Cero descargas y cero likes: no existe comunidad, issues ni validación externa. El repo entero ocupa 2,9 GB y contiene 130 ficheros y 46 ficheros de pesos, incluyendo checkpoints intermedios.
- Inconsistencia en la documentación: el campo `base_model` y el quickstart verificado apuntan a `unsloth/mistral-7b-instruct-v0.2`, mientras que la sección "How to load this adapter" del 2026-12-21 usa `Qwen/Qwen3.5-9B` en el ejemplo. Hay que leer `adapter_config.json` antes de cargar y no fiarse del ejemplo.
- La carga desde la raíz del repositorio falla: los adaptadores están en subcarpetas (`checkpoint-105/`, `checkpoint-200/`, `final/`) y es obligatorio indicar `subfolder`.
- Riesgo de alucinación no evaluado: la única muestra documentada es una generación truncada de 26 caracteres, insuficiente para medir calidad.
- Idiomas no declarados: el campo `language` está vacío; no hay garantía de comportamiento multilingüe más allá del base.
- Licencia Apache 2.0 del adaptador, pero el uso comercial efectivo también depende de las condiciones del base `unsloth/mistral-7b-instruct-v0.2` y, en su caso, del copyright de Mistral AI sobre la arquitectura y los pesos originales.
- El dominio de los datos parece interno ("estate doctrine"); puede inducir sesgos o derivas de estilo no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-mistral1
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.2
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Registros de auditoría: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Repositorio del autor: https://github.com/szl-holdings
