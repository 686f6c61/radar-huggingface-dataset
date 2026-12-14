# Twu31/TanyaoDojo

## Resumen

TanyaoDojo es un conjunto de checkpoints de un agente de mahjong riichi entrenado desde cero en JAX/Flax, publicado por el desarrollador Twu31 (usuario de GitHub twu3202). No es un modelo de lenguaje: es un stack completo de inteligencia artificial para mahjong que combina un entorno vectorizado, clonación de comportamiento y aprendizaje por refuerzo con auto-juego. El repositorio contiene los pesos resultantes de esa línea de entrenamiento, no un modelo generativo.

El problema que aborda es el de la toma de decisiones secuenciales con información imperfecta en una variante concreta del mahjong japonés. El autor mide el rendimiento con un protocolo duplicado 1v3: el aspirante ocupa las cuatro sillas sobre muros idénticos contra tres copias de Mortal v4, un baseline open source fuerte, con `seed_key=20260711`, semillas desde 10000 y puntos de colocación `[90, 45, 0, -135]`. La métrica `avg_pt` es la media de puntos de colocación relativa al baseline, donde 0 significa paridad.

La relevancia actual del repositorio es más metodológica que de rendimiento bruto: la model card documenta con detalle inusual un proceso de depuración de una línea de entrenamiento, incluyendo mediciones a 100k partidas, correcciones de conclusiones previas y un análisis de descomposición de la colocación que localiza el gap restante en las partidas que terminan antes de tiempo por quiebra de un jugador. El proyecto reconoce explícitamente que su modelo más fuerte ya no pertenece a esta línea de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en JAX/Flax (no se detalla la topología exacta en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints JAX/Flax (libreria `jax`, `flax`) |

## Arquitectura y entrenamiento

El modelo se entrena con un stack propio que incluye un entorno de mahjong vectorizado, clonación de comportamiento y aprendizaje por refuerzo con auto-juego. La model card no especifica el número de capas, dimensión oculta ni número de parámetros de la red; únicamente indica que los checkpoints son de JAX/Flax y que el repositorio ocupa 0.1 GB.

El detalle técnico más relevante está en la metodología de entrenamiento y evaluación. Las recompensas de rango usadas durante el entrenamiento eran `[6, 4, 2, 0]` (diferencias 2/2/2), mientras que el protocolo de medida puntúa `[90, 45, 0, -135]` (diferencias 45/45/135), lo que infravaloraba el cuarto puesto en un factor de tres respecto a la métrica. Al reescalar las recompensas a las proporciones del protocolo (`[2.390, 1.195, 0, -3.585]`, misma desviación estándar), las predicciones de mecanismo preinscritas se cumplieron: la tasa de quiebra pasó de 6.89% a 6.53% (baseline 6.49%), el cuarto puesto en partidas que terminan pronto bajó de +2.0 a +0.9 pp y el término de conversión de posición en la mano final pasó de -1.02 a -0.00. También se documenta un problema de rendimiento del entrenador: el cargador de datos monoproceso mantenía la GPU al ~5% de uso, y su corrección redujo un ciclo de 4.000 pasos de ~49 a ~17 minutos.

## Capacidades

- Juego de mahjong riichi: selección de descartes, decisiones de riichi y llamadas (pon, chi, kan) en partidas 1v3.
- Toma de decisiones con información imperfecta sobre muros idénticos y repetidos (protocolo duplicado).
- Evaluación de valor y colocación: el modelo entra en la ronda South 4 por delante del baseline en las mediciones reportadas.
- Diagnóstico de estilo de juego: la model card reporta tasas de riichi, tasa de llamadas (30.77% en un punto del entrenamiento), tasa de victoria y tasa de quiebra.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión ni audio.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a juegos de información imperfecta: el repositorio sirve como referencia reproducible de un pipeline completo (entorno vectorizado, clonación de comportamiento, auto-juego y evaluación duplicada) para estudiar cómo la forma de la recompensa afecta al comportamiento emergente.
- Evaluación comparativa de agentes de mahjong: el protocolo 1v3 con `seed_key` fijo y puntos de colocación definidos permite medir cualquier checkpoint contra Mortal v4 de forma pareada, útil para laboratorios que quieran contrastar sus propios agentes.
- Análisis de descomposición de colocación: las herramientas `diag_place.py` y `diag_bust.py` del repositorio de GitHub permiten separar la posición al entrar en la mano final de la conversión de esa posición, y aislar las partidas que terminan por quiebra.
- Estudio de dinámica de estilo de juego: la documentación muestra cómo el modelo desliza su estilo (más pasivo, menos llamadas, menos riichi) a lo largo de una línea de fuerza aproximadamente constante, lo que sirve para investigar la relación entre agresividad y varianza en juegos de suma cero.
- Reproducción de experimentos de anclaje: el parche `patches/anchor_train.patch` del repositorio de GitHub documenta un fine-tune de regresión de valor con ancla de Q-valor (peso de pérdida 0.2), útil para estudiar cómo el punto de anclaje determina si el entrenamiento continuado conserva o pierde la fuerza adquirida.
- Docencia sobre evaluación estadística rigurosa: la model card es un caso práctico de intervalos de confianza, comparaciones pareadas con estadístico z y corrección de conclusiones a partir de muestras pequeñas, aplicable a cualquier proyecto de ML que necesite evitar conclusiones prematuras.

## Benchmarks y rendimiento

Los resultados se expresan como `avg_pt` relativo al baseline Mortal v4 bajo el protocolo duplicado 1v3. La tabla recoge los hitos documentados en la model card.

| Checkpoint / medicion | Partidas | avg_pt vs Mortal v4 | Notas |
|---|---|---|---|
| Checkpoint principal (hito) | 100.000 | -4,66 +/- 0,535 | 16,0 M decisiones, cero fallbacks |
| Mejor modelo de la linea (no publicado en este repo) | 12.000 | -0,75 +/- 1,31 | Pareado +1,75 (z = 2,58) sobre el mejor checkpoint previo |
| Mejor checkpoint previo, misma medicion | 12.000 | -2,50 | -1,96 a 100k |
| Tras reescalar recompensas al protocolo | 12.000 | -0,20 +/- 1,33 | Diferencias pareadas no significativas; no se reclama récord |
| Mismo modelo, 40k pasos después (448k) | 12.000 | +0,56 +/- 1,30 | Primera lectura positiva a 12k |
| Mismo modelo, extendido | 100.000 | -0,93 +/- 0,46 (IC 95% [-1,39, -0,47]) | Significativamente por debajo del baseline |
| Fase de ancla 0.2 | 12.000 | -0,53 +/- 1,32 | Pareado +0,25 (z = 0,38) vs checkpoint de julio |
| Reanclaje al checkpoint bueno | 12.000 | -0,56 | Pareado +0,22 (z = 0,36) |
| Ancla apuntando al checkpoint anterior | 12.000 | -1,26 (z = -1,81) | Regresión en ~40k pasos |

Comparación de anclas a pasos igualados: +1,48 +/- 1,42 (z = 2,05) a favor del ancla correcta. En la descomposición a 100k, prácticamente todo el gap (-0,92 +/- 0,26 de -0,93) se concentra en partidas que terminan por quiebra, mientras el modelo sigue entrando en South 4 por delante del baseline.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0.1 GB, pero la model card no publica el número de parámetros ni la memoria necesaria para inferencia.
- GPU recomendadas: la model card menciona que las mediciones se hacen sobre "GPU-fp32 basis", sin especificar el modelo de GPU.
- ¿Cabe en GPU de consumo? No se puede confirmar con la información disponible; el tamaño del artefacto (0.1 GB) sugiere que sí, pero es una inferencia, no un dato publicado.
- Opciones de despliegue: al ser checkpoints JAX/Flax, el despliegue requiere el stack de JAX del proyecto TanyaoDojo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles. La model card menciona tiempos de entrenamiento (un ciclo de 4.000 pasos en ~17 minutos tras corregir el cargador de datos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Protocolo de evaluacion | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TanyaoDojo (este repo) | Agente de mahjong JAX/Flax | 1v3 duplicado vs Mortal v4 | -0,93 +/- 0,46 a 100k; -4,66 +/- 0,535 en el checkpoint principal | MIT | Pesos en Hugging Face |
| Mortal v4 | Agente de mahjong open source | Baseline del protocolo | 0 por definicion (referencia) | no disponible en la informacion | no disponible en la informacion |
| Mejor modelo de la linea TanyaoDojo (no publicado) | Fine-tune sobre el stack de Mortal con ancla de Q-valor | 1v3 duplicado vs Mortal v4 | -0,75 +/- 1,31 a 12k; pareado +1,75 sobre el mejor checkpoint previo | no disponible | No publicado; solo el parche en GitHub |

No se dispone de datos de otros agentes de mahjong comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene aplicación fuera del mahjong riichi.
- El modelo más fuerte del proyecto no está en este repositorio; los checkpoints publicados pertenecen a una línea que el autor declara pausada.
- El gap frente al baseline no está cerrado: a 100k partidas el modelo queda significativamente por debajo (-0,93 +/- 0,46), y el autor no reclama ningún récord.
- Las lecturas positivas a 12k partidas no se confirmaron al ampliar la muestra; la model card documenta explícitamente que los dos segmentos de 12k favorables fueron los dos mejores de cinco.
- El grueso del gap restante se concentra en partidas que terminan por quiebra, con una tasa de cuarto puesto en partidas terminadas pronto entre +1,7 y +5,3 pp según la lectura.
- Riesgo de sobreajuste a la métrica: el autor señala que todos los efectos restantes son de tamaño pequeño y que las pantallas de fuerza a 4k pasos quedaron dentro del ruido, mientras la tasa de riichi por decisión detectó la regresión de inmediato.
- Sesgos conocidos del agente: no se documentan sesgos sociales (no procesa lenguaje), pero sí un sesgo de estilo medible, con deslizamiento hacia la pasividad (tasa de llamadas de 30,7% a 27,3% y tasa de victoria -0,72 pp entre 408k y 448k pasos).
- Dependencia del baseline: toda la evaluación es relativa a Mortal v4 con un `seed_key` y unos puntos de colocación concretos; los resultados no son directamente trasladables a otros protocolos.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías de rendimiento ni soporte.
- Sin datos de idiomas, cuantización ni formato de pesos estándar; la integración requiere el código del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/TanyaoDojo
- Repositorio GitHub del proyecto: https://github.com/twu3202/TanyaoDojo
- Parche de entrenamiento con ancla: `patches/anchor_train.patch` dentro del repositorio de GitHub
- Diagnóstico de colocación: `diag_place.py` dentro del repositorio de GitHub
- Diagnóstico de quiebra: `diag_bust.py` dentro del repositorio de GitHub
