# yunjae-won/CRISP-Qwen3-4B-G-OPD

## Resumen

CRISP-Qwen3-4B-G-OPD es un ajuste fino del modelo Qwen3-4B de Qwen, publicado por el usuario yunjae-won en Hugging Face el 22 de diciembre de 2026. Se trata de un modelo de generación de texto especializado en razonamiento matemático, obtenido mediante destilación en política (on-policy distillation) con la variante G-OPD (generalized on-policy distillation). El objetivo del ajuste es incrementar la precisión en problemas de competición matemática (AMC, AIME, HMMT) usando como profesores de recompensa a Qwen3-14B y Qwen3-4B.

El modelo parte de Qwen3-4B, con 4.022.468.096 parámetros según los metadatos del Hub, y mantiene la arquitectura Transformer de su base. El entrenamiento emplea la pérdida G-OPD formulada en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won et al., 2026), donde la recompensa es la diferencia de log-probabilidades por token entre Qwen3-14B y Qwen3-4B, regularizada con una penalización KL inversa hacia la política inicial del estudiante.

Su relevancia actual radica en que demuestra un método de destilación contrastiva que aprovecha un "peor profesor" (el propio Qwen3-4B base) para guiar el aprendizaje, alcanzando una Accuracy@12 media del 26,06% en el checkpoint `step-50`, que es el que apunta la rama `main`. Los datos de idiomas y licencia no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino directo (finetune) de Qwen/Qwen3-4B, por lo que conserva la arquitectura Transformer del modelo base con 4.022.468.096 parámetros. No se dispone de detalles adicionales sobre número de capas, dimensiones o mecanismos de atención en la información proporcionada.

El entrenamiento utiliza la pérdida generalizada de destilación en política (G-OPD) descrita por Yang et al. (2026) y formulada por Won et al. (2026). La recompensa se define como la diferencia de log-probabilidades por token entre dos políticas: Qwen3-14B (numerador) y Qwen3-4B (denominador). Ambas políticas emplean el prompt matemático estándar. Se aplica una penalización KL inversa con coeficiente β = 5 para regularizar al estudiante hacia su política inicial. El entrenamiento se realizó durante 100 pasos sobre el split de OpenThoughts math (`yunjae-won/openthoughts_math_30k_opsd_split`). Los checkpoints se publican cada 10 pasos (`step-10` a `step-100`), y la rama `main` apunta a `step-50`, con una Accuracy@12 media del 26,06%.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Resolución de problemas matemáticos de competición (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).
- Destilación de razonamiento mediante diferencias de log-probabilidades entre políticas (método G-OPD).
- Evaluación con modo de razonamiento desactivado (thinking desactivado) y 12 muestras por problema a temperatura 1,0 y top-p 1,0, hasta 16.384 tokens nuevos.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento matemático: medir la Accuracy@12 del modelo en conjuntos como AIME o HMMT para comparar estrategias de destilación en política frente a ajuste supervisado clásico.
- Investigación en destilación contrastiva: usar los checkpoints intermedios (`step-10` a `step-100`) para estudiar la evolución de la precisión a lo largo del entrenamiento G-OPD.
- Generación de soluciones paso a paso para problemas de matemáticas de nivel preuniversitario y de competición, con modo thinking desactivado para respuestas más directas.
- Reproducción de experimentos del artículo Won et al. (2026): el split de datos y la configuración (β = 5, 100 pasos) están documentados, lo que facilita replicar resultados.
- Como estudiante base en pipelines de destilación con profesores más grandes: el propio modelo se entrenó destilando desde Qwen3-14B, por lo que puede servir de punto de partida para experimentos similares.
- Integración en servicios de inferencia compatibles con TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructura estándar de Hugging Face.
- Benchmarking de métodos de entrenamiento: comparar la pérdida G-OPD con otras pérdidas de destilación sobre el mismo modelo base y dataset.

## Benchmarks y rendimiento

La model card reporta una única métrica agregada:

| Métrica | Valor | Configuración |
|---|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 26,06% | Checkpoint `step-50`, thinking desactivado, 12 muestras, temperatura 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos |

No se publican resultados desglosados por benchmark ni comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.022.468.096 parámetros, una estimación habitual en precisión completa (fp32) rondaría los 16 GB, en bf16/fp16 unos 8 GB y en cuantizaciones de 4 bits alrededor de 2-3 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por tamaño (4B) cabría en GPUs consumer con suficiente VRAM, pero no se confirma en la información disponible.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles según los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita más allá de los tags.
- Latencia y throughput: no disponible.

Nota: el repositorio ocupa 80,5 GB, lo que refleja la inclusión de múltiples checkpoints (`step-10` a `step-100`) en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-G-OPD | 4.022.468.096 | no disponible | Accuracy@12 media 26,06% (step-50) | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4B (aprox.) | no disponible | no disponible en la información | no disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14B (aprox.) | no disponible | no disponible en la información | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene verificar la licencia del modelo base Qwen/Qwen3-4B antes de desplegarlo en producción.
- Idiomas soportados no disponibles: el ajuste se centró en matemáticas y prompts en inglés (prompt matemático estándar), por lo que el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual; el ajuste está orientado a matemáticas y puede degradar capacidades generales del modelo base.
- El rendimiento reportado (26,06% Accuracy@12) es una media agregada de cinco benchmarks y no se desglosa, lo que impide evaluar el comportamiento por tarea.
- La evaluación se realizó con thinking desactivado; el comportamiento con el modo de razonamiento activado no está documentado.
- No se especifica la longitud de contexto efectiva del modelo ajustado.
- El tamaño del repositorio (80,5 GB) puede dificultar la descarga completa; conviene seleccionar checkpoints concretos.
- No se han publicado datos sobre sesgos, robustez ante prompts adversariales ni comportamiento fuera del dominio matemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-G-OPD
- Checkpoint `step-50`: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-G-OPD/tree/step-50
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo principal (Won et al., 2026, ICLR 2027): https://arxiv.org/abs/2612.15491
- Artículo de la pérdida G-OPD (Yang et al., 2026): https://arxiv.org/abs/2602.12125
