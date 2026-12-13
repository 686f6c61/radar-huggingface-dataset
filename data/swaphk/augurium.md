# swaphk/augurium

## Resumen

Augurium es un adaptador LoRA sobre el modelo Qwen/Qwen3.5-27B, desarrollado por el usuario swaphk, diseñado para asignar probabilidades a contratos de predicción de Kalshi sobre materias primas (combustible, crudo, gas natural, metales), tipos de interés, divisas, índices bursátiles, publicaciones macroeconómicas, KPIs de empresas y términos en llamadas de resultados. El modelo resuelve el problema de la estimación calibrada de probabilidades en mercados de predicción, un dominio donde la calibración y la ausencia de fuga de información son críticas.

El adaptador se entrena con una regla de puntuación propia (log loss sobre el resultado) usando únicamente información pública disponible en el momento del pronóstico, y se evalúa sobre 1.013 clústeres de preguntas retenidas entre octubre y diciembre de 2026. Sin ver precios de mercado, alcanza un 14% de la habilidad predictiva del mercado (mejora de Brier sobre la tasa base); con precios, empata con el punto medio del mercado.

Es relevante porque demuestra que un ajuste fino pequeño (LoRA, 49 minutos en una H200) sobre un modelo de 27B puede extraer señal predictiva calibrada en dominios financieros, aunque no supera al mercado. Es un artefacto de investigación, no un sistema de trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, todas las capas lineales) sobre Qwen/Qwen3.5-27B (transformer) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer denso de 27.000 millones de parámetros cuyos pesos se publicaron el 24 de febrero de 2026, antes de todas las preguntas de entrenamiento y test, lo que evita que el modelo memorice resultados evaluados. El ajuste LoRA usa rank 16, alpha 32 y todas las capas lineales, con learning rate 5e-5, decaimiento coseno, una época, batch de 32 y aproximadamente 49 minutos en una GPU H200.

El entrenamiento emplea preguntas de Kalshi (API pública) con contratos liquidados entre marzo y diciembre de 2026, con hasta tres contratos por evento y cotización bilateral en el momento del pronóstico (25% de la vida de trading del evento, como máximo 7 días antes del cierre; en entrenamiento también un segundo snapshot al 60%). Los prompts son point-in-time: incluyen la pregunta y reglas del contrato, resultados pasados de la misma medida, nivel estimado actual y distancia al strike en movimientos típicos, precios horarios de activos relacionados y estadísticas de palabras de llamadas de resultados anteriores. La versión "with prices" añade bid/ask, midpoints anteriores, último trade, volumen y cotizaciones de contratos hermanos. La probabilidad se lee de la posición de respuesta con thinking off: raw = logit(Yes) − logit(No); una cabeza pequeña por versión de prompt mapea raw a log-odds, y la pérdida es log loss sobre el resultado (forma de gradiente exacto de RL basado en resultado con acción de un paso, cf. arXiv 2502.05253). En la versión con precios, el log-odds del midpoint es un offset fijo.

Se aplican guardas de fuga: se descartan series con cierre anticipado (mercados "on any day"), el test se puntuó una sola vez con un script que escribe un lock file, y el plan y la receta final se hashearon antes de abrir el test. Como controles se entrenó un gemelo con resultados barajados por familia y snapshot, el modelo sin entrenar con recalibración logística, el midpoint recalibrado y árboles gradient-boosted sobre los mismos números.

## Capacidades

- Estimación calibrada de probabilidad de resolución Yes/No en contratos de Kalshi sobre materias primas, tipos, divisas, índices, macro y KPIs de empresa.
- Razonamiento numérico sobre niveles actuales, distancia al strike y movimientos típicos.
- Integración de precios de mercado (bid/ask, midpoints, volumen, último trade) como offset en la versión "with prices".
- Procesamiento de estadísticas de palabras de llamadas de resultados para KPIs de empresa.
- Salida de probabilidad calibrada (ECE de 0,032 sin precios; 0,026 con precios).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés (en).
- Capacidades especiales: lectura de probabilidad desde la posición de respuesta con thinking off; cabeza de calibración por versión de prompt.

## Casos de uso

- Investigación en calibración de mercados de predicción: usar el adaptador para estudiar cómo un LLM ajustado con log loss extrae señal de series temporales y reglas de contrato, comparándolo con el midpoint y con controles barajados.
- Generación de pronósticos point-in-time para familias de precios (divisas, tipos, crudo, metales, gas natural, índices): el modelo produce una probabilidad calibrada sin ver el precio, útil para analizar la habilidad intrínseca del modelo frente a la del mercado.
- Análisis de KPIs de empresa y términos en llamadas de resultados: aunque no muestra ganancia sobre el gemelo barajado en esta familia (0,2505 vs 0,2507), sirve para estudiar qué información textual aporta señal y cuál no.
- Evaluación de estrategias con precios: la versión "with prices" parte del midpoint y solo se mueve donde el entrenamiento encuentra razón, lo que permite medir el edge incremental sobre el mercado (en el test: +0,0001, sin significación).
- Benchmark de recetas de ajuste: comparar LoRA rank 16 sobre 27B con la misma receta sobre 9B (Brier 0,2367 vs 0,2379 sin precios) para estudiar el efecto del tamaño del modelo base en dominios financieros.
- Docencia y reproducción metodológica: el diseño con lock files, hashes previos y controles barajados sirve como plantilla para experimentos de pronóstico sin fuga de información.
- Auditoría de calibración: usar el ECE bajo (0,026-0,032) para validar pipelines de calibración de probabilidades en dominios con resultados binarios y clústeres correlacionados.

## Benchmarks y rendimiento

Resultados en el split de test: 8.856 preguntas en 1.013 clústeres durante 10 semanas. Diferencias de Brier son modelo menos referencia, con intervalos bootstrap del 95% sobre clústeres; negativo significa que el modelo es mejor.

| Modelo | Prompt | Brier | ECE | vs sin entrenar | vs barajado | vs mercado |
|---|---|---|---|---|---|---|
| 27B sin entrenar | sin precios | 0,3129 | 0,237 | | | +0,1437 |
| 27B sin entrenar + recalibración | sin precios | 0,2457 | 0,030 | −0,0671 | | +0,0765 |
| **27B entrenado (este adaptador)** | sin precios | **0,2367** | 0,032 | **−0,0762 [−0,0876, −0,0648]** | **−0,0061 [−0,0091, −0,0030]** | +0,0675 |
| 27B barajado | sin precios | 0,2428 | 0,041 | −0,0700 | | +0,0736 |
| 9B entrenado (misma receta) | sin precios | 0,2379 | 0,039 | −0,1232 | −0,0073 [−0,0109, −0,0036] | +0,0687 |
| 27B sin entrenar | con precios | 0,2382 | 0,161 | | | +0,0690 |
| **27B entrenado (este adaptador)** | con precios | **0,1693** | 0,026 | −0,0690 | −0,0004 [−0,0012, +0,0004] | +0,0001 [−0,0005, +0,0006] |
| 27B barajado | con precios | 0,1697 | 0,038 | −0,0685 | | +0,0005 [+0,0002, +0,0008] |
| Tasa base por familia | | 0,2478 | 0,033 | | | +0,0786 |
| Árboles gradient-boosted sobre los números del prompt | sin precios | 0,2622 | 0,107 | | | +0,0930 |
| **Midpoint de Kalshi** | | **0,1692** | 0,032 | | | |

La ganancia sobre el gemelo barajado proviene de las familias de precios (27B, sin precios, entrenado vs barajado): fx 0,184 vs 0,217; tipos 0,224 vs 0,245; crudo 0,226 vs 0,244; metales preciosos 0,226 vs 0,243; gas natural 0,241 vs 0,252; índices 0,165 vs 0,175. No hay ganancia en KPIs de empresa (0,2505 vs 0,2507), que son el 40% de los clústeres de test. Una comprobación de trading con comisiones (comprar al ask o vender al bid cuando el edge del modelo supera la comisión taker de Kalshi) hizo 233 operaciones para +3,01 $ sobre 181 $ apostados, intervalo del 95% −9,29 $ a +14,86 $: sin edge.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del modelo base Qwen3.5-27B (no especificada). El adaptador LoRA en safetensors ocupa 0,5 GB en el repo.
- GPU recomendadas: el entrenamiento se realizó en una H200; para inferencia del base de 27B se requiere VRAM proporcional al tamaño y cuantización elegidos (no disponible).
- ¿Cabe en GPU de consumo? No disponible; un modelo denso de 27B en precisión completa no cabe en GPU de consumo típicas, pero la información no especifica cuantizaciones soportadas.
- Opciones de despliegue: la librería es PEFT, por lo que se integra con el stack de Hugging Face (transformers + peft); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles; el entrenamiento LoRA tardó unos 49 minutos en una H200 con batch 32 y una época.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Brier (sin precios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Augurium (este adaptador) | LoRA sobre 27B | no disponible | 0,2367 | apache-2.0 | Hugging Face |
| 9B entrenado (misma receta) | 9B | no disponible | 0,2379 | no disponible | no disponible |
| 27B sin entrenar + recalibración | 27B | no disponible | 0,2457 | no disponible | no disponible |
| Árboles gradient-boosted | no aplica | no aplica | 0,2622 | no disponible | no disponible |
| Midpoint de Kalshi (referencia de mercado) | no aplica | no aplica | 0,1692 (con precios) | no aplica | no aplica |

No se dispone de comparación con otros adaptadores LoRA de pronóstico de mercados de predicción en la información proporcionada.

## Limitaciones y advertencias

- No supera al mercado: con precios empata con el midpoint (0,1693 vs 0,1692) y la diferencia no es significativa (+0,0001, IC 95% −0,0005 a +0,0006).
- Sin ganancia sobre el gemelo barajado en KPIs de empresa (0,2505 vs 0,2507), que representan el 40% de los clústeres de test.
- La comprobación de trading con comisiones no muestra edge: +3,01 $ sobre 181 $ con IC 95% −9,29 $ a +14,86 $.
- Es un artefacto de investigación, no un sistema de trading ni asesoramiento financiero.
- Solo soporta inglés (en); no hay capacidades multilingües declaradas.
- Longitud de contexto, cuantizaciones y requisitos de hardware no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; el modelo se evalúa con Brier y ECE, pero no se reportan análisis de sesgo por familia más allá de las diferencias frente al gemelo barajado.
- Restricciones de licencia: apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-27B tiene su propia licencia que debe verificarse por separado.
- El test se puntuó una sola vez con lock file y las recetas se hashearon antes de abrir el test, pero el tamaño de la muestra (1.013 clústeres) limita la potencia estadística en subgrupos.
- Dependencia de la API pública de Kalshi y de la disponibilidad de cotizaciones bilaterales en el momento del pronóstico.

## Enlaces

- Hugging Face: https://huggingface.co/swaphk/augurium
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- arXiv 2505.17989: https://arxiv.org/abs/2505.17989
- arXiv 2502.05253: https://arxiv.org/abs/2502.05253
- arXiv 2510.07920: https://arxiv.org/abs/2510.07920
