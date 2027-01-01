# TavernCompass/bg-recruit-lines

## Resumen
TavernCompass-bg-recruit-lines es un repositorio de 18 redes neuronales de aproximadamente 7 millones de parámetros cada una, publicadas por TavernCompass el 29 de diciembre de 2026. Todas proceden de los experimentos de ablación realizados para desarrollar TavernCompass-BG1, un agente entrenado con refuerzo por aprendizaje (PPO) para el modo Battlegrounds de Hearthstone, un juego auto-battler de cartas.

El repositorio reúne tanto las variantes que mejoraron el rendimiento (por ejemplo, `lambda-0.9`, con un placement medio de 1.833 en lobbies simulados frente a 1.899 del control `baseline`) como las que se descartaron o no aportaron ganancias (`turn-discount`, `board-growth-reward`, `guide-adaptive-reward`). Su publicidad responde a una motivación explícita: publicar los pesos de ideas fallidas para que otros investigadores no repitan los mismos costes de entrenamiento y puedan verificar si se abandonaron demasiado pronto. Cada carpeta incluye su propio `model.safetensors`, `config.json` con la forma y los ajustes de entrenamiento, y en la mayoría de los casos `training_log.jsonl`.

La evaluación se realiza mediante 4096 lobbies simulados por red, con métricas de placement medio en entornos `fair` y `hard` (error estándar entre 0.01 y 0.02, menor es mejor). El repositorio ocupa 0.9 GB y las redes están pensadas para investigar en el dominio de auto-battlers y refuerzo por aprendizaje, no para uso generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de ~7M parámetros; una variante, `looped-layers`, usa un transformer con capas en bucle) |
| Parametros totales | Aproximadamente 7M por red (18 redes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (PyTorch; `model.safetensors` y `config.json`) |

## Arquitectura y entrenamiento
Las redes se entrenan con PPO (Proximal Policy Optimization) y tienen aproximadamente 7 millones de parámetros. Una de las variantes (`looped-layers`) implementa un transformer con capas en bucle, donde cada capa se recorre dos veces y el segundo pase, inicializado en cero, permaneció prácticamente sin usar. El entrenamiento parte de `mixed-opponents`, una red de referencia entrenada hasta la ronda 416, y se prolonga hasta la ronda 576 en la mayoría de las ramas, con 524.288 decisiones por ronda. Las redes posteriores parten de TavernCompass-BG1-7M v1.0 para 160 rondas más.

Entre los cambios experimentados figuran variaciones del factor lambda de GAE (0.9 frente a 0.99), bonificaciones por primer puesto, información extra en la entrada (cartas en mano, cartas futuras, palabras clave, resultado del último combate), escaleras de oponentes, castigo por descuento de crédito al fin de turno, destilación de selección de objetivos de buff, guías de juego con distintos esquemas de recompensa, práctica forzada de familias de cartas, rejugado de posiciones difíciles y recompensa por crecimiento del tablero. Una variante, `no-mechs`, elimina la tribu de Mechas, que el agente jugaba casi siempre.

Algunos resultados: `lambda-0.9` mejoró en las cuatro evaluaciones (fair 1.833 frente a 1.899 del control `baseline`) y fue adoptado como punto de partida de las ejecuciones largas; `turn-discount` midió una señal 1.6 veces más clara pero empeoró al prolongarse el entrenamiento (fair 2.111, hard 3.355); `board-growth-reward` produjo tableros un 40-50% más grandes y peores posiciones desde cualquier turno en que tomaba el control (fair 1.915, hard 3.036).

## Capacidades
- Jugar a Battlegrounds de Hearthstone como agente de decisión, con selección de línea de reclutamiento y gestión de tablero.
- Política entrenada con PPO para auto-battlers y entornos de decisión secuencial.
- Entrada con información adicional en las variantes `extra-facts`: cartas en mano, cartas próximas, palabras clave salientes y resultado del combate anterior.
- Evaluación cuantificada en los modos `fair` y `hard` sobre 4096 lobbies simulados por red.
- Capacidades multilingües limitadas a los metadatos y documentación en inglés y chino; no es un modelo de lenguaje generativo.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible.

## Casos de uso
- Investigación en refuerzo por aprendizaje: usar las 18 redes y sus métricas de placement para reproducir ablaciones de PPO y validar qué cambios funcionan y cuáles no.
- Diseño de agentes para auto-battlers: partir de `lambda-0.9` o de TavernCompass-BG1-7M v1.0 como política base y reentrenar sobre entornos similares.
- Análisis de señal de recompensa y descuento de crédito: comparar `turn-discount` con su control para estudiar cómo el desvío de crédito afecta a la convergencia.
- Aprendizaje por imitación o destilación: examinar `buff-target-teacher` para comprobar cómo transferir una política de selección de objetivos desde la búsqueda en motor a una red compacta.
- Recompensas auxiliares y shaping: evaluar `board-growth-reward` y `first-place-bonus` como estudios de caso sobre objetivos mal alineados con el placement final.
- Rejugado y currículo: reproducir `replay-hard-positions` y `replay-any-positions` para estudiar el impacto de reentrenar sobre posiciones difíciles.
- Publicaciones sobre resultados negativos: usar `no-mechs`, `forced-practice` y la familia `guide-*` como evidencia empírica de que ciertas intervenciones empeoran la política.

## Benchmarks y rendimiento
Las métricas publicadas son de placement medio en 4096 lobbies simulados por red (error estándar 0.01-0.02; menor es mejor). `fair` y `hard` corresponden a adversarios de fuerza estándar y reforzada.

| Red | Desde | Rondas | Resultado | fair | hard |
|---|---|---|---|---|---|
| `mixed-opponents` | — | 416 | inicio | 2.016 | 3.060 |
| `baseline` | `mixed-opponents` | 576 | control | 1.899 | 2.994 |
| `lambda-0.9` | `mixed-opponents` | 576 | adoptado | 1.833 | 2.961 |
| `first-place-bonus` | `mixed-opponents` | 576 | usado | 1.926 | 3.047 |
| `extra-facts` | `mixed-opponents` | 576 | mantenido | 1.930 | 3.001 |
| `opponent-ladder` | `mixed-opponents` | 576 | sin ganancia | 1.852 | 2.902 |
| `turn-discount` | `mixed-opponents` | 521 | descartado | 2.111 | 3.355 |
| `buff-target-teacher` | `mixed-opponents` | 576 | sin ganancia | 1.917 | 3.069 |
| `guide-placement-only` | `mixed-opponents` | 576 | descartado | 1.886 | 2.963 |
| `guide-fixed-reward` | `mixed-opponents` | 576 | descartado | 1.913 | 3.001 |
| `guide-adaptive-reward` | `mixed-opponents` | 576 | descartado | 1.914 | 3.041 |
| `looped-layers` | `lambda-0.9`, con texto de cartas | 960 | sin ganancia | 1.717 | 2.715 |
| `forced-practice` | `lambda-0.9`, con texto de cartas | 320 | descartado | 1.841 | 2.939 |
| `continued-baseline` | TavernCompass-BG1-7M v1.0 | 160 | control | 1.716 | 2.689 |
| `replay-hard-positions` | TavernCompass-BG1-7M v1.0 | 160 | sin ganancia | 1.659 | 2.659 |
| `replay-any-positions` | TavernCompass-BG1-7M v1.0 | 160 | sin ganancia | 1.714 | 2.752 |
| `no-mechs` | TavernCompass-BG1-7M v1.0 | 160 | descartado | 1.686 | 2.691 |
| `board-growth-reward` | TavernCompass-BG1-7M v1.0 | 160 | descartado | 1.915 | 3.036 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la información disponible.

## Requisitos de hardware
- No requiere GPU dedicada: cada red tiene aproximadamente 7M de parámetros, con pesos en safetensors de PyTorch.
- El repositorio completo ocupa 0.9 GB; cada carpeta individual tiene un tamaño muy inferior.
- Inferencia viable en CPU y en GPU de consumo (RTX 4090 o inferiores) sin restricciones aparentes, aunque no se publican cifras de latencia ni throughput.
- Opciones de despliegue: PyTorch nativo; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes de auto-battlers con PPO; no se dispone de referencias a otras implementaciones como BottyHearthstone o similares).

## Limitaciones y advertencias
- No es un modelo de lenguaje general: no genera texto abierto ni responde a instrucciones conversacionales; es una política de decisión entrenada para un entorno concreto (Battlegrounds).
- Sesgo de dominio y de tribu: la variante `no-mechs` muestra que el agente jugaba casi siempre la tribu de Mechas; el rendimiento puede degradarse fuera de esa tribu o de los lobbies simulados.
- Riesgo de sobreajuste al simulador: los resultados provienen de 4096 lobbies simulados; no hay evidencia publicada de rendimiento en partidas reales.
- Riesgo de alucinación: no aplica en el sentido habitual; sin embargo, la red puede producir decisiones de baja calidad en posiciones fuera de la distribución de entrenamiento.
- Licencia AGPL-3.0: impone obligaciones copyleft, incluidas la distribución del código fuente derivado y la exposición de modificaciones a usuarios de servicios en red; comprobar compatibilidad antes de uso comercial cerrado.
- Varias redes están marcadas como descartadas o sin ganancia; no se recomienda su uso directo en producción.
- Idiomas soportados limitados a en/zh en la documentación; no hay interfaz en castellano.
- No se publican datos de seguridad, robustez ni comportamiento frente a adversarios no simulados.

## Enlaces
- Hugging Face: https://huggingface.co/TavernCompass/bg-recruit-lines
- TavernCompass-BG1-18M: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- TavernCompass-BG1-7M: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Repositorio del proyecto: https://github.com/lihan3238/TavernCompass
- README en chino: https://huggingface.co/TavernCompass/bg-recruit-lines/blob/main/README_zh.md
