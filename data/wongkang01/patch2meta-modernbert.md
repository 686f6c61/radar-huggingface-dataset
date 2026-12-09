# wongkang01/patch2meta-modernbert

## Resumen

Patch2Meta es un modelo de clasificación de texto (en la práctica, un regresor) construido sobre `answerdotai/ModernBERT-base` y afinado para predecir cómo cambia la presencia de un campeón de League of Legends en el draft profesional tras la publicación de unas notas de parche. Lo desarrolla un equipo de cinco estudiantes del curso 50.040 Natural Language Processing de la SUTD (Singapur), con Wong Kang como autor principal del repositorio. El problema que aborda es concreto: dado el texto en lenguaje natural de Riot (cambios de habilidades, ítems, runas y sistemas, junto con la justificación editorial) más las estadísticas del campeón en el parche profesional anterior, estimar la variación de presencia en el draft en el rango [−1, 1].

La relevancia del modelo es metodológica más que de producto: sirve para investigar si la prosa de las notas de parche aporta señal predictiva sobre el meta competitivo más allá de los números ya parseados. La arquitectura combina un encoder transformer bidireccional (ModernBERT-base) con un componente tabular LightGBM en un diseño de residuo: el transformer predice el residual `y - y_hat_lgbm`, de modo que el texto solo necesita explicar lo que las estadísticas previas no capturan. El resultado es un ensemble de 3 semillas con un MAE de 0,027 y una correlación de rangos por parche (Spearman) de 0,234 en dev y 0,178 en test.

El modelo está entrenado exclusivamente con datos de juego profesional (109.095 partidas, parches 9.1–26.23) y solo en inglés. Su licencia es Apache-2.0, heredada del modelo base. No es un modelo generativo ni un chatbot: es un cabezal de regresión sobre embeddings contextuales, con un tamaño de repositorio de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-base) con cabezal de regresión + LightGBM tabular en diseño de residuo |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base ModernBERT-base ronda los 149M, pero no se confirma en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en fp32/bf16 presumiblemente; no confirmado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El núcleo es `answerdotai/ModernBERT-base`, un encoder transformer bidireccional con atención de contexto largo, afinado como regresor de una única salida escalar. Sobre él se aplica un diseño de dos etapas: un LightGBM entrenado con características tabulares del campeón en el parche profesional anterior (presencia, pick rate, ban rate, cambios recientes, cuota Fearless) produce una predicción base `y_hat_lgbm_oof`, y el transformer se entrena para predecir el residuo `y - y_hat_lgbm_oof`. Este diseño se seleccionó frente a una alternativa de concatenación con MLP mediante validación cruzada de ventana expansiva con origen rodante (0,378 frente a 0,277 en la métrica de selección).

La entrada textual de cada ejemplo agrega los bloques de cambio de gameplay del campeón desde el parche profesional anterior (con cabeceras `[Patch X]` y la justificación de Riot), el texto de habilidades de CommunityDragon y los bloques de ítems, runas y sistemas del parche. El entrenamiento usa tres semillas aleatorias cuyos resultados se promedian. Los hiperparámetros se eligieron por validación cruzada de origen rodante sobre 2021–2025; el conjunto de entrenamiento cubre 130 parches profesionales de 2019–2024, dev son 24 parches de 2025 y test son 19 parches de 2026 puntuados tras el congelado del modelo. El modelo final se reentrenó sobre train + dev con hiperparámetros congelados. Se aplicó un peso `w_changed = 1` en el ajuste final (frente a `w_changed = 4` seleccionado en CV), con una diferencia de 0,376 frente a 0,378, dentro de la desviación típica entre semillas (0,006–0,008). Las etiquetas de `block_labels.jsonl` se usaron solo como objetivos auxiliares en una ablación, nunca como entrada.

## Capacidades

- Predicción de regresión escalar: estima la variación de presencia de un campeón en el draft profesional en el rango [−1, 1] a partir de notas de parche y estadísticas previas.
- Comprensión de texto técnico de videojuego: procesa bloques de cambios de habilidades, ítems, runas y sistemas, incluyendo la justificación editorial de Riot.
- Fusión multimodal de señales: combina texto no estructurado (notas) con características tabulares numéricas (pick/ban rate, presencia previa) mediante el diseño de residuo.
- Ranking por parche: produce un orden de campeones por magnitud de subida o bajada, que es la métrica principal declarada por los autores.
- Estratificación por subpoblaciones: el modelo se evalúa y reporta por campeones cambiados frente a no cambiados, y por campeones nuevos como estrato separado.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito. No es un modelo generativo de texto libre.
- Capacidad multilingüe: solo inglés; las notas en otros idiomas quedan fuera de alcance.

## Casos de uso

- Investigación en NLP aplicado a videojuegos: cuantificar cuánta señal predictiva aporta la prosa de las notas de parche frente a los números ya parseados, usando el diseño de ablación (LightGBM solo con números frente al modelo completo).
- Análisis de meta para cuerpos técnicos de esports: generar un ranking de campeones con mayor probabilidad de subir o bajar en presencia tras un parche, para orientar la preparación de draft de la semana.
- Evaluación de la calidad de notas de parche: comparar si los cambios con justificación editorial extensa predicen mejor el meta que los cambios escuetos, como línea de análisis de comunicación de Riot.
- Detección de cambios "silenciosos": identificar campeones no modificados directamente que suben por efecto indirecto de cambios en ítems, runas o sistemas, gracias a la estratificación changed/unchanged.
- Docencia y reproducción metodológica: el repositorio incluye plan de análisis, análisis post-hoc y registro de ejecuciones de test, lo que lo convierte en un caso de estudio de validación temporal estricta (train 2019–2024, dev 2025, test 2026).
- Análisis de sensibilidad a formatos de draft: el análisis post-hoc con re-puntuación restringida al game 1 de series Fearless permite estudiar si el formato altera las conclusiones.
- Comparación de enfoques: servir como baseline de encoder pequeño frente a LLMs zero-shot (Qwen3-32B) o QLoRA (Qwen3-8B) en una tarea de predicción numérica sobre texto especializado.

## Benchmarks y rendimiento

Conjunto dev (2025, 24 parches), Spearman por parche:

| Modelo | Todos | Cambiados | No cambiados | MAE |
|---|---|---|---|---|
| Reversión a la media (−presencia previa) | 0,152 | 0,366 | 0,125 | n/a |
| Predicciones de la comunidad de Reddit | 0,079 | 0,216 | 0,031 | n/a |
| Qwen3-32B zero-shot (15 parches post-cutoff) | 0,077 | 0,380 | −0,059 | 0,030 |
| LightGBM solo con números (sin prosa) | 0,234 | 0,439 | 0,190 | 0,027 |
| **Este modelo (media de 3 semillas)** | **0,234** (sd 0,0003) | **0,440** (sd 0,0010) | **0,190** (sd 0,0003) | **0,027** |
| Qwen3-8B QLoRA + números (media de 3 semillas) | 0,231 (sd 0,0021) | 0,440 (sd 0,0003) | 0,187 (sd 0,0031) | 0,027 |

Conjunto test (2026, 19 parches, ejecución congelada):

| Modelo | Todos [IC 95%] | Cambiados [IC 95%] | No cambiados [IC 95%] | MAE |
|---|---|---|---|---|
| Reversión a la media | 0,178 [+0,089, +0,269] | 0,271 [+0,145, +0,399] | 0,169 [+0,075, +0,265] | n/a |
| Comunidad de Reddit (18 parches) | 0,104 [+0,... (truncado en la información disponible) | No disponible | No disponible | n/a |

El dato más relevante del benchmark es que el modelo completo iguala a LightGBM solo con números (0,234 frente a 0,234 en dev), lo que sugiere que la prosa de las notas de parche no aporta señal incremental medible sobre las estadísticas tabulares en esta formulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de un encoder base de tipo ModernBERT con un cabezal escalar, la huella es reducida, pero no se confirman cifras.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio (1,8 GB) y la naturaleza del modelo base, una GPU consumer de gama media sería suficiente en principio, pero no se especifica.
- ¿Cabe en GPU consumer? No confirmado en la información proporcionada; el tamaño del checkpoint sugiere que sí, pero no se aporta evidencia.
- Opciones de despliegue: `transformers` (librería declarada); el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (Spearman dev, todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Patch2Meta (este modelo) | Encoder + LightGBM residuo | No disponible | No disponible | 0,234 | Apache-2.0 | Hugging Face |
| Qwen3-8B QLoRA + números | LLM generativo afinado | ~8B | No disponible | 0,231 | No disponible en la ficha | No disponible |
| Qwen3-32B zero-shot | LLM generativo zero-shot | ~32B | No disponible | 0,077 | No disponible en la ficha | No disponible |
| LightGBM solo con números | Modelo tabular | No aplica | No aplica | 0,234 | No disponible | No disponible |

La comparativa relevante no es de tamaño sino de enfoque: un encoder pequeño con fusión tabular iguala a un LLM de 8B afinado con QLoRA y supera ampliamente a un LLM de 32B en zero-shot, a una fracción del coste computacional. Frente a LightGBM puro, el modelo no mejora la métrica principal, lo que es en sí mismo el hallazgo del trabajo.

## Limitaciones y advertencias

- El modelo no supera al baseline tabular sin texto en la métrica principal (0,234 frente a 0,234 en dev), por lo que su valor predictivo incremental no está demostrado.
- Entrenado solo con juego profesional: no es válido para solo-queue, ranked ni otros modos; los autores lo declaran explícitamente fuera de alcance.
- Solo inglés: las notas de parche en otros idiomas no están soportadas.
- Solo League of Legends: no generaliza a otros juegos ni a otros tipos de notas.
- Riesgo de alucinación en sentido estricto bajo (no genera texto libre), pero el forecast no debe interpretarse como una afirmación sobre la fuerza real del campeón.
- Uso prohibido por los autores para apuestas o decisiones financieras.
- Campeones nuevos, deshabilitados o ilegales en pro se tratan como estratos aparte o se difieren, y quedan fuera de las cifras principales.
- El modelo final se reentrenó sobre train + dev, por lo que ha visto datos de la era Fearless; el test de 2026 se puntuó tras el congelado, pero la separación no es perfectamente limpia respecto a dev.
- La diferencia entre el peso `w_changed` de CV (4) y el usado en el ajuste final (1) está dentro de la desviación entre semillas, pero constituye una decisión no óptima según la propia CV.
- El intervalo de confianza del 95% en test se obtiene por remuestreo de parches, con solo 19 parches, lo que limita la precisión de las estimaciones.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de Riot pueden tener sus propias restricciones no cubiertas en la ficha.
- Proyecto académico de un curso universitario: no hay garantía de mantenimiento, soporte ni actualizaciones tras la entrega.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wongkang01/patch2meta-modernbert
- Dataset: https://huggingface.co/datasets/wongkang01/patch2meta
- Repositorio de código: https://github.com/wongkang01/patch2meta
- Demo en vivo: https://patch2meta.vercel.app
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Documentación de análisis (referenciada en la model card): `docs/analysis-plan.md` y `docs/posthoc-analysis.md` dentro del repositorio
- Registro de ejecuciones de test: `data/results/test_runs.log` dentro del repositorio
