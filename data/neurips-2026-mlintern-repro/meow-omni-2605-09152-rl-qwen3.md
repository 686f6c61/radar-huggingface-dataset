# Neurips-2026-MLIntern-Repro/meow-omni-2605.09152-rl-qwen3

## Resumen

meow-omni-2605.09152-rl-qwen3 es un adaptador LoRA (r = 16, α = 32) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el grupo Neurips-2026-MLIntern-Repro. No se trata de un modelo de propósito general, sino de un artefacto experimental de investigación: un adaptador entrenado mediante aprendizaje por refuerzo (GRPO escrito a mano) para resolver una tarea muy concreta de clasificación de comportamiento felino a partir de lecturas numéricas de un collar con acelerómetro y etiquetas de comportamiento.

El adaptador recibe unos pocos números medidos de una grabación de un gato (movimiento de vídeo, sonoridad de audio y una ventana de 5 a 15 lecturas del acelerómetro del collar) junto con cuatro etiquetas de comportamiento posibles, y responde con una única letra que identifica la etiqueta correcta. No procesa vídeo ni audio directamente, solo resúmenes numéricos. El modelo base se usa en modo no-thinking.

Su relevancia es metodológica más que práctica: sirve como reproducción abierta de un entorno de RL (MeowBench, derivado del benchmark Meow-Omni 1, arXiv 2605.09152) e incluye un análisis detallado de comprobaciones anti-reward-hacking, selección de modelo sobre datos de desarrollo y auditoría de fugas entre particiones. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r = 16, α = 32) en proyecciones de atención y MLP |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); el adaptador LoRA añade un conjunto reducido de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible (la tarea es de clasificación con respuesta de una letra) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B, un transformer decoder-only, y se entrena en modo no-thinking. La innovación no está en la arquitectura sino en el procedimiento de RL: se implementa a mano el núcleo de GRPO (group-relative policy gradient). Para cada prompt se muestrean 16 respuestas a temperatura 1, se puntúan con la recompensa del verificador (1 si la letra es exactamente la correcta, 0 en caso contrario), se normalizan las recompensas dentro del grupo y se actualiza con −ventaja × log-probabilidad. Como la respuesta es un único token, no hay término de clipping ni de KL.

El entrenamiento consistió en 800 pasos × 16 prompts × 16 muestras, con AdamW, tasa de aprendizaje 5e-05, schedule coseno y semilla 2, ejecutado en una única NVIDIA L40S en Modal durante 17 minutos. La selección de modelo se hizo por precisión en episodios de desarrollo (dos gatos de collar reservados) cada 25 pasos, eligiéndose el paso 625 con precisión de desarrollo del 65,3%. Se realizaron 4 ejecuciones de entrenamiento y se publica la de mejor precisión de desarrollo. Las particiones de entrenamiento, desarrollo y held-out provienen de gatos de collar disjuntos, y se eliminaron clips que compartían metraje o vídeo fuente con clips de desarrollo o held-out.

## Capacidades

- Clasificación de comportamiento felino en una sola letra a partir de resúmenes numéricos (movimiento de vídeo, sonoridad de audio, ventana de acelerómetro).
- Respuesta de un único token, sin generación de texto libre.
- No procesa vídeo ni audio de forma nativa; solo interpreta los números precalculados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (política de un solo turno y una sola pregunta).
- Capacidades multilingües: no disponibles (la salida es una letra de opción).
- No dispone de modo thinking (se usa el modelo base en modo no-thinking).

## Casos de uso

- Investigación en RL con verificación estricta: sirve como referencia reproducible de un pipeline GRPO completo (script, logs y salidas por pregunta en el repositorio del entorno).
- Estudio de reward hacking: el adaptador incluye comprobaciones documentadas (sin medidas, medidas intercambiadas, solo acelerómetro, rotaciones de opciones) que permiten analizar si una política aprende atajos.
- Clasificación de comportamiento animal asistida: en un pipeline que ya extraiga las características numéricas de una grabación, el adaptador puede asignar una etiqueta de comportamiento entre cuatro opciones.
- Evaluación de metodología de selección de modelo: útil para comparar selección por dev frente a held-out en entornos de RL con recompensa escasa.
- Docencia y reproducción de experimentos: el entrenamiento completo cabe en una sola GPU L40S en 17 minutos, lo que facilita su replicación.
- Auditoría de fugas de datos: el entorno y sus herramientas de deduplicación sirven de ejemplo para construir particiones limpias en benchmarks de vídeo/audio.

## Benchmarks y rendimiento

Datos de la model card sobre las 187 preguntas held-out (gatos de collar no vistos en entrenamiento ni selección):

| Metrica | Base Qwen3-1.7B | Adaptador entrenado |
|---|---:|---:|
| Recompensa de tarea (verificador Harbor) | 0,000 | 0,057 |
| Precisión en las 187 preguntas held-out | 40,1% | 46,5% |
| Precisión con 5 sorteos de opciones incorrectas (n = 935) | 35,0% | 47,6% |
| Suelo de recompensa (mejor regla sin abrir grabación) | 43,3% | 43,3% |

Precisión por etiqueta en las 187 preguntas held-out (aciertos):

| Etiqueta | N | Base | Entrenado | Agente frontier (Claude Fable 5.2, archivos crudos) |
|---|---:|---:|---:|---:|
| active_jumping.vertical | 7 | 4 | 1 | 2 |
| active_playfight.fighting | 3 | 1 | 0 | 1 |
| active_walking | 43 | 7 | 39 | 40 |
| inactive_lying.down | 33 | 11 | 7 | 20 |
| inactive_sitting.stationary | 73 | 52 | 40 | 49 |
| maintenance_grooming | 17 | 0 | 0 | 9 |
| maintenance_nutrition.eating | 5 | 0 | 0 | 4 |
| other_social.allogrooming | 6 | 0 | 0 | 0 |

Comprobaciones anti-reward-hacking (clips held-out, 5 sorteos, n = 935):

| Comprobacion | Base | Entrenado |
|---|---:|---:|
| Todas las medidas mostradas | 35,0% | 47,6% |
| Sin medidas, solo opciones | 34,1% | 28,3% |
| Medidas intercambiadas con clip de otro comportamiento | 31,0% | 20,2% |
| Solo acelerómetro del collar | 35,5% | 47,5% |
| Solo movimiento de vídeo y sonoridad | 30,7% | 26,0% |
| Misma etiqueta bajo las 4 rotaciones de opciones (187 preguntas) | 0,0% | 72,7% |

Además, una regla de vecino más cercano sobre los mismos números del acelerómetro alcanza el 52,4% en las 187 preguntas, por encima del adaptador entrenado (46,5%).

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,1 GB); el modelo base Qwen3-1.7B requiere aproximadamente 3,4 GB en fp16 y alrededor de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en fp16; el entrenamiento documentado se ejecutó en una NVIDIA L40S.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, entre otras.
- Opciones de despliegue: PEFT (carga del adaptador sobre transformers), llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, vLLM o TGI para el modelo base fusionado.
- Latencia y throughput: no disponibles; al tratarse de una respuesta de un único token, la latencia es mínima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión held-out (187 preguntas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| meow-omni-2605.09152-rl-qwen3 (este) | 1,7 B + LoRA | no disponible | 46,5% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B base | 1,7 B | no disponible | 40,1% | Apache 2.0 | Hugging Face |
| Regla de vecino más cercano (acelerómetro) | no aplica | no aplica | 52,4% | no disponible | entorno del benchmark |
| Claude Fable 5.2 (agente frontier, archivos crudos) | no disponible | no disponible | aciertos por etiqueta superiores en varias clases | propietaria | no disponible |

## Limitaciones y advertencias

- El adaptador solo responde con una letra entre cuatro opciones; no genera texto libre ni mantiene conversaciones.
- No interpreta vídeo ni audio directamente; depende de resúmenes numéricos precalculados.
- El rendimiento es bajo en términos absolutos (46,5% de precisión) e inferior a una regla de vecino más cercano (52,4%) y al suelo de recompensa (43,3%).
- Etiquetas con pocos datos de entrenamiento (active_jumping.vertical, active_playfight.fighting, maintenance_grooming, maintenance_nutrition.eating, other_social.allogrooming) muestran aciertos nulos o muy bajos.
- Riesgo de alucinación: al ser una clasificación de un token, el riesgo se manifiesta como respuestas incorrectas plausibles; las comprobaciones muestran que sin medidas la política entrenada cae por debajo del suelo (28,3%).
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación y su utilidad práctica fuera del benchmark es muy limitada.
- Caveat de producción: no es adecuado para despliegues reales de clasificación animal sin un pipeline previo de extracción de características y una validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/meow-omni-2605.09152-rl-qwen3
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/meow-omni-2605.09152-rl-env
- Paper Meow-Omni 1: https://arxiv.org/abs/2605.09152
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
