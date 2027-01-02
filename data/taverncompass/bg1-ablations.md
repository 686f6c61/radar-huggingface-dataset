# TavernCompass/BG1-Ablations

## Resumen

BG1-Ablations es un paquete de 18 redes neuronales de aproximadamente 7 millones de parametros cada una, publicadas por TavernCompass como resultado de los experimentos de ablacion previos al modelo BG1-18M. Todas las redes estan entrenadas mediante aprendizaje por refuerzo (PPO) para jugar a Battlegrounds, el modo auto-battler de Hearthstone, y se presentan como un conjunto de resultados positivos y negativos: pesos de ideas que funcionaron, que no aportaron nada o que se descartaron.

El valor del repositorio es metodologico antes que de rendimiento. Incluye controles explicitos para cada grupo experimental y evalua todas las redes sobre los mismos 4096 lobbies simulados, con un error estandar de 0,01 a 0,02 puestos, lo que permite comparar variantes con rigor. El autor documenta tambien redes de lineas abandonadas (recompensas por guia escrita, descuento por turno, recompensa por crecimiento de tablero), algo poco habitual en publicaciones de modelos.

Cada red se distribuye en su propia carpeta con `model.safetensors`, `config.json` y, en la mayoria de casos, `training_log.jsonl`. Son pesos de investigacion ligados a un commit concreto del codigo del proyecto (`c9ea5d1`, de 2026-12-29): con versiones posteriores del codigo no cargan, y para continuar el entrenamiento el autor remite a BG1-7M o BG1-18M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para politica de agente en juego (tipo exacto no disponible; una variante es un transformer con capas en bucle) |
| Parametros totales | ~7M por red (18 redes, ~0,9 GB el repositorio completo) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors` por carpeta), libreria PyTorch |

## Arquitectura y entrenamiento

Las redes son politicas de agente para Battlegrounds entrenadas con PPO. La model card remite a la ficha de BG1-7M para la descripcion de la arquitectura, las observaciones de entrada y el procedimiento de entrenamiento, y no detalla esos puntos en este repositorio. La unica variante arquitectonica descrita es `looped-layers`, un transformer en el que cada capa se recorre dos veces, con el peso de la segunda pasada inicializado a cero; ese segundo paso quedo practicamente sin usar.

El entrenamiento se mide en rondas de 524.288 decisiones. El punto de partida (`mixed-opponents`, ronda 416) entrena la mitad de las mesas contra si misma y versiones pasadas, y la mitad contra asientos que replican tableros de jugadores reales. Las configuraciones de recompensa exploradas incluyen un lambda de 0,9 para valores y ventajas en lugar de 0,99 (la unica adopcion clara del grupo, con mejora en los cuatro examenes), bonificacion al primer puesto, descuento por turno, recompensa por crecimiento de tablero y recompensas por seguir una guia escrita. Tambien se probaron entradas adicionales (cartas en mano, cartas por llegar, palabras clave por perder, resultado del ultimo combate) y curricula de oponentes de distinta fuerza.

## Capacidades

- Juego de Battlegrounds en entorno simulado: seleccion de acciones por decision dentro de un auto-battler de 8 asientos.
- Politica de agente entrenada por RL (PPO) con observaciones estructuradas del estado de la partida.
- Variantes con entradas enriquecidas (`extra-facts`) que anaden informacion de mano, cartas futuras y resultado del ultimo combate.
- Variantes con aprendizaje de subobjetivos: eleccion de objetivo de buff imitando al motor (`buff-target-teacher`) y practica forzada de familias de cartas (`forced-practice`).
- Evaluacion reproducible sobre 4096 lobbies simulados en dos regimenes de dificultad (`fair` y `hard`).
- Registros de entrenamiento (`training_log.jsonl`) para auditar curvas de aprendizaje.
- No dispone de generacion de texto, codigo, vision, audio, tool calling ni capacidad conversacional: es un modelo de politica, no un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: servir de linea base y conjunto de controles para estudiar que cambios de recompensa, observacion o arquitectura afectan de verdad a una politica en un entorno de decision secuencial complejo.
- Reproduccion de resultados negativos: comparar una idea propia contra una red de este repositorio entrenada con la misma configuracion y evaluada sobre los mismos 4096 lobbies, evitando repetir experimentos ya documentados.
- Estudio de recompensas alternativas: analizar como la recompensa por crecimiento de tablero produce tableros un 40-50 % mayores con peor puesto, o como una guia escrita se elude si no se refuerza de forma adaptativa.
- Analisis de atribucion de credito en entornos por turnos: el caso `turn-discount` (senal 1,6 veces mas clara pero rendimiento que empeora con el entrenamiento) es un material de estudio concreto sobre el efecto del descuento temporal.
- Desarrollo de bots de auto-battler: las redes con mejor puesto (por ejemplo `replay-hard-positions`, 1,659 en `fair` y 2,659 en `hard`) sirven como referencia de rendimiento alcanzable con ~7M de parametros.
- Docencia y divulgacion: un conjunto de pesos pequeno (~7M parametros, repo de 0,9 GB) con controles y registro de entrenamiento es facil de inspeccionar en un curso de RL aplicado a juegos.
- Auditoria de experimentos: `training_log.jsonl` y `config.json` permiten reconstruir hiperparametros y comprobar si un resultado es atribuible a un cambio o al ruido de entrenamiento (hasta 0,03 puestos entre dos entrenamientos identicos).

## Benchmarks y rendimiento

Metrica: puesto medio (mean placement) sobre 4096 lobbies simulados, los mismos para todas las redes. Error estandar de 0,01 a 0,02. Menor es mejor.

| Red | Desde | Rondas | Resultado | fair | hard |
|---|---|---|---|---|---|
| mixed-opponents | — | 416 | inicio | 2,016 | 3,060 |
| baseline | mixed-opponents | 576 | control | 1,899 | 2,994 |
| lambda-0.9 | mixed-opponents | 576 | adoptada | 1,833 | 2,961 |
| first-place-bonus | mixed-opponents | 576 | usada un tiempo | 1,926 | 3,047 |
| extra-facts | mixed-opponents | 576 | conservada | 1,930 | 3,001 |
| opponent-ladder | mixed-opponents | 576 | sin ganancia | 1,852 | 2,902 |
| turn-discount | mixed-opponents | 521 | descartada | 2,111 | 3,355 |
| buff-target-teacher | mixed-opponents | 576 | sin ganancia | 1,917 | 3,069 |
| guide-placement-only | mixed-opponents | 576 | descartada | 1,886 | 2,963 |
| guide-fixed-reward | mixed-opponents | 576 | descartada | 1,913 | 3,001 |
| guide-adaptive-reward | mixed-opponents | 576 | descartada | 1,914 | 3,041 |
| looped-layers | lambda-0.9 (+ texto de cartas) | 960 | sin ganancia | 1,717 | 2,715 |
| forced-practice | lambda-0.9 (+ texto de cartas) | 320 | descartada | 1,841 | 2,939 |
| continued-baseline | BG1-7M v1.0 | 160 | control | 1,716 | 2,689 |
| replay-hard-positions | BG1-7M v1.0 | 160 | sin ganancia | 1,659 | 2,659 |
| replay-any-positions | BG1-7M v1.0 | 160 | sin ganancia | 1,714 | 2,752 |
| no-mechs | BG1-7M v1.0 | 160 | descartada | 1,686 | 2,691 |
| board-growth-reward | BG1-7M v1.0 | 160 | descartada | 1,915 | 3,036 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la unica metrica reportada es el puesto medio en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~7M de parametros en fp32, los pesos ocupan del orden de 28 MB por red, por lo que la política cabezal mas el entorno de simulacion caben en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte CUDA puede ejecutar la inferencia; el cuello de botella es la simulacion de 4096 lobbies, no el modelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM (la model card no publica cifras).
- Opciones de despliegue: PyTorch con el codigo del repositorio del proyecto en el commit `c9ea5d1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y las redes no cargan con versiones posteriores del codigo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BG1-Ablations (este) | ~7M por red, 18 redes | no disponible | puesto medio 1,659-2,111 (`fair`) segun la red | AGPL-3.0 | Hugging Face, 49 descargas, 12 likes |
| BG1-7M | ~7M | no disponible | referencia v1.0 usada como control (`continued-baseline`: 1,716 fair / 2,689 hard) | no disponible en la informacion | Hugging Face (TavernCompass/BG1-7M) |
| BG1-18M | ~18M | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (TavernCompass/BG1-18M) |

No se dispone de otros modelos comparables de auto-battler publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Las redes no cargan con el codigo actual del proyecto: estan ligadas al commit `c9ea5d1` (2026-12-29) y requieren esa version del entorno. Para continuar el entrenamiento con codigo mas reciente hay que partir de BG1-7M o BG1-18M.
- Varias redes son resultados negativos o lineas descartadas y rinden peor que sus controles (por ejemplo `turn-discount`, 2,111 en `fair` frente a 1,899 de `baseline`). No deben usarse como politica final sin comprobar su puesto.
- El ruido de entrenamiento es apreciable: dos entrenamientos con identicos ajustes difieren hasta 0,03 puestos, por lo que diferencias menores no son concluyentes.
- La evaluacion se realiza en lobbies simulados, no en juego real; no hay datos de rendimiento contra jugadores humanos.
- Una red descarta explicitamente la tribu Mechs durante el entrenamiento (`no-mechs`), lo que sesga su comportamiento.
- Riesgo de alucinacion no aplica: no es un modelo generativo de lenguaje ni responde a instrucciones.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el codigo derivado y su distribucion en red; hay que revisar la compatibilidad antes de integrarlo en productos propietarios.
- Soporte de idiomas limitado a ``en`` y ``zh`` segun las etiquetas; la propia politica no procesa lenguaje natural salvo en variantes que incluyen texto de cartas.
- Repositorio pequeno en adopcion (49 descargas, 12 likes) y sin documentacion completa de arquitectura en esta ficha: los detalles estan en la model card de BG1-7M.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/BG1-Ablations
- BG1-18M: https://huggingface.co/TavernCompass/BG1-18M
- BG1-7M: https://huggingface.co/TavernCompass/BG1-7M
- README en chino: https://huggingface.co/TavernCompass/BG1-Ablations/blob/main/README_zh.md
- Repositorio del proyecto (commit de referencia `c9ea5d1`, 2026-12-29): no disponible en la informacion
