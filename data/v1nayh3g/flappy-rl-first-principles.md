# v1nayh3g/flappy-rl-first-principles

## Resumen

`flappy-rl-first-principles` no es un modelo de lenguaje, sino un conjunto de checkpoints de aprendizaje por refuerzo tabular para el entorno Flappy Bird, desarrollado por el autor v1nayh3g en el marco de un proyecto de la asignatura CS 654 Reinforcement Learning. El repositorio contiene los pesos y datos de un agente basado en Tile-Coded SARSA(λ) implementado íntegramente en NumPy, sin redes neuronales ni frameworks de deep learning, y entrenado sobre un entorno Gymnasium propio con física determinista.

El problema que aborda es doble: por un lado, demostrar que un agente tabular clásico (Sutton & Barto) puede superar a heurísticas codificadas a mano y a variantes de Q-learning tabular en Flappy Bird; por otro, explicar desde primeros principios por qué las aproximaciones naíf fallan. La model card documenta cuatro modos de fallo (la "trampa del aleteo de 45 px", el sesgo silencioso de costeo, el fallo de las trazas de elegibilidad aisladas y la maldición de la dimensionalidad) y cómo dos correcciones de manual —tile coding asimétrico y trazas de elegibilidad con reemplazo— los resuelven.

La relevancia actual es pedagógica y de referencia: el repositorio ofrece checkpoints reproducibles, resultados estadísticos sobre 10 semillas y una demo interactiva en el navegador. No es un modelo generativo ni procesa lenguaje; su utilidad está en la docencia de RL, la comparación de algoritmos tabulares y la evaluación de funciones de recompensa y representaciones de estado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aprendizaje por refuerzo tabular con tile coding asimétrico (8 rejillas solapadas) y trazas de elegibilidad con reemplazo; SARSA(λ) on-policy |
| Parámetros totales | Aproximadamente 4.000 parámetros (4,0k), frente a 12,2k de la variante tabular 4D expandida |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; el estado es un vector de características de la física del juego) |
| Tipos de cuantización | No disponible (pesos numéricos en NumPy; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | No disponible en la información proporcionada (librería `numpy`; el repositorio figura con 0.0 GB de tamaño) |

## Arquitectura y entrenamiento

El agente es un SARSA(λ) on-policy con aproximación de función mediante tile coding. El estado se discretiza en varias características físicas (posición vertical relativa al hueco, velocidad, distancia al siguiente tubo y, en la variante expandida, el hueco siguiente), y cada característica se proyecta sobre 8 rejillas desplazadas y solapadas, lo que proporciona generalización entre estados vecinos sin redes neuronales. Las trazas de elegibilidad con reemplazo (λ = 0,85) asignan crédito a las acciones recientes, y la actualización se realiza en NumPy puro, en CPU.

El entorno Gymnasium emplea física determinista con `FLAP_VEL = -9`, `GRAVITY = 1`, `GAP = 100` y `BIRD_R = 12`. El entrenamiento se realizó con 2.000 episodios para la configuración Tile SARSA(λ) (frente a 5.000 del baseline tabular Q), y la evaluación se hizo de forma greedy sobre 20 niveles no vistos (semillas 10.000–10.019, tope de 59 tubos) y 20 niveles de resistencia (semillas 20.000–20.019, tope de 299 tubos). El proyecto incluye un análisis de ablación que compara Q-learning tabular, SARSA tabular, Q(λ) tabular, tile coding sin trazas (λ = 0) y tile coding con trazas, con pruebas de significación estadística (Welch, Mann-Whitney, Cohen's d).

## Capacidades

- Control de política para Flappy Bird: el agente aprende a aletear o planear para atravesar huecos, con una política greedy evaluada sobre niveles no vistos.
- Generalización entre estados mediante tile coding asimétrico, que reduce el número de parámetros y acelera el aprendizaje.
- Asignación de crédito temporal mediante trazas de elegibilidad con reemplazo (λ = 0,85).
- Comparación on-policy frente a off-policy: SARSA(λ) frente a Q(λ) sobre la representación 4D.
- Telemetría en vivo de la ventaja Q entre aletear y planear, mostrada en la demo interactiva.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como material de laboratorio para ilustrar tile coding, trazas de elegibilidad y la diferencia entre SARSA y Q-learning con resultados reproducibles y checkpoints incluidos.
- Análisis de funciones de recompensa: la model card documenta cómo una recompensa por frame que premia el centro del hueco induce una trampa de techo; el agente permite reproducir y medir ese efecto con semillas fijas.
- Estudio de representaciones de estado: la comparación entre 3D y 4D expandido (0,53 frente a 50,65 tubos con tile coding) sirve para enseñar la maldición de la dimensionalidad en espacios discretos.
- Evaluación de heurísticas frente a RL: el agente Tile SARSA(λ) alcanza 215,1 tubos de resistencia frente a 81,2 de la heurística física codificada a mano, lo que permite usarlo como referencia en experimentos comparativos.
- Demo interactiva en navegador: la GitHub Pages y el Space de Hugging Face permiten visualizar la política entrenada y jugar contra ella, útil para divulgación y para validar cualitativamente el comportamiento del agente.
- Reproducción de experimentos con significación estadística: los datos de `results/runs_full.json` y las 10 semillas por configuración permiten replicar las pruebas de Welch y Mann-Whitney y extender el estudio a otras variantes.

## Benchmarks y rendimiento

Resultados de la model card, evaluados de forma greedy sobre 20 niveles no vistos (tope 59 tubos) y 20 niveles de resistencia (tope 299 tubos), 10 semillas por configuración:

| Configuración | Episodios de entrenamiento | Tubos (tope 59) | Golpes al tope | Resistencia (tope 299) | Margen de pared | Episodios hasta 10 tubos | Parámetros no nulos |
|---|---|---|---|---|---|---|---|
| Tabular Q (disperso, 3D), baseline | 5.000 | 33,72 [27,0; 40,4] | No disponible | 50,6 | No disponible | No disponible | 12,2k |
| Tile SARSA(λ = 0) | No disponible | 54,13 | 82% | 113,2 | No disponible | No disponible | 4,0k |
| Tile SARSA(λ = 0,85) | 2.000 | 57,27 / 59 | 92% | 215,1 / 299 | No disponible | 500 | 4,0k |
| Tile Q(λ) sobre 4D | No disponible | 56,36 | No disponible | No disponible | ~25,5 px | No disponible | No disponible |
| Heurística física manual | No aplica | 81,2 (resistencia) | No disponible | 81,2 | 22,6 px | No disponible | No aplica |

Las mejoras de Tile Coding sobre el baseline tabular Q son estadísticamente significativas (p < 0,001; Welch y Mann-Whitney; Cohen's d entre +2,31 y +3,51). La variante Tile SARSA(λ = 0,85) alcanza 10 tubos 4,75 veces más rápido que el baseline (500 frente a 2.375 episodios) y multiplica por 4,25 la resistencia de Tabular Q y por 2,65 la de la heurística manual.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el agente es NumPy puro, sin requisitos de GPU.
- VRAM estimada: 0 GB; el estado del agente ocupa del orden de 4.000 parámetros, por lo que cabe en cualquier equipo.
- GPU recomendadas: ninguna; no se requiere aceleración por hardware.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; el cuello de botella es la simulación del entorno, no el agente.
- Opciones de despliegue: ejecución directa con NumPy y Gymnasium; demo web estática en GitHub Pages y Space de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flappy-rl-first-principles (Tile SARSA(λ)) | RL tabular con tile coding | ~4,0k | No aplica | 57,27/59 tubos; 215,1/299 resistencia | MIT | Hugging Face, GitHub Pages, Space |
| Baseline Tabular Q (incluido en el repo) | RL tabular discreto | 12,2k | No aplica | 33,72/59 tubos; 50,6 resistencia | MIT | Incluido en el mismo repositorio |
| Heurística física manual (referencia del repo) | Reglas codificadas | No aplica | No aplica | 81,2 tubos de resistencia | MIT | Incluida en el repositorio |
| Otros agentes RL para Flappy Bird con redes neuronales (DQN, PPO) | Deep RL | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos verificables de otros proyectos comparables en la información proporcionada; la comparativa se limita a las variantes incluidas en el propio repositorio.

## Limitaciones y advertencias

- Ámbito restringido: el agente solo resuelve el entorno Flappy Bird definido por el autor; no es transferible a otras tareas sin reentrenamiento.
- Sin capacidades de lenguaje, visión ni razonamiento general; no debe evaluarse como modelo generativo.
- Dependencia de la física del entorno: los resultados están ligados a los parámetros concretos (`FLAP_VEL = -9`, `GRAVITY = 1`, `GAP = 100`, `BIRD_R = 12`); cambios en la física invalidan la política.
- Sensibilidad a la representación: la model card documenta que la variante 4D expandida colapsa sin tile coding (0,53 tubos), por lo que la elección de características es crítica.
- Sensibilidad al desempate en `argmax`: el sesgo silencioso de costeo depende del orden de acciones; un desempate aleatorio degrada el rendimiento de 33,7 a 2,7 tubos.
- Riesgo de sobreajuste a las semillas de evaluación: los resultados se reportan sobre 20 niveles fijos por conjunto; no se documenta una evaluación adicional fuera de esas semillas.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Tamaño del repositorio de 0.0 GB y ausencia de descargas y likes en el momento de la consulta: la disponibilidad de los checkpoints no está verificada más allá de la model card.
- No se documentan sesgos sociales ni de alucinación por no tratarse de un modelo de lenguaje, pero tampoco se documentan análisis de robustez frente a perturbaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1nayh3g/flappy-rl-first-principles
- Demo interactiva en GitHub Pages: https://v1nayh3g.github.io/flappy-rl-first-principles/
- Space interactivo en Hugging Face: https://huggingface.co/spaces/v1nayh3g/flappy-rl-first-principles
- Checkpoints y datos en el Hub: https://huggingface.co/v1nayh3g/flappy-rl-first-principles
- Licencia MIT: https://github.com/v1nayh3g/flappy-rl-first-principles/blob/main/LICENSE (ruta inferida del badge de la model card; no verificada)
