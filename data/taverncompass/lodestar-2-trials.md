# TavernCompass/Lodestar-2-Trials

## Resumen

Lodestar-2-Trials es un conjunto de nueve entrenamientos cortos de redes de refuerzo (PPO) desarrolladas por TavernCompass para el minijuego Battlegrounds de Hearthstone. El paquete no es un modelo de un solo uso, sino un banco de ablaciones y controles pensado para continuar entrenando desde cada punto de parada: cada carpeta incluye los pesos, el estado del optimizador y las versiones anteriores del adversario propio.

Cada entrenamiento parte de pesos aleatorios y cubre 160 rondas, unos 84 millones de decisiones, en aproximadamente 1,7 horas de una RTX 5060 Ti. La red base tiene alrededor de 7 millones de parametros, segun la tarjeta relacionada Lodestar-2-7M, y el repo ocupa 5,1 GB. Se incluye una plataforma en `fair` y `hard` sobre el dataset publico Top4Bench, con metricas de "media de plazas" (menor es mejor), y ensayos como `own-tribes` (adoptado) o `skip-certain` (aceleracion de un 7% por ronda), ademas de resultados negativos como `cards-first`.

Es relevante ahora porque documenta un proceso de ablacion reproducible, con dispersion inter-semilla de 0,063 plazas, y porque expone un caso de estudio de RL aplicado a videojuegos complejos: aprendizaje por refuerzo con auto-juego, recompensas conformadas y completados en un solo dia de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la tarjeta; es una red neuronal de politica-valor para RL) |
| Parametros totales | Aprox. 7M (segun Lodestar-2-7M, tarjeta enlazada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (en la metadata y documentacion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo es un agente de aprendizaje por refuerzo (pipeline_tag: reinforcement-learning) entrenado con PPO sobre el juego Battlegrounds de Hearthstone. La arquitectura concreta se describe en la tarjeta de Lodestar-2-7M, que no se reproduce aqui. Cada prueba parte de pesos aleatorios y se entrena durante 160 rondas, unos 84 millones de decisiones, generando datos de auto-juego.

No hay etapa de instruccion, RLHF ni DPO en el sentido de modelos de lenguaje: el entrenamiento es puramente RL sobre el entorno del juego. Las variantes exploran cambiar la distribucion de oponentes (`own-tribes`, tribus presentes en lobby), omitir politicas en pasos de alta certeza (`skip-certain`, `--sure 0.99`, con un 7% de aceleracion por ronda y un 12% de mejora de aprendizaje frente al 15% solicitado), o pretraining de efecto de cartas antes de entrenar la politica (`cards-first`, resultado negativo).

## Capacidades

- Jugar partidas auto-battler de Hearthstone Battlegrounds mediante politica de refuerzo.
- Aprendizaje automatico por refuerzo con estado del optimizador y self-play.
- Evaluacion sobre conjuntos publicos (`Top4Bench`, 8192 partidas por modo).
- Metricas calibradas en modos `fair` y `hard`.
- Capacidad documental multilingue en las tarjetas (ingles y chino).
- Reanudacion de entrenamiento desde checkpoints (`--init resume`, `--wean`, `--kin`).
- No dispone de capacidades de vision, audio, codigo generativo ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en RL de juego: continuar experimentos desde `own-tribes-1` para estudiar la convergencia de politicas en entornos de informacion imperfecta.
- Reproduccion de ablaciones: comparar las cinco semillas de control contra variantes bajo protocolos identicos en Top4Bench, con dispersion esperada de 0,063 plazas.
- Optimizacion de rendimiento de entrenamiento: reutilizar `skip-certain` para reducir coste por ronda (7% en la tarjeta).
- Desarrollo de agentes auto-battler: integrar los pesos como oponente o politica inicial en un harness de auto-juego.
- Estudio de resultados negativos: analizar por que `cards-first` no generaliza y disenar curriculos alternativos.
- Benchmarking de motores de juego: usar las 8192 partidas del conjunto publico para validar cambios de motor o interfaz.

## Benchmarks y rendimiento

Resultados de la tarjeta sobre Top4Bench publico (media de plaza, menor es mejor) y sobre la plata de evaluacion `fair`/`hard`:

| Carpeta | then | fair | hard | start | taken | now |
|---|---:|---:|---:|---:|---:|---:|
| control-1 | −0,002 | 2,909 | 4,348 | 5,634 | 2,920 | +0,030 |
| control-2 | −0,074 | 2,965 | 4,463 | 5,626 | 2,958 | −0,056 |
| control-3 | +0,036 | 2,903 | 4,395 | 5,598 | 2,899 | +0,010 |
| control-4 | +0,085 | 2,851 | 4,304 | 5,578 | 2,887 | +0,080 |
| control-5 | −0,045 | 2,970 | 4,475 | 5,590 | 2,940 | −0,064 |
| own-tribes-1 | +0,029 | 2,911 | 4,395 | 5,571 | 2,917 | +0,006 |
| skip-certain-1 | +0,025 | 2,932 | 4,391 | 5,592 | 2,903 | −0,003 |
| skip-certain-2 | +0,077 | 2,875 | 4,338 | 5,582 | 2,899 | +0,052 |
| cards-first | −0,091 | 3,015 | 4,523 | 5,626 | 2,973 | −0,111 |

La dispersion entre las cinco semillas de control es de 0,063 plazas en la evaluacion y 0,061 en el conjunto publico. Las mejoras inferiores al doble de esa desviacion tienen poco poder estadistico.

## Requisitos de hardware

- Inferencia: carga en CPU y GPU de gama consumidora; el tamano de repo (5,1 GB) incluye nueve entrenamientos completos con optimizadores, pero la red base es de aprox. 7M de parametros.
- Entrenamiento de referencia: 1 RTX 5060 Ti, 160 rondas y unos 84 millones de decisiones en ~1,7 horas.
- Opciones de despliegue: no disponible; el pipeline es `reinforcement-learning` en PyTorch y se ejecuta mediante el codigo de TavernCompass (`tcai.ppo`,`tcai.pull`, `tcai.human`).
- Latencia y throughput: no disponibles numericamente fuera del tiempo de entrenamiento indicado.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de igual categoria (agentes RL para Battlegrounds con pesos y ablaciones abiertos) en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte componente aleatorio: variacion entre semillas de 0,063 plazas; las diferencias pequenas entre ensayos no son significativas.
- Rendimiento modesto: el mejor ensayo queda en torno a 2,85–2,93 plazas medias en `fair` y 4,3–4,5 en `hard`, lejos de un rendimiento experto.
- `cards-first` muestra olvido de conocimiento previo y peor rendimiento, lo que limita ese enfoque.
- Los entrenamientos se hicieron con un motor anterior al 2027-01-02; los resultados pueden no ser comparables sin un control del mismo codigo.
- Licencia AGPL-3.0: cualquier producto derivado publicado o servido como servicio debe permanecer abierto.
- Nombres y textos de cartas son © Blizzard Entertainment; no afiliado a Blizzard ni NetEase, con riesgos legales asociados al uso comercial.
- Sin soporte de contexto, idiomas generativos ni tool calling; es exclusivamente un agente de juego.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/Lodestar-2-Trials
- Tarjeta de referencia Lodestar-2-7M: https://huggingface.co/TavernCompass/Lodestar-2-7M
- Dataset Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Repositorio TavernCompass: https://github.com/lihan3238/TavernCompass
- Log de experimentos: https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Experimentos de tribus: https://github.com/lihan3238/TavernCompass/blob/main/ai/experiments/kin.md
- Experimentos de cartas primero: https://github.com/lihan3238/TavernCompass/blob/main/ai/experiments/cards-first.md
- Pull request de `skip-certain`: https://github.com/lihan3238/TavernCompass/pull/2
- Issue de propuesta de compound: https://github.com/lihan3238/TavernCompass/issues/1
- Hilo "Train with us": https://github.com/lihan3238/TavernCompass/issues/5
- Guia de AI: https://github.com/lihan3238/TavernCompass/blob/main/ai/README.md
