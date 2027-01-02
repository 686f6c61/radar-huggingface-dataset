# qbz506/prabhasa-b_s

## Resumen

prabhasa-b_s es un encoder de tipo masked language model (MLM) desarrollado por qbz506 (proyecto TechNektar) presentado como submission a la edición estricta de BabyLM 2026 (corpus de 100M de palabras). Implementa la arquitectura ELC-PSALM: un encoder transformer con RoPE, embeddings de morfemas Vidyut en codificación N-hot, enmascarado consciente de kāraka (roles semánticos del sánscrito según la gramática de Pāṇini) y entrenamiento con el optimizador Muon.

El modelo cubre inglés y sánscrito y resuelve tareas de fill-mask y evaluación de conocimiento gramatical, con un foco explícito en si los mecanismos inspirados en la tradición pāṇiniana aportan ganancias medibles en el benchmark BLiMP. Los resultados publicados reportan un BLiMP-PLL de 73,06 con una única semilla y un Text-Avg de 55,99, ligeramente por encima de la línea base de referencia (~54).

Es relevante ahora porque documenta de forma pre-registrada y honesta qué mecanismos funcionan y cuáles no: las ganancias robustas provienen de la arquitectura (RoPE) y del objetivo puro-MLM, mientras que los mecanismos pāṇinianos (enmascarado y objetivo auxiliar de kāraka) no muestran mejoras estadísticamente significativas en BLiMP. El checkpoint tiene 130.264.068 parámetros en pesos completos y un repositorio de 15,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELC-PSALM: encoder transformer con RoPE, embeddings N-hot de morfemas Vidyut y enmascarado consciente de kāraka |
| Parametros totales | 130.264.068 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, sa (inglés y sánscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors, con código personalizado (`trust_remote_code=True`) |
| Tarea pipeline | fill-mask (masked-lm) |
| Biblioteca | transformers |
| Requisitos de carga | `trust_remote_code=True` |

## Arquitectura y entrenamiento

prabhasa-b_s es un encoder de tipo masked language model de 130,26 millones de parámetros. La arquitectura ELC-PSALM combina RoPE para la codificación posicional, embeddings de morfemas Vidyut en codificación N-hot orientados al sánscrito, enmascarado consciente de kāraka y entrenamiento con el optimizador Muon. El objetivo de entrenamiento es MLM puro o híbrido, según indica la model card.

El entrenamiento se realizó sobre la configuración estricta de BabyLM 2026 (corpus de 100M de palabras). La model card documenta hallazgos pre-registrados y controlados: F1, el efecto del objetivo es dependiente de escala (pure-MLM gana a 100M y es neutro a 10M); F2, el enmascarado de kāraka es causalmente nulo con presupuesto equivalente (diferencia K−C de +0,10, no significativa); F3, el objetivo auxiliar de kāraka no produce una mejora significativa en BLiMP (5 semillas, diferencia de +0,76, no significativa). Los autores concluyen que las ganancias robustas provienen de la arquitectura (RoPE) y del objetivo (pure-MLM), y que los mecanismos pāṇinianos contribuyen a la interpretabilidad y al diseño, no a una ganancia medida en BLiMP. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Relleno de huecos (fill-mask) en inglés y sánscrito.
- Modelado de lenguaje enmascarado (MLM puro o híbrido).
- Evaluación de conocimiento lingüístico y gramatical (BLiMP, BLiMP-supplement, entity-tracking).
- Corpus de preentrenamiento de 100M de palabras con sesgo hacia la evaluación psicolingüística de bajo recurso.
- Soporte de embeddings de morfemas para sánscrito mediante Vidyut N-hot.
- Carga mediante `AutoModelForMaskedLM` y `AutoTokenizer` con `trust_remote_code=True`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Evaluación psicolingüística de under-100M models: usar prabhasa-b_s como checkpoint de referencia en BabyLM 2026 para análisis de BLiMP, BLiMP-supplement y entity-tracking con control caeteris paribus sobre la arquitectura RoPE.
- Transcripción y prediction masking de sánscrito: el modelo incorpora embeddings de morfemas Vidyut y enmascarado consciente de kāraka, útil para tareas de fill-mask en corpus sánscritos etiquetados morfológicamente.
- Investigación sobre sesgos de inducción gramatical de bajo recurso: al entrenar sobre solo 100M de palabras, sirve para estudiar cómo la arquitectura (RoPE) y el objetivo (pure-MLM) contribuyen al aprendizaje lingüístico frente a la línea base.
- Estudio de la tradición pāṇiniana aplicada al PLN: el modelo documenta honestamente que los mecanismos de kāraka no mejoran BLiMP, por lo que es un caso de reproducibility y negative results en diseño de arquitecturas basadas en gramática explícita.
- Experimentos de tokenización morfológica: los embeddings N-hot de Vidyut pueden integrarse en pipelines de tokenización de dativos/ablativos/génitos en sánscrito o descartarse, comparando ambos casos.
- Prototipado de encoders con RoPE en el rango 100-150M: dado el tamaño (130,26M) y la licencia MIT, se puede reutilizar como base de mini encoders para lenguas de bajos recursos o como referencia contra modelos de tamaño similar.

## Benchmarks y rendimiento

Resultados publicados en la model card (seed única, salvo donde se indique):

| Benchmark | prabhasa-b_s | Referencia / comparación |
|---|---|---|
| BLiMP-PLL | 73,06 | no disponible (seed única) |
| Text-Avg | 55,99 | baseline ~54 |
| BLiMP-supplement | 67,46 | +2,46 sobre referencia |
| entity-tracking | 33,26 | +9,68 sobre referencia |
| Ablation F2 (enmascarado kāraka K−C) | +0,10 | no significativo |
| Ablation F3 (objetivo auxiliar kāraka, 5 semillas) | +0,76 | no significativo |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de libros.

## Requisitos de hardware

- VRAM estimada para inferencia: con 130,26M parámetros, en FP32 ~0,52 GB, en FP16/BF16 ~0,26 GB y en int8 ~0,13 GB, más overhead de código personalizado (ELC-PSALM con `trust_remote_code=True`).
- GPU recomendadas: el tamaño permite ejecución en GPU consumer (RTX 3090/4090, L4, T4) y también en A100/H100 sin necesidad de tensor parallelism.
- Cabe en consumer GPU: sí, en cualquier GPU con ≥1 GB de VRAM disponible, aunque la model card no detalla requisitos adicionales de VRAM ni de compilación para Vidyut.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio de 15,6 GB indica que los pesos se almacenan en mayor tamaño que el esperado por los 130,26M de parámetros, por lo que conviene revisar la configuración antes de producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| prabhasa-b_s | 130,26M | no disponible | MIT | Encoder BabyLM 2026 Strict, en+sa, fill-mask |
| Referencia BabyLM 2026 Strict | no disponible | no disponible | no disponible | Baseline ~54 Text-Avg según la model card |
| Modelos BABYLM 2024/2025 similares (<150M) | no disponible | no disponible | no disponible | No se han listado en la información disponible |

No se dispone de una comparativa cuantitativa con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Resultados reportados con una única semilla (BLiMP-PLL, Text-Avg, BLiMP-supplement, entity-tracking), por lo que la varianza no está cuantificada para esos números.
- Las ablaciones muestran que el enmascarado de kāraka (F2) y el objetivo auxiliar de kāraka (F3) no producen ganancias significativas en BLiMP; no conviene atribuir mejoras a los mecanismos pāṇinianos.
- Modelo pequeño (130,26M parámetros) entrenado sobre 100M de palabras: puede presentar alucinaciones en generación de texto si se usa fuera de su tarea de fill-mask.
- Solo cubre inglés y sánscrito; el conocimiento de dominio y la cobertura de registro son limitados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de terceros desde el repositorio; es necesario revisarlo antes de uso en producción.
- Longitud de contexto no documentada; no se garantiza una ventana amplia.
- Licencia MIT permite uso comercial sin restricciones, pero la model card no detalla el dataset de entrenamiento ni la provenance completa, por lo que se recomienda auditar la procedencia de los datos antes de desplegarlo en entornos con requisitos de compliance.
- Repositorio de 15,6 GB frente a 130,26M de parámetros: verificar configuración de cuantización y almacenamiento antes de integraciones.

## Enlaces

- Hugging Face: https://huggingface.co/qbz506/prabhasa-b_s
- Código y reproducibilidad: https://github.com/SharathSPhD/prabhasa-babylm
- Resumen en lenguaje llano (Prabhāsa-BabyLM): https://www.technektar.com/research/prabhasa-babylm/
- TechNektar: https://www.technektar.com/
- BabyLM 2026: no disponible un enlace directo en la información proporcionada.
