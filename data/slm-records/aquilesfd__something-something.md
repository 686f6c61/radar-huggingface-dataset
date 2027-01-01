# SLM-Records/aquilesfd__something-something

## Resumen
something-something v1 es un modelo de lenguaje de 75,4 millones de parámetros desarrollado por aquilesfd y publicado bajo el espacio SLM-Records. Forma parte de una nueva familia de modelos de lenguaje pequeños (SLM) orientada a maximizar la eficiencia en datos: el autor lo entrenó con solo 75 millones de tokens, es decir, un token por parámetro y unas 20 veces por debajo de la relación óptima de Chinchilla, en una única GPU T4 durante 62 minutos (2,7e16 FLOPs).

El modelo destaca por su arquitectura con bloques recurrentes (looping): 7 capas de pesos que generan 13 capas efectivas de profundidad mediante un bloque de 3 capas ejecutado 3 veces, con un esquema de entrenamiento progresivo de 1 a 3 loops. Aproximadamente dos tercios de los parámetros residen en el embedding y la cabeza de salida sin atar.

Es relevante como experimento de eficiencia computacional y de datos en el régimen sub-100M, no como modelo listo para producción: el propio autor advierte de que rara vez produce frases coherentes. No hay información sobre licencia, idiomas soportados ni pipeline en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques recurrentes (7 capas de pesos, bloque de 3 capas ejecutado 3 veces, 13 capas efectivas) |
| Parametros totales | 75.394.106 (75,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento
La arquitectura parte de un transformer causal con 7 capas de pesos. Un bloque de 3 capas se ejecuta 3 veces en bucle, de modo que el modelo efectivo tiene 13 capas de profundidad. El entrenamiento comenzó con 1 loop, pasó a 2 loops al 25% de los pasos y a 3 loops al 60%, lo que según el autor permitió una adaptación suave. El embedding y la cabeza de salida no están atados, y concentran cerca de dos tercios de los parámetros totales.

El entrenamiento se realizó en una GPU T4 durante 62 minutos, con un presupuesto de cómputo de 2,7e16 FLOPs y 75M tokens de entrenamiento (1 token por parámetro, 20x por debajo de Chinchilla). No se detalla la composición del dataset más allá de dos gráficos de reparto por fuente y por dominio, ni se mencionan fases de RLHF o DPO. La tokenización mostrada en el ejemplo de inferencia usa el encoding `gpt2` de tiktoken.

## Capacidades
- Generación de texto autoregresiva mediante `SomethingSomethingForCausalLM` (código personalizado incluido en el repositorio).
- Inferencia con parámetros de muestreo estándar (`temperature`, `top_k`) según el ejemplo de la model card.
- Capacidad discursiva muy limitada: el autor indica que rara vez forma frases coherentes y da como ejemplo bucles degenerados al preguntar por la capital de Francia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (sin datos de idiomas en el Hub).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso
- Investigación sobre eficiencia en datos: el modelo sirve como punto de partida para reproducir el régimen de 1 token por parámetro y medir cómo afecta la relación datos/parámetros al rendimiento en escalas sub-100M.
- Experimentación con arquitecturas recurrentes (looping): permite estudiar el efecto de escalar la profundidad efectiva sin escalar el número de parámetros, cambiando el número de ejecuciones del bloque de 3 capas.
- Prototipado de pipelines de entrenamiento: al entrenarse en una T4 en 62 minutos, es viable usarlo como banco de pruebas rápido para configuraciones de datos, tokenizadores o recetas de LR antes de escalar.
- Docencia y formación: sirve para ilustrar conceptos de tokenización (`gpt2` vía tiktoken), generación autoregresiva y límites prácticos de la coherencia en modelos de 75M parámetros.
- Benchmarking comunitario en tablas comparativas sub-100M: encaja en evaluaciones tipo Open SLM Leaderboard (HellaSwag, ARC-Easy/Challenge, PIQA, ArithMark-3) junto a Pythia-70M, Archaea-74M o KeyLM-75M.
- Exploración de coste-eficiencia: su ratio de índice de inteligencia por 10^18 FLOPs (301) lo hace útil para analizar curvas de rendimiento frente a cómputo en el extremo de bajo presupuesto.

## Benchmarks y rendimiento
Resultados publicados en la model card (índices calculados por el autor):

| Metrica | something-something | KLM-1.6 | Sekai-1 | Supra2.5-Pro-Base | Mantis-50M-Base | KeyLM-75M | Archaea-74M | Pythia-70M |
|---|---|---|---|---|---|---|---|---|
| Parametros | 75,4M | 99,0M | 95,6M | 67,0M | 49,3M | 75,3M | 74,0M | 70,0M |
| Tokens de entrenamiento | 75M | ~198B | 58,5B | 100B | 8,9B | 18B | 1,23B | 300B |
| HellaSwag | 26,77 | 45,28 | 40,48 | 34,33 | 34,24 | 29,66 | 27,27 | 27,49 |
| ARC-Easy | 34,81 | 61,07 | 58,33 | 51,09 | 44,61 | 35,73 | 39,06 | 31,65 |
| ARC-Challenge | 23,04 | 33,53 | 28,50 | 26,02 | 26,37 | 23,98 | 22,70 | 23,63 |
| PIQA | 56,53 | 70,18 | 68,44 | 63,22 | 65,89 | 60,50 | 58,27 | 53,48 |
| ArithMark-3 | 35,70 | 55,90 | 41,00 | 38,10 | 35,30 | 30,10 | 35,50 | 27,00 |
| Intelligence Index | 8,20 | 33,95 | 26,28 | 18,71 | 18,36 | 10,44 | 10,00 | 4,26 |
| BETU Index | -8,68 | — | — | — | — | — | — | — |
| MESA Index | 9,50 | 38,50 | 33,99 | 24,56 | 23,42 | 13,84 | 12,77 | 6,38 |
| Intelligence Index por 10^18 FLOPs | 301 | 0,289 | 0,783 | 0,466 | 6,97 | 1,28 | 18,3 | 0,0338 |
| Intelligence Index por 1B tokens | 109 | 0,171 | 0,449 | 0,187 | 2,06 | 0,58 | 8,13 | 0,0142 |

BETU incluye además Tiny Theory of Mind = 31,15 para something-something (sin datos para el resto). En términos absolutos queda por detrás de modelos como KLM-1.6 o Sekai-1; sus ratios de eficiencia por FLOP y por token superan a los de esos modelos, aunque el autor atribuye buena parte de la ventaja a la alta eficiencia de modelos con presupuestos de entrenamiento muy bajos (Archaea-74M y Mantis-50M-Base también muestran ratios elevados).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 75,4M parámetros, la huella teórica en fp16 sería de unos 150 MB de pesos, sujeta a confirmación.
- GPU recomendadas: no especificadas; el único dato de entrenamiento es una GPU T4 (62 minutos).
- GPU de consumo: no confirmado que quepa en tarjetas de consumo, aunque por tamaño (repo de 0,6 GB) es previsible que sí; no hay datos de pruebas.
- Opciones de despliegue: el ejemplo de la model card usa `SomethingSomethingForCausalLM` con código personalizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Observaciones |
|---|---|---|---|---|---|
| something-something | 75,4M | no disponible | 75M | no disponible | Arquitectura con looping, entrenado en 62 min en T4 |
| KLM-1.6 | 99,0M | no disponible | ~198B | no disponible | Mejor Intelligence Index del grupo (33,95) |
| Pythia-70M | 70,0M | no disponible | 300B | no disponible en esta ficha | Referencia de EleutherAI; Intelligence Index 4,26 |
| Archaea-74M | 74,0M | no disponible | 1,23B | no disponible | Ratio de eficiencia por tokens más alto del grupo |

La model card también compara con Sekai-1 (95,6M, 58,5B tokens), Supra2.5-Pro-Base (67,0M, 100B tokens), Mantis-50M-Base (49,3M, 8,9B tokens) y KeyLM-75M (75,3M, 18B tokens).

## Limitaciones y advertencias
- Coherencia textual muy limitada: el autor confirma que el modelo suele no formar frases coherentes y puede entrar en bucles de repetición.
- Entrenado con solo 75M tokens, órdenes de magnitud por debajo de la relación de Chinchilla (20x); no es apto para tareas de razonamiento, matemáticas o código en producción.
- Riesgo de alucinación muy alto y sistemático por el escaso corpus de entrenamiento y el tamaño de 75,4M parámetros.
- Idiomas soportados sin datos en el Hub; el ejemplo usa el tokenizador `gpt2` de tiktoken, que cubre principalmente inglés.
- Licencia ausente en el Hub: no hay autorización explícita de uso comercial; debe tratarse como uso restringido a investigación hasta que el autor la publique.
- Requiere `custom_code` para cargar el modelo, lo que implica ejecutar código del repositorio del autor (revisar antes de usar).
- Pipeline, contexto máximo y cuantizaciones no documentados; la integración con servidores de inferencia estándar no está verificada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/aquilesfd__something-something
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
