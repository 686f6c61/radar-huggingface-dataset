# oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1

## Resumen

Ouro-1.4B-VarLoop5Plus-STARS-v1 es un conjunto de adaptadores LoRA de rango 32 publicados por oneiron-dev sobre el modelo base ByteDance/Ouro-1.4B, un transformer recurrente en profundidad (looped transformer) de 1.4B parámetros con 24 capas compartidas. El problema que resuelve es concreto: el modelo original está entrenado para 4 iteraciones recurrentes, y ejecutarlo con 5, 6 u 8 loops sin adaptación provoca deriva de los estados ocultos y degrada tareas de recuperación en contexto largo y matemáticas de primaria.

El release incluye dos adaptadores Apache-2.0 entrenados con las técnicas STARS, Wait-CS y Prefix-DMO sobre T = 3..8. El adaptador principal alcanza un 86.42% de precisión combinada en T = 5, 6, 8 frente al 35.34% del OuroSTARSModel sin modificar, y mantiene un 70.83% en GSM8K-48 sin degradación entre T = 5 y T = 8. El adaptador opcional t5plus_bitexact se activa solo en T >= 5 y reproduce bit a bit el baseline original en T <= 4.

Es relevante ahora porque demuestra que el escalado en tiempo de inferencia mediante profundidad recurrente (test-time scaling por más loops) es viable en modelos pequeños cuando se estabiliza el estado recurrente con adaptadores de bajo rango, en lugar de reentrenar el backbone completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped transformer) con 24 capas compartidas; adaptadores LoRA de rango 32 |
| Parámetros totales | 1.4B en el modelo base (el adaptador LoRA no especifica su recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors; el tamaño del repo es de 0.1 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter.safetensors y t5plus_bitexact/adapter.safetensors) |

## Arquitectura y entrenamiento

El modelo base ByteDance/Ouro-1.4B es un transformer recurrente en profundidad: 24 capas compartidas que se aplican repetidamente un número variable de veces (loops, T). El modelo original fue entrenado para 4 loops, por lo que ejecutarlo con más iteraciones lleva los estados ocultos fuera de la distribución vista durante el entrenamiento. Los adaptadores de este release son LoRA de rango 32 que se insertan sobre el backbone congelado y se entrenaron en tres fases iterativas descritas por el autor.

La primera ronda aplicó únicamente STARS (self-stabilizing recurrent rollouts) sobre T = 3..8, alcanzando un 70.37% combinado pero con degradación en GSM8K-48 de T = 5 (54.17%) a T = 8 (31.25%). La segunda ronda añadió Wait-CS (alineación coseno del estado entre pasadas profundas) y Prefix-DMO (supervisión de prefijos monótona en profundidad), elevando la precisión combinada a 86.42% y eliminando la caída en GSM8K (70.83% constante en T = 5, 6 y 8). La tercera ronda, no publicada, probó un retrofit de hiperconexiones estáticas de 2 streams sobre el backbone congelado y degradó la precisión a 39.51%, por lo que se descartó.

## Capacidades

- Generación de texto autoregresiva en modo base (pipeline text-generation).
- Razonamiento multi-salto sintético: cadenas de entidades disjuntas (MultiHop-120), con hasta 100% de precisión en T = 6 y T = 8 con el adaptador principal.
- Recuperación en contexto largo: registros clave-valor sintéticos (LongCtx-48), con 68.75% estable en todos los loops con el adaptador principal.
- Matemáticas de primaria: problemas de GSM8K, con 70.83% en T = 5, 6 y 8.
- Escalado en tiempo de inferencia por profundidad recurrente: el usuario puede elegir T entre 1 y 8; el adaptador t5plus_bitexact garantiza comportamiento idéntico al baseline en T <= 4.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en escalado en tiempo de inferencia: usar el modelo para estudiar cómo la profundidad recurrente afecta a la precisión en tareas de razonamiento, ejecutando el mismo prompt con T = 4, 5, 6 y 8 y comparando con el adaptador principal.
- Recuperación de información en registros clave-valor: procesar logs estructurados y recuperar valores concretos aprovechando el adaptador principal, que mantiene 68.75% en LongCtx-48 sin degradación al aumentar los loops.
- Razonamiento multi-salto sobre grafos de entidades: cadenas de relaciones entre entidades disjuntas con hasta un 100% de precisión a partir de T = 6, útil para prototipos de QA sobre bases de conocimiento.
- Evaluación de técnicas de estabilización recurrente: reproducir los experimentos STARS, Wait-CS y Prefix-DMO con el script inference_ouro_varloop5plus.py y el COOKBOOK.md incluidos en el repo.
- Resolución de problemas aritméticos de nivel escolar: el adaptador principal sostiene un 70.83% en GSM8K-48 en todo el rango T = 5..8, adecuado para prototipos de tutoría o verificación de soluciones.
- Despliegue con requisitos de compatibilidad estricta: usar t5plus_bitexact cuando se necesita que T <= 4 se comporte bit a bit igual que el modelo original y solo se active el LoRA a partir de T = 5.
- Experimentos de ablación sobre profundidad: comparar el efecto de T = 4 frente a T = 8 en una misma carga de trabajo para medir el coste/beneficio del escalado en inferencia en GPUs modestas.

## Benchmarks y rendimiento

Evaluación greedy determinista en una única pasada sobre 216 ítems no vistos: 120 cadenas multi-salto sintéticas (MultiHop-120), 48 logs clave-valor sintéticos (LongCtx-48) y los primeros 48 problemas de GSM8K test.jsonl (SHA-256 3730d312f6e3). Todo ejecutado con un runtime local fijo de profundidad en PyTorch puro (OuroSTARSModel, sin early_exit_gate).

| Variante | Loops activos | Combinado T=5,6,8 | MultiHop-120 | LongCtx-48 | GSM8K-48 | Bit-exact en T<=4 |
|---|---:|---:|---:|---:|---:|---|
| Ouro-1.4B sin modificar | ninguno | 35.34% | — | — | 38.89% | baseline |
| Ronda 1 STARS LoRA | 1..8 | 70.37% | — | — | 43.06% | no |
| Ronda 2 STARS LoRA limpio | 1..8 | 84.72% | — | — | — | no |
| Ronda 2 STARS + Wait-CS + Prefix-DMO (principal) | 1..8 | 86.42% | 99.72% | 68.75% | 70.83% | no |
| Ronda 2 Loop-Gated Wait-CS (t5plus_bitexact) | 5..8 | 74.23% | — | — | — | sí |
| Ronda 3 retrofit 2-stream (no publicado) | 1..8 | 39.51% | 17.78% | 65.28% | 68.06% | no |

Precisión por profundidad de loop (T = 4, 5, 6, 8):

| Variante | Tarea | T=4 | T=5 | T=6 | T=8 |
|---|---|---:|---:|---:|---:|
| Ouro-1.4B sin modificar | MultiHop-120 | 21.67% | 30.00% | 29.17% | 26.67% |
| Principal STARS + Wait-CS + Prefix-DMO | MultiHop-120 | 97.50% | 99.17% | 100.00% | 100.00% |
| Loop-Gated t5plus_bitexact | MultiHop-120 | 21.67% | 65.00% | 90.83% | 95.83% |
| Ouro-1.4B sin modificar | LongCtx-48 | 56.25% | 56.25% | 47.92% | 41.67% |
| Principal STARS + Wait-CS + Prefix-DMO | LongCtx-48 | 68.75% | 68.75% | 68.75% | 68.75% |
| Loop-Gated t5plus_bitexact | LongCtx-48 | 56.25% | 70.83% | 70.83% | 64.58% |
| Ouro-1.4B sin modificar | GSM8K-48 | 43.75% | 31.25% | 41.67% | 43.75% |
| Principal STARS + Wait-CS + Prefix-DMO | GSM8K-48 | 75.00% | 70.83% | 70.83% | 70.83% |
| Loop-Gated t5plus_bitexact | GSM8K-48 | 43.75% | 58.33% | 52.08% | 56.25% |

Significación estadística (McNemar exacto emparejado, adaptador principal frente al baseline en GSM8K-48): p = 0.000311 en T = 5 (31.25% vs 70.83%), p = 0.004344 en T = 6 (41.67% vs 70.83%) y p = 0.004425 en T = 8 (43.75% vs 70.83%). Frente a la ronda 1 en T = 8, la ganancia es de +39.58% (p = 0.000021).

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El autor indica que la inferencia a 5–8 loops se ejecuta en una única GPU; con un modelo de 1.4B parámetros, la huella razonable cabe por debajo de 8 GB en fp16/BF16, aunque el release no publica cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada. El autor solo indica "una única GPU" sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada de forma explícita; por el tamaño del backbone (1.4B) y el del repo (0.1 GB solo para los adaptadores), es previsible que quepa en GPU de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: transformers (librería declarada) y endpoints_compatible (tag del repo). El runtime de evaluación del autor es un script propio en PyTorch puro (inference_ouro_varloop5plus.py) con profundidad fija. El autor advierte de que su runtime omite early_exit_gate y no es el camino early-exit oficial de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables evaluados con el mismo protocolo en la información disponible. Como referencia directa se puede usar el propio modelo base:

| Modelo | Parámetros | Contexto | Combinado T=5,6,8 | GSM8K-48 (T=5,6,8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ouro-1.4B (base) | 1.4B | no disponible | 35.34% | 38.89% | Apache-2.0 | ByteDance/Ouro-1.4B |
| Ouro-1.4B-VarLoop5Plus-STARS-v1 (principal) | 1.4B + LoRA rango 32 | no disponible | 86.42% | 70.83% | Apache-2.0 | oneiron-dev |
| Ouro-1.4B-VarLoop5Plus-STARS-v1 (t5plus_bitexact) | 1.4B + LoRA rango 32 | no disponible | 74.23% | — | Apache-2.0 | oneiron-dev |

No se dispone de comparativas con otros modelos de 1.4B (p. ej. Qwen, SmolLM, Gemma) en las métricas del autor, que son sintéticas (MultiHop-120, LongCtx-48) o parciales (48 ítems de GSM8K).

## Limitaciones y advertencias

- La evaluación se realizó con una única pasada greedy y sin repeticiones sobre 216 ítems totales, 48 de ellos en GSM8K; el tamaño de muestra limita la generalización de las cifras.
- Las métricas de MultiHop-120 y LongCtx-48 provienen de conjuntos sintéticos producidos por el propio autor, no de benchmarks públicos estandarizados.
- El runtime utilizado (OuroSTARSModel en PyTorch puro) omite early_exit_gate y no es el camino oficial early-exit de Hugging Face; los resultados pueden no reproducirse con la implementación oficial de transformers.
- El adaptador principal no es bit-exacto en T <= 4: altera el comportamiento en todas las profundidades. Si se requiere equivalencia exacta con el baseline en T <= 4, hay que usar t5plus_bitexact, a costa de menor precisión en T = 5, 6, 8 (74.23% combinado frente a 86.42%).
- No se ha publicado el recuento exacto de parámetros de los adaptadores LoRA ni sus requisitos de memoria.
- Licencia Apache-2.0 tanto del backbone como de los adaptadores, sin restricciones comerciales conocidas, pero se recomienda revisar la model card del modelo base ByteDance/Ouro-1.4B (revisión 574fa66cb8bf5abdc979642d01cf2b79b16bfab1) por si existen términos adicionales.
- No hay información sobre sesgos, robustez fuera de los conjuntos sintéticos ni comportamiento en idiomas distintos del inglés.
- El release tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el 2026-12-20; es un artefacto reciente y poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-VarLoop5Plus-STARS-v1
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Registro completo de las tres rondas de evaluación: HELD-OUT-RUNS.md (en el repositorio del modelo)
- Guía práctica de inferencia: COOKBOOK.md (en el repositorio del modelo)
- Script de inferencia: inference_ouro_varloop5plus.py (en el repositorio del modelo)
