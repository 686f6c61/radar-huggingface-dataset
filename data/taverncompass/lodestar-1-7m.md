# TavernCompass/Lodestar-1-7M

## Resumen

Lodestar-1-7M es una red neuronal transformer de 7,2 millones de parámetros desarrollada por TavernCompass para jugar la fase de reclutamiento (*recruit phase*) de Hearthstone Battlegrounds. A partir de la información que un jugador puede ver legítimamente (hasta 50 entidades: jugador, tablero, mano, taberna, opciones y rivales, incluido el texto de cada carta), el modelo puntúa cada una de las 245 acciones legales y predice la probabilidad de terminar en cada uno de los ocho puestos finales.

Es el miembro pequeño de la primera generación de Lodestar: dos quintas partes del tamaño de Lodestar-1-18M, pero entrenado durante el mismo número de rondas (960 rondas de PPO, unos 504 millones de decisiones). Su relevancia radica en que demuestra que un modelo de apenas 7,2 M de parámetros, entrenado en un simulador con aprendizaje por refuerzo, puede superar ampliamente a un bot programado a mano (índice de 68,8 frente a 25,0 en Top4Bench) en un juego de estrategia complejo y parcialmente observable.

El modelo está pensado como asesor y objeto de estudio, no como base para construir bots automatizados. Los pesos se distribuyen en formato PyTorch/safetensors bajo licencia AGPL-3.0, con soporte declarado para inglés y chino en las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de anchura, 6 capas, 8 cabezas de atencion) |
| Parametros totales | 7,2 M segun la model card (19.273.122 segun los metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de hasta 50 entidades) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (etiquetas del repositorio) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch / safetensors |
| Salidas | Puntuacion para cada una de 245 acciones y probabilidad de cada uno de los 8 puestos finales |
| Version del juego | 260747 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Lodestar-1-7M es un transformer de 6 capas con anchura 256 y 8 cabezas de atención. Recibe como entrada hasta 50 entidades que representan el estado observable del juego (el jugador, el tablero, la mano, la taberna, las opciones disponibles y los rivales, con el texto de cada carta) y produce dos cabezas de salida: una puntuación por cada una de las 245 acciones legales y una distribución de probabilidad sobre los ocho puestos finales. El entrenamiento utilizó PPO (Proximal Policy Optimization) con una función de valor sobre los ocho puestos y el optimizador Muon para las capas ocultas.

El entrenamiento se realizó en un simulador con 960 rondas de 524.288 decisiones cada una (aproximadamente 504 millones de decisiones en total). La mitad de las plazas se jugaban contra sí mismo y contra versiones anteriores del modelo, y la otra mitad contra plazas que reproducen tableros de jugadores reales. La model card indica unas 12 horas de entrenamiento en una RTX 5060 Ti, tras ejecuciones previas más cortas. La etiqueta `v1.1` corresponde al código a partir de 2027-01-02; `v1.0` es la misma red para el commit `c9ea5d1`. Durante el entrenamiento se aplicó una ayuda programada (`tactics` en `config.json`) que refuerza la subida de nivel a tiempo, el refresco, el gasto correcto de oro y el ahorro; los conjuntos `Barehand` y de escalera se evalúan sin esa ayuda.

## Capacidades

- Evaluación de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntúa cada una de las 245 acciones legales.
- Predicción de la distribución de puestos finales (ocho clases) a partir del estado observable.
- Procesamiento de hasta 50 entidades con texto de cartas como entrada estructurada.
- Aprendizaje por refuerzo con función de valor sobre el puesto final, orientado a maximizar la clasificación.
- Integración con el entorno de simulación y entrenamiento de TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`).
- Soporte de continuación del entrenamiento con PPO sobre partidas reales propias.
- No soporta generación de texto libre ni tool calling; su dominio es exclusivamente el juego.

## Casos de uso

- Asesor en directo para jugadores humanos: el motor genera la entrada desde la partida y el modelo devuelve la puntuación de cada acción disponible, útil como recomendador de jugadas en la fase de reclutamiento.
- Análisis post-partida: registrando los estados y las salidas de cada decisión se pueden señalar errores de reclutamiento y comparar la puntuación del modelo con la acción ejecutada.
- Estudio académico de RL en juegos parcialmente observables: el modelo y su registro de entrenamiento (`training_log.jsonl`) sirven como referencia reproducible de PPO con recompensa basada en el puesto final.
- Evaluación de decisiones bajo incertidumbre: la distribución sobre los ocho puestos permite analizar cómo penaliza el modelo acciones arriesgadas frente a jugadas estables.
- Investigación de generalización a parches: los conjuntos `New patch`, `Takeover` y `Off-meta` de Top4Bench permiten medir cuánto se degrada el modelo cuando cambian las cartas o el meta.
- Base para entrenamiento adicional: el script `tcai.ppo --init` permite partir de estos pesos para estudiar variantes con datos propios.
- Comparación con bot programado: sirve como punto de referencia cuantitativo (índice 68,8 frente a 25,0 del bot de guiones del motor) en experimentos de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor en Top4Bench (conjunto de test de 2027-01-02). La métrica es "Points (100: siempre primero; 0: siempre último)" y no está verificada de forma independiente.

| Conjunto | Índice | Elo | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Lodestar-1-7M | 68,8 | 1629 | 82,2 | 61,8 | 41,0 | 78,1 | 80,7 | 69,2 |

Referencia aportada por el autor: el bot programado del motor obtiene 25,0 en el mismo índice. La model card advierte de que hasta 70 de las 650 plazas del conjunto de test fueron tableros contra los que entrenó el modelo, sin que se haya observado ganancia por ello. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 7,2 M de parámetros en fp32 los pesos ocupan unos 29 MB, por lo que la VRAM vendrá determinada por el entorno del simulador y el estado de juego, no por el modelo.
- GPU recomendadas: el autor indica que el entrenamiento completo (960 rondas, unos 504 millones de decisiones) se realizó en aproximadamente 12 horas sobre una RTX 5060 Ti. Para inferencia, cualquier GPU consumer reciente es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos GB de VRAM, incluidas soluciones integradas para inferencia puntual.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; la ejecución se hace a través del código del proyecto TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`) con PyTorch y el motor de simulación compilado (`ARENA`).
- Latencia y throughput: no publicados. La evaluación completa sobre Top4Bench requiere descargar el conjunto de test y ejecutar `tcai.exam` con el motor del juego.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Índice Top4Bench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Lodestar-1-7M | 7,2 M | Battlegrounds, fase de reclutamiento | 68,8 | AGPL-3.0 | Hugging Face |
| Lodestar-1-18M | ~18 M | Battlegrounds, fase de reclutamiento | No disponible en la información proporcionada | AGPL-3.0 (según el proyecto) | Hugging Face |
| Bot programado del motor | No aplica | Battlegrounds | 25,0 | Código abierto del proyecto | Incluido en TavernCompass |

No se han encontrado en la información disponible otros modelos comparables de la misma categoría (agentes de IA para Hearthstone Battlegrounds entrenados con RL). Lodestar-1-7M es, según la model card, el miembro pequeño de la primera generación de Lodestar, entrenado durante el mismo número de rondas que Lodestar-1-18M pero con dos quintas partes del tamaño.

## Limitaciones y advertencias

- Se entrenó con ayuda programada: parte de sus resultados incluyen sesgos hacia subir de nivel a tiempo, refrescar, gastar bien el oro y ahorrar. Solo `Barehand` y el conjunto de escalera se evalúan sin esa ayuda.
- Estilo de juego rígido: con Mechas en el lobby termina como Mechas en el 96 % de las partidas y sube de nivel más tarde que los jugadores humanos.
- Conocimiento limitado a una única versión del juego (260747).
- Riesgo de sobreajuste al meta de entrenamiento: los conjuntos `Takeover`, `Elite` y `Off-meta` muestran caídas notables (41,0 y 61,8 en los dos primeros) frente a `Standard` (82,2).
- Posible filtración parcial de datos de test: hasta 70 de las 650 plazas de Top4Bench estuvieron en los tableros de entrenamiento, aunque el autor afirma no haber detectado ganancia por ello.
- Uso previsto como asesor y objeto de estudio; la model card pide explícitamente no construir bots con el modelo.
- Licencia AGPL-3.0, igual que el código del proyecto: las obras derivadas y publicadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial y la integración en productos propietarios.
- Los resultados de benchmarks están marcados como no verificados en el `model-index`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TavernCompass/Lodestar-1-7M
- Repositorio de código TavernCompass: https://github.com/lihan3238/TavernCompass
- Experimento de entrenamiento (issues): https://github.com/lihan3238/TavernCompass/issues/5
- Registro de experimentos (EXPERIMENTS.md): https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Ablaciones de Lodestar-1: https://huggingface.co/TavernCompass/Lodestar-1-Ablations
- Conjunto de datos Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Espacio y tabla de clasificación Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
