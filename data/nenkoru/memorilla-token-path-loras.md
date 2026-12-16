# nenkoru/memorilla-token-path-loras

## Resumen

`nenkoru/memorilla-token-path-loras` es un conjunto de adaptadores LoRA de investigación para el modelo base Qwen3-8B, desarrollados por el autor nenkoru. Su propósito no es el uso general, sino servir como componentes especializados dentro de un pipeline de memoria externa llamado Memorilla (del repositorio snap-stanford/memorilla), que representa cada hecho almacenado sobre un usuario como un bloque de 16 tokens de memoria. Los LoRA incluidos se dividen en dos roles: "raters" (puntuadores) que evalúan si un hecho almacenado es relevante para una consulta, y "readers" (lectores) que generan la respuesta a partir de los bloques seleccionados.

El repositorio contiene seis carpetas de adaptadores con distintos orígenes de entrenamiento y resultados experimentales documentados en un informe fechado el 24 de noviembre de 2026. Los tres adaptadores más recientes (block-rater-r27w, reader-kd27a y reader-kds8) son los recomendados para nuevas ejecuciones. Técnicamente son LoRA PEFT de rango 16 y alpha 32 aplicados a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de las 36 capas de Qwen3-8B, con pesos en fp32.

Es relevante ahora porque explora una línea de investigación activa: la destilación de capacidades de modelos de 27B hacia adaptadores de 8B para tareas específicas de gestión de memoria conversacional, con evaluación mediante jueces automáticos y conjuntos de datos públicos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer Qwen3-8B |
| Parametros totales | No disponible (adaptadores LoRA; modelo base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No especificados en la model card; los experimentos mencionan base 4-bit e int8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); los scripts originales usan archivos .pt |

## Arquitectura y entrenamiento

Los adaptadores son LoRA PEFT con rango 16 y alpha 32 aplicados a `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 36 capas del modelo base Qwen3-8B, con pesos en fp32. La matemática de inferencia es la estándar de LoRA: `y = W x + (x Aᵀ Bᵀ) · alpha/r`, aunque los scripts originales emplean un wrapper propio equivalente. Se incluye un script de conversión entre los archivos `.pt` originales y los safetensors PEFT.

El entrenamiento se realizó mediante destilación de conocimiento: los "raters" aprenden a puntuar pares hecho-consulta imitando las valoraciones de un modelo Qwen de 27B (25.096 pares en el caso de `block-rater-r27w`, con warm start desde un LoRA entrenado con el propio 8B). Los "readers" se destilaron a partir de respuestas generadas por el 8B leyendo los hechos como texto, y en el caso de `reader-kd27a` se añadieron 1.806 respuestas escritas por el modelo de 27B. `reader-grpo-pilot-step10` incorpora 10 pasos de GRPO sobre un piloto interrumpido en el paso 19 de unos 50. La model card indica que los experimentos, el entrenamiento y la propia card fueron realizados por un agente de IA (Claude, de Anthropic) bajo dirección del autor.

## Capacidades

- Puntuación de relevancia de hechos almacenados: los adaptadores "rater" responden Sí/No a la pregunta de si una respuesta típica sería incorrecta para el usuario dado un hecho concreto.
- Selección de bloques de memoria: ordenan y eligen entre bloques de 16 tokens de memoria generados por el core pv4 de Memorilla.
- Generación de respuestas condicionada a memoria: los adaptadores "reader" producen la respuesta a partir de los bloques seleccionados.
- Destilación de un modelo de 27B: los adaptadores r27w y kd27a aproximan el comportamiento de un Qwen de 27B en tareas de rating y lectura.
- Integración con PEFT: compatibles con el ecosistema estándar de adaptadores LoRA.
- No son modelos de propósito general: la model card advierte explícitamente que no hacen nada útil sobre Qwen3-8B sin los tokens de memoria de Memorilla.

## Casos de uso

- Sistemas de memoria personal a largo plazo: el adaptador "rater" puntúa qué hechos del usuario son relevantes para una consulta y el "reader" compone la respuesta usando esos bloques, permitiendo asistentes que recuerdan preferencias y datos del usuario entre sesiones.
- Investigación en destilación de modelos: los adaptadores r27w y kd27a sirven como caso de estudio reproducible de cómo transferir capacidades de un modelo de 27B a un adaptador de 8B con datos etiquetados por el profesor.
- Evaluación de pipelines de recuperación de memoria: el conjunto de benchmarks publicados en `nenkoru/memorilla-buried-clue` permite medir precisión de ranking (top-1, top-2, top-4) de mecanismos de selección de memoria.
- Prototipado de agentes conversacionales con memoria: combinando los adaptadores con el core pv4 de Memorilla se pueden construir agentes que almacenan hechos como 16 tokens y los recuperan en tiempo de inferencia.
- Reproducción de experimentos académicos: el repositorio de código incluye el informe `experiments/REPORT_2026-11-24_token_path.md` y scripts de conversión, lo que facilita replicar los resultados con semillas distintas (la model card señala que una segunda semilla obtuvo resultados peores, 0.46/0.35/0.17 frente a 0.56/0.43/0.26).
- Análisis de robustez de LoRA destilados: la comparación entre las seis carpetas (incluido el piloto GRPO no evaluado) permite estudiar el efecto del profesor, del número de pasos y del tipo de datos en el rendimiento final.

## Benchmarks y rendimiento

Resultados reportados en la model card (tasa de acierto en preguntas retenidas):

| Adaptador | Metrica | Resultado |
|---|---|---|
| block-rater-r27w | Clue top-1 de 8 / 16 / 48 | 0.56 / 0.43 / 0.26 |
| block-rater-r27w | Top-4 de 48 | 0.51 |
| reader-kd27a | Juez 27B: clue alone | 0.99 |
| reader-kd27a | Juez 27B: top-3 de 8 | 0.67 |
| reader-kd27a | Juez 27B: top-2 de 8 | 0.60 |
| reader-kd27a | Juez 27B: top-4 de 48 | 0.40 |
| reader-kd27a | Juez 27B: top-8 de 16 | 0.54 |
| reader-kds8 | Keyword acts (n=288): clue alone | 0.77 |
| reader-kds8 | Keyword acts: top-2 de 8 | 0.51 |
| reader-kds8 | Keyword acts: top-4 de 48 | 0.34 |
| reader-kds8 | Juez 27B: clue alone | 0.92 |
| block-rater | Clue top-1 de 48 | 0.09 |
| block-rater | Top-2 de 8 | 0.60 |
| block-rater | Acts top-1 de 8 / top-4 de 48 | 0.44 / 0.30 |
| reader | Acts con clue en primer bloque | 0.76–0.79 |
| reader | Acts con clue más abajo | 0.40–0.60 |
| reader-grpo-pilot-step10 | No evaluado | — |

Referencia comparativa de la model card: un selector perfecto daría aproximadamente 0.80 acts, y un juez de texto de 27B daría 0.68 / 0.53.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Qwen3-8B y de su cuantización. Los experimentos mencionan ejecución sobre base 4-bit e int8.
- GPU recomendadas: no especificadas en la model card.
- Compatibilidad con GPU de consumo: no confirmada; Qwen3-8B en 4-bit suele caber en GPU de 12-16 GB, pero la model card no lo verifica.
- Opciones de despliegue: PEFT sobre Qwen3-8B; los scripts originales usan un wrapper LoRA propio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de memoria para Qwen3-8B). La model card únicamente compara internamente entre sus propios adaptadores y frente a un juez de texto de 27B.

## Limitaciones y advertencias

- Los adaptadores no son funcionales sin los tokens de memoria de 16 dimensiones generados por el core pv4 de Memorilla; sobre Qwen3-8B plano no producen resultados útiles.
- Variabilidad entre semillas: la model card advierte que el resultado de `block-rater-r27w` es "en parte suerte", ya que una segunda semilla obtuvo 0.46/0.35/0.17 frente a 0.56/0.43/0.26.
- `reader-grpo-pilot-step10` no fue evaluado y podría estar dañado o no ser mejor que los demás.
- Los resultados se midieron con jueces automáticos (27B) y conjuntos de preguntas limitados (318 preguntas en el caso de block-rater-r27w), lo que limita la generalización.
- Los adaptadores fueron entrenados y la model card redactada por un agente de IA (Claude) bajo dirección del autor, lo que conviene tener en cuenta al evaluar la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser adaptadores de investigación sin garantías de rendimiento en producción, se recomienda validación propia antes de desplegar.
- No se especifican idiomas soportados ni longitud de contexto propia; ambos dependen del modelo base Qwen3-8B.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/nenkoru/memorilla-token-path-loras
- Write-up: https://blog.nenkoru.com/posts/memorilla-token-path/
- Código: https://github.com/nenkoru/memorilla-token-path
- Informe de experimentos: `experiments/REPORT_2026-11-24_token_path.md` (dentro del repositorio de código)
- Benchmark y tablas de resultados: https://huggingface.co/datasets/nenkoru/memorilla-buried-clue
- Memorilla (repositorio base): https://github.com/snap-stanford/memorilla
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
