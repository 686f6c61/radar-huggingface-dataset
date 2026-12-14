# WUrbane/biofacts-520m

## Resumen

`WUrbane/biofacts-520m` es un repositorio que agrupa cuatro modelos de lenguaje de 520 millones de parámetros afinados sobre el conjunto de datos BioFacts, un corpus de datos biomédicos. Lo desarrolla el usuario WUrbane y cada subcarpeta del repositorio corresponde a un modelo completo con su propia model card y un fichero `EXPORT.json` que documenta hiperparámetros, hashes y modelo base.

El objetivo del proyecto parece ser un estudio sistemático del efecto del optimizador durante el preentrenamiento (AdamW frente a Muon) y durante el ajuste fino (AdamW frente a Muon), combinando ambos ejes en cuatro variantes con tasas de aprendizaje ajustadas para cada caso. Todos los modelos se entrenaron en GPUs A100 con precisión de matmul tf32, durante 682 pasos de fine-tuning y con una semilla fija (20261022).

Es relevante como ejemplo reproducible de experimentación controlada en modelos pequeños: el repositorio expone explícitamente la matriz de hiperparámetros y permite comparar directamente el impacto de AdamW y Muon en un mismo corpus y presupuesto de cómputo. La información pública disponible es escasa: no se publican resultados de benchmarks, idiomas, licencia ni pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (deducida de `AutoModelForCausalLM`; detalles no disponibles) |
| Parámetros totales | 520 millones (según el nombre del repositorio; no confirmado en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 12,8 GB (cuatro subcarpetas de modelo) |
| Variantes | 4 subcarpetas: `rrbf-520m-A-adamw-lr1e-4-k1-o22`, `rrbf-520m-A-muon-lr1e-3-k1-o22`, `rrbf-520m-M-adamw-lr3e-5-k1-o22`, `rrbf-520m-M-muon-lr3e-4-k1-o22` |
| Precisión de entrenamiento | tf32 (matmul) |
| Hardware de entrenamiento | A100 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la clase `AutoModelForCausalLM` de transformers, lo que implica un modelo de lenguaje causal autorregresivo. El nombre `520m` sugiere 520 millones de parámetros, aunque no se detalla la configuración de capas, dimensiones ni cabezas de atención.

El entrenamiento se organiza en dos etapas. En la primera, cada modelo base se preentrena con un optimizador concreto (`OptimizerStudy/adamw_*` u `OptimizerStudy/muon_*`). En la segunda, cada base se afina sobre BioFacts con AdamW o Muon, generando las cuatro combinaciones:

| Subcarpeta | Base preentrenada con | Optimizador de fine-tuning | LR principal | Pasos | Semilla |
|---|---|---|---|---|---|
| `rrbf-520m-A-adamw-lr1e-4-k1-o22` | AdamW | AdamW | 1e-4 | 682 | 20261022 |
| `rrbf-520m-A-muon-lr1e-3-k1-o22` | AdamW | Muon | 1e-3 | 682 | 20261022 |
| `rrbf-520m-M-adamw-lr3e-5-k1-o22` | Muon | AdamW | 3e-5 | 682 | 20261022 |
| `rrbf-520m-M-muon-lr3e-4-k1-o22` | Muon | Muon | 3e-4 | 682 | 20261022 |

No se documentan el número de tokens de entrenamiento, la composición del dataset BioFacts, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autorregresiva mediante `AutoModelForCausalLM`.
- Ajuste específico sobre BioFacts, orientado presumiblemente a contenido biomédico o factual (la model card no detalla la naturaleza del corpus).
- Carga directa con `transformers` mediante el parámetro `subfolder`.
- Soporte de cuantización: no documentado explícitamente, aunque al estar en safetensors es compatible con herramientas estándar de cuantización (llama.cpp, bitsandbytes, GPTQ) siempre que la arquitectura sea compatible; no confirmado.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de optimizadores: los cuatro checkpoints permiten medir en igualdad de condiciones el efecto de AdamW y Muon en preentrenamiento y fine-tuning sobre un mismo corpus; útil para investigación en optimización de modelos pequeños.
- Fine-tuning posterior sobre dominios biomédicos: al estar ya ajustado sobre BioFacts, puede servir como punto de partida para tareas de extracción de entidades, clasificación o generación de resúmenes en texto biomédico, siempre que se valide su calidad empíricamente.
- Experimento de laboratorio con recursos moderados: 520 millones de parámetros caben en una única GPU consumer de gama alta en cuantización de 8 o 4 bits, lo que permite reproducir el flujo de carga y evaluación en local.
- Base para destilación o adaptación con LoRA: el tamaño reducido y el formato safetensors facilitan aplicar adaptadores de bajo rango para tareas específicas sin reentrenar el modelo completo.
- Estudio de sensibilidad a la tasa de aprendizaje: las cuatro variantes usan LR distintas (1e-4, 1e-3, 3e-5, 3e-4), lo que permite analizar la interacción entre optimizador y LR en un régimen controlado.
- Benchmark interno de pipelines de entrenamiento: el fichero `EXPORT.json` de cada subcarpeta documenta hiperparámetros y hashes, útil para auditar reproducibilidad en flujos MLOps.
- Docencia y formación: caso práctico para explicar diferencias entre optimizadores de primer orden y métodos tipo Muon en modelos de escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,1 GB solo para pesos (520 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas para entrenamiento: A100, según indica la model card (host class `a100`, matmul tf32).
- GPU para inferencia: cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), siempre que la arquitectura sea compatible con los kernels disponibles.
- Opciones de despliegue: `transformers` está confirmado. vLLM, llama.cpp, Ollama o TGI no están documentados; su viabilidad depende de la arquitectura concreta, que no se detalla.
- Latencia y throughput: no disponibles.
- Nota sobre el repositorio: el tamaño total es de 12,8 GB para cuatro modelos de 520 M, lo que sugiere pesos en precisión alta o múltiples ficheros por subcarpeta; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación se limita a características estructurales con alternativas de escala similar ampliamente conocidas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `WUrbane/biofacts-520m` | 520 M (según nombre) | No disponible | No disponible | Hugging Face (4 subcarpetas) |
| GPT-2 medium | 355 M | 1024 tokens | MIT | Hugging Face |
| GPT-2 large | 774 M | 1024 tokens | MIT | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estos modelos no está disponible porque no se han publicado benchmarks para `biofacts-520m`.

## Limitaciones y advertencias

- No se documenta la licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- No se publican idiomas soportados; el ajuste sobre BioFacts sugiere un sesgo hacia contenido biomédico en inglés, pero no está confirmado.
- No hay benchmarks ni evaluación de calidad, por lo que no se puede garantizar el rendimiento en tareas downstream.
- Al ser un modelo de 520 M ajustado sobre un corpus especializado, es esperable un riesgo elevado de alucinación fuera del dominio de BioFacts; no se ha medido.
- La longitud de contexto no está documentada; no debe asumirse más allá de lo que permita la arquitectura base, que tampoco se detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (12,8 GB) es desproporcionado para cuatro modelos de 520 M; conviene verificar el contenido antes de descargarlo completo.
- No se documenta si los modelos incluyen capas de seguridad, filtros de contenido o alineamiento; no deben usarse en aplicaciones sensibles sin evaluación previa.
- El proyecto parece orientado a investigación sobre optimizadores, no a uso en producción; la model card no incluye garantías de estabilidad ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/biofacts-520m
- Modelos base referenciados en la model card: `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` (no se proporcionan URLs directas en la información disponible)
