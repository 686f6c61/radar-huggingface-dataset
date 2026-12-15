# raylao/gemma4-santa-synthetic-rsi

## Resumen

`raylao/gemma4-santa-synthetic-rsi` es un ajuste fino (fine-tune) del modelo base `google/gemma-4-26B-A4B-it`, publicado por el usuario raylao en Hugging Face. El modelo está orientado a la competición "White Circle Halo Competition" y se ha entrenado exclusivamente con puzles sintéticos generados mediante un pipeline de rejection sampling con verificación automática, sin incluir puzles reales de la competición ni datos de práctica de Santa.

El ajuste se realizó en múltiples etapas encadenadas de LoRA sobre el modelo fusionado en cada paso, combinando SFT de trayectorias, rejection sampling con verificador, SFT ponderado por preferencias (no DPO) y un "soup" de checkpoints (promedio de pesos entre las etapas 7 y 8). El checkpoint adoptado es el de la etapa 10, que alcanzó una tasa de resolución greedy de 117/384 en el conjunto held-out (semillas 42/43/44), frente a 6/384 del modelo base.

Es relevante porque documenta de forma detallada un procedimiento de auto-mejora iterativa (RSI, recursive self-improvement) sobre un modelo MoE de 26B parámetros totales con 4B activos, con métricas por etapa y decisiones explícitas de adopción o descarte de candidatos, lo que lo convierte en un caso de estudio reproducible de entrenamiento por rechazo y preferencias sobre datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada de google/gemma-4-26B-A4B-it; detalles internos no disponibles) |
| Parametros totales | 26B (segun el identificador del modelo base; no verificado en este repo) |
| Parametros activos | 4B (segun el identificador del modelo base; no verificado en este repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos según el identificador del modelo. No se proporcionan en la información disponible detalles sobre número de capas, dimensión de atención, mecanismos de atención o innovaciones específicas del base.

El entrenamiento descrito en la model card sigue un pipeline iterativo de auto-mejora con datos sintéticos:

- **Etapa 1**: LoRA EP2 con SFT de trayectorias (120 pasos, semilla 42).
- **Etapa 2**: rejection sampling con verificador sobre prompts sintéticos nuevos y LoRA de 24 pasos sobre el modelo fusionado de la etapa 1.
- **Etapa 3**: LoRA de 24 pasos sobre el modelo fusionado de la etapa 2.
- **Etapa 7**: rama desde la etapa 3 fusionada con SFT ponderado por preferencias (no DPO): trayectorias resueltas por el verificador ponderadas x4 cuando existe un "near-miss" del mismo prompt, x2 en caso contrario, más replay de oro duro; las trayectorias near-miss rechazadas se excluyen.
- **Etapa 8**: repetición del SFT ponderado por preferencias sobre candidatos nuevos con identidades disjuntas, muestreados desde la etapa 7 fusionada.
- **Soup78**: promedio equitativo de las etapas 7 y 8 fusionadas (99/384).
- **Moonshot comprimido**: rama desde soup78 con muestreo estratificado por magnitud objetivo y SFT ponderado por eficiencia de pasos.
- **Etapa 9**: rama desde el moonshot fusionado con SFT de preferencias estratificado centrado en completitud: trayectorias elegidas de como máximo 8 pasos, pesos de magnitud pequeño x1 / medio x2 / grande x3, factor de paso x2 para como máximo 7 pasos o x1 para 8 pasos, con tope de 6 repeticiones.
- **Etapa 10**: repetición exacta de la receta de la etapa 9 desde la etapa 9 fusionada sobre prompts nuevos con identidades disjuntas. Checkpoint adoptado.

Candidatos descartados: etapa 4 (prefix-curriculum, 82/384), etapa 5 (hard-completion, 86/384), soup345 (89/384, empate), etapa 6 (solver-canonical, 71/384) y soup-moonshot (96/384; rechazado por demasiados pasos: 188 frente a 174 del moonshot, y 41 válidos-pero-incompletos frente a 54).

## Capacidades

- Generación de texto y razonamiento orientado a la resolución de puzles sintéticos de tipo "Santa" (programas de registro).
- Resolución de tareas en formato de programa de registro, con trayectorias de hasta 8 pasos en el entrenamiento de la etapa 9/10.
- Capacidad de seguir instrucciones del modelo base `gemma-4-26B-A4B-it` (heredada; no se documentan capacidades específicas adicionales en este repo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, implícitamente, mediante trayectorias de resolución de hasta 8 pasos entrenadas con SFT de preferencias.
- Capacidades multilingües: no disponible.
- Modo thinking / visión / audio: no disponible.

## Casos de uso

- **Investigación en auto-mejora recursiva (RSI)**: el modelo sirve como caso reproducible de un pipeline de rejection sampling con verificador y SFT ponderado por preferencias sobre datos sintéticos, con métricas por etapa (6/384 base → 117/384 etapa 10) que permiten estudiar qué recetas mejoran la tasa de resolución y cuáles la degradan.
- **Generación de trayectorias de resolución de puzles**: el modelo puede generar trayectorias de hasta 8 pasos para puzles sintéticos de tipo Santa, útil como generador de datos de entrenamiento o como baseline en competiciones de razonamiento estructurado.
- **Evaluación de pipelines de verificación**: dado que el entrenamiento usa un verificador que resuelve trayectorias, el modelo puede integrarse en bucles de evaluación donde se mida la tasa de resolución greedy sobre conjuntos held-out con múltiples semillas (42/43/44), tal como se documenta en la model card.
- **Estudio de estrategias de checkpoint averaging**: el "soup" de las etapas 7 y 8 (99/384) frente a los checkpoints individuales (95/384 y 98/384) permite analizar el efecto del promedio de pesos en modelos MoE ajustados con LoRA.
- **Análisis de compromiso entre pasos y completitud**: el modelo entrenado con SFT centrado en completitud (etapa 9/10) es adecuado para estudiar el equilibrio entre número de pasos y tasa de resolución válida, con métricas explícitas de "demasiados pasos" y "válidos pero incompletos".
- **Base para ajustes posteriores en dominios estructurados**: al estar ajustado sobre `gemma-4-26B-A4B-it` con licencia Apache 2.0, puede servir como punto de partida para fine-tunes adicionales en tareas de razonamiento simbólico o programación de registros.

## Benchmarks y rendimiento

Tasa de resolución greedy en held-out (128 filas por semilla, semillas 42/43/44, total 384):

| Etapa / checkpoint | Resueltos / 384 | Notas |
|---|---|---|
| Base (google/gemma-4-26B-A4B-it) | 6/384 | Punto de partida |
| Etapa 1 | 60/384 | LoRA EP2 SFT trayectorias |
| Etapa 2 | 72/384 | Rejection sampling + LoRA |
| Etapa 3 | 89/384 | LoRA sobre etapa 2 fusionada |
| Etapa 4 | 82/384 | No adoptado |
| Etapa 5 | 86/384 | No adoptado |
| Etapa 6 | 71/384 | No adoptado |
| Etapa 7 | 95/384 | SFT ponderado por preferencias |
| Etapa 8 | 98/384 | Repetición sobre identidades disjuntas |
| soup78 | 99/384 | Promedio etapas 7 y 8 |
| Moonshot | 102/384 | Superado |
| Etapa 9 | 113/384 | 39/36/38 por semilla; superado |
| Etapa 10 | 117/384 | 37/34/46 por semilla; adoptado |
| soup-moonshot | 96/384 | Rechazado |

Tasa de coincidencia exacta (exact-match rate): 0. El objetivo de más de 120/384 del moonshot no se alcanzó.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El repo ocupa 361,3 GB en safetensors, pero la model card no documenta requisitos de memoria ni cuantizaciones.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no disponible; el tamaño del repo (361,3 GB) sugiere que la inferencia en precisión completa no cabe en GPU de consumo, pero no se confirma en la información.
- **Opciones de despliegue**: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raylao/gemma4-santa-synthetic-rsi | 26B totales / 4B activos (según base) | no disponible | 117/384 en held-out sintético propio | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (según identificador) | no disponible | 6/384 en el mismo held-out sintético | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks públicos ni de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo se ha entrenado exclusivamente con puzles sintéticos; no incluye puzles reales de la competición ni datos de práctica de Santa, por lo que su generalización a puzles reales no está validada.
- La tasa de coincidencia exacta es 0, lo que indica que las soluciones generadas no reproducen exactamente las trayectorias de referencia.
- El objetivo de más de 120/384 no se alcanzó; el checkpoint adoptado (etapa 10) queda en 117/384.
- Riesgo de alucinación en trayectorias de resolución: la model card reporta categorías de fallo como "demasiados pasos" (188 en soup-moonshot frente a 174 en moonshot) y "válidos pero incompletos" (41 frente a 54), lo que indica que el modelo puede producir trayectorias largas sin completar la tarea.
- El rendimiento varía por semilla (etapa 10: 37/34/46), lo que sugiere sensibilidad al muestreo.
- La licencia es Apache 2.0, pero el modelo base `google/gemma-4-26B-A4B-it` puede tener sus propias restricciones de uso que no se detallan en esta ficha; conviene verificar la licencia del base antes de uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- El tamaño del repo (361,3 GB) es elevado para un modelo de 26B parámetros, lo que puede indicar múltiples checkpoints o pesos en precisión alta; no se detalla la composición del repo.

## Enlaces

- Hugging Face: https://huggingface.co/raylao/gemma4-santa-synthetic-rsi
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
