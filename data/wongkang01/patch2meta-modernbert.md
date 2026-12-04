# wongkang01/patch2meta-modernbert

## Resumen

Patch2Meta es un modelo de regresión basado en un fine-tuning de `answerdotai/ModernBERT-base` que predice cómo cambia la presencia de un campeón de League of Legends en el draft profesional tras la publicación de un parche. Lo desarrolla un equipo de cinco estudiantes del curso 50.040 Natural Language Processing de la SUTD (Singapur), y su interés radica en que aborda una pregunta de investigación concreta: si el texto en lenguaje natural de las notas de parche aporta señal predictiva más allá de las estadísticas numéricas ya parseadas.

El modelo no genera texto ni responde preguntas: es un clasificador-regresor que emite un único valor escalar en el rango [−1, 1], correspondiente al cambio previsto de presencia en el draft profesional respecto al parche profesional anterior. La arquitectura subyacente es ModernBERT-base, un transformer encoder con atención bidireccional y contexto largo, adaptado aquí a una cabeza de regresión y fusionado con predicciones tabulares de un LightGBM mediante un diseño de residuos.

Es relevante ahora porque ejemplifica una línea de trabajo incipiente: usar modelos de lenguaje como extractores de señal en dominios de analítica deportiva y de videojuegos, donde las notas de parche son texto libre pero las decisiones de draft son medibles. El repositorio tiene 1,8 GB, licencia Apache-2.0 y admite solo inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (transformer encoder bidireccional) con cabeza de regresión, fusionado con LightGBM en diseño de residuos |
| Parametros totales | no disponible (el modelo base ModernBERT-base ronda los 149 M, pero la ficha no lo confirma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ModernBERT-base soporta contexto largo, pero no se especifica la ventana usada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El componente neuronal es un fine-tuning de ModernBERT-base para regresión, entrenado con tres semillas aleatorias cuyas predicciones se promedian. La salida del transformer se combina con un LightGBM entrenado sobre variables tabulares del campeón (presencia, pick rate, ban rate, cambios recientes y cuota en formato Fearless en el parche profesional previo). La fusión elegida es el denominado diseño LightGBM-residual: el transformer aprende a predecir el residuo `y − y_hat_lgbm_oof` en lugar de concatenar representaciones, y esta variante se seleccionó frente a un concat-MLP mediante validación cruzada de ventana expansiva con origen móvil (0,378 frente a 0,277 de Spearman).

La entrada textual de cada ejemplo agrupa los bloques de cambio de gameplay del campeón en todos los parches de Riot desde el parche profesional anterior (con cabeceras `[Patch X]` y la justificación de Riot), el texto de habilidades de CommunityDragon y los bloques de objetos, runas y sistemas del parche. Los datos de entrenamiento cubren notas de parche 9.1–26.23 y 109.095 partidas profesionales; el split es 2019–2024 para entrenamiento (130 parches), 2025 como dev (24 parches) y 2026 como test (19 parches), con reajuste final sobre train + dev usando hiperparámetros congelados. Los hiperparámetros se eligieron por validación cruzada de ventana expansiva sobre 2021–2025. Las etiquetas de `block_labels.jsonl` se usaron solo como objetivos auxiliares en una ablación, nunca como entrada.

## Capacidades

- Predicción de regresión escalar: emite un cambio previsto de presencia en draft profesional en [−1, 1] para un campeón y un parche dados.
- Condicionamiento en texto de notas de parche: incorpora los bloques de cambio, la justificación de Riot y el texto de habilidades de CommunityDragon.
- Condicionamiento en estadísticas tabulares: integra presencia, pick rate, ban rate, cambios recientes y cuota Fearless del parche profesional previo vía el componente LightGBM.
- Clasificación de texto auxiliar: el pipeline declarado es `text-classification`, aunque la tarea efectiva es de regresión.
- Análisis estratificado: el diseño permite evaluar por separado campeones cambiados y no cambiados, formato Standard frente a Fearless, campeones nuevos y campeones deshabilitados.
- Soporte multilingüe: solo inglés; no cubre notas de parche en otros idiomas.
- Tool calling, agentes, visión, audio y modo de razonamiento: no disponibles; el modelo no es un LLM generativo.

## Casos de uso

- Investigación en NLP aplicado a analítica de videojuegos: reproducir el experimento de si la prosa de las notas de parche aporta señal sobre los números ya parseados, comparando el modelo contra la línea base LightGBM sin texto (0,234 de Spearman en dev en ambos casos).
- Análisis de parche para equipos de esports: dado un parche nuevo, obtener un ranking de campeones por cambio previsto de presencia para orientar la preparación de draft, con la cautela de que la métrica principal es de ranking y no de magnitud.
- Evaluación de estrategia de draft en formato Fearless: el modelo se reajustó sobre train + dev, por lo que ha visto datos de la era Fearless (2025 en adelante) y puede usarse para estudiar cómo cambia la predicción en parches con alta cuota Fearless.
- Estudio de la contribución de fuentes textuales: ablacionar bloques de entrada (solo cambios de campeón, solo objetos y runas, solo texto de habilidades) para medir qué parte de la nota de parche concentra la señal predictiva.
- Docencia y reproducción de pipelines híbridos texto-tabla: el código público y el dataset permiten reproducir el diseño LightGBM-residual y la validación con origen móvil, útil como caso práctico de fusión de modelos.
- Análisis post-hoc de parches históricos: recalcular predicciones sobre parches pasados para comparar con la reacción de la comunidad (la línea base de llamadas de Reddit obtiene 0,079 en dev, muy por debajo del modelo).

## Benchmarks y rendimiento

Resultados en dev (2025, 24 parches), correlación de Spearman por parche:

| Modelo | Todos | Cambiados | No cambiados | MAE |
|---|---|---|---|---|
| Reversión a la media (−presencia previa) | 0,152 | 0,366 | 0,125 | no disponible |
| Llamadas de la comunidad de Reddit | 0,079 | 0,216 | 0,031 | no disponible |
| Qwen3-32B zero-shot (15 parches post-cutoff) | 0,077 | 0,380 | −0,059 | 0,030 |
| LightGBM solo numérico (sin prosa) | 0,234 | 0,439 | 0,190 | 0,027 |
| Este modelo (media de 3 semillas) | 0,234 (sd 0,0003) | 0,440 (sd 0,0010) | 0,190 (sd 0,0003) | 0,027 |
| Qwen3-8B QLoRA + números (media de 3 semillas) | 0,231 (sd 0,0021) | 0,440 (sd 0,0003) | 0,187 (sd 0,0031) | 0,027 |

Resultados en test (2026, 19 parches, ejecución congelada):

| Modelo | Todos [IC 95 %] | Cambiados [IC 95 %] | No cambiados [IC 95 %] | MAE |
|---|---|---|---|---|
| Reversión a la media | 0,178 [+0,089, +0,269] | 0,271 [+0,145, +0,399] | 0,169 [+0,075, +0,265] | no disponible |
| Llamadas de Reddit (18 parches) | 0,104 [+0,060, +0,146] | 0,379 [+0,250, +0,498] | no disponible | no disponible |

La información proporcionada no incluye la fila completa de este modelo en test ni métricas de precisión top-10, pese a que la model card las menciona como secundarias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con un encoder de tamaño base y pesos en safetensors, la huella en FP32 sería de unos pocos cientos de MB, pero el repositorio ocupa 1,8 GB, probablemente por incluir pesos de las tres semillas y artefactos auxiliares.
- GPU recomendadas: no disponible. Por el tamaño del componente transformer, cabría en GPUs de consumo, pero la ficha no lo confirma.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se especifica.
- Opciones de despliegue: `transformers` (librería declarada); el pipeline es compatible con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el componente LightGBM requiere un runtime separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (dev, Spearman todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Patch2Meta (este modelo) | Encoder + LightGBM residual | no disponible | no disponible | 0,234 | Apache-2.0 | Hugging Face |
| Qwen3-8B QLoRA + números | LLM generativo con adaptador | ~8 000 M | no disponible | 0,231 | no disponible en la información | no disponible |
| Qwen3-32B zero-shot | LLM generativo | ~32 000 M | no disponible | 0,077 | no disponible en la información | no disponible |
| LightGBM solo numérico | Modelo tabular | no aplica | no aplica | 0,234 | no disponible | no disponible |

La comparación relevante es interna al estudio: el modelo iguala a la línea base tabular sin prosa y supera ampliamente a LLMs zero-shot y a las llamadas de la comunidad, lo que sugiere que la señal textual aporta poco sobre las estadísticas previas en este dominio.

## Limitaciones y advertencias

- El modelo no supera a la línea base LightGBM sin texto en dev (0,234 en ambos); la evidencia de que la prosa de las notas aporte valor predictivo es débil.
- Entrenado exclusivamente con partidas profesionales: no es válido para solo-queue ni ranked, y su uso fuera de ese contexto está explícitamente desaconsejado.
- Solo inglés: no procesa notas de parche en otros idiomas.
- Dominio cerrado: no generaliza a otros videojuegos ni a notas de parche de otros títulos.
- Riesgo de alucinación en sentido estricto bajo, al ser un regresor, pero el pronóstico no debe interpretarse como una afirmación sobre la fuerza real del campeón.
- Uso prohibido por el autor para apuestas o decisiones financieras.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos subyacentes pueden tener condiciones propias que conviene revisar.
- El ajuste final se hizo sobre train + dev, por lo que ha visto datos de la era Fearless; las métricas de test deben interpretarse con esa cautela.
- La información pública no detalla cuantizaciones, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wongkang01/patch2meta-modernbert
- Dataset: https://huggingface.co/datasets/wongkang01/patch2meta
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Código: https://github.com/wongkang01/patch2meta
- Demo en vivo: https://patch2meta.vercel.app
