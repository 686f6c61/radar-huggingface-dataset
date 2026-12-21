# shakurvi/neurodurak

## Resumen

Neurodurak es una red neuronal entrenada desde cero mediante self-play para jugar a Podkidnoy Durak (la variante de 36 cartas para dos jugadores). El modelo lo desarrolla el autor de GitHub `vental` y se publica bajo el identificador `shakurvi/neurodurak` en Hugging Face. No es un modelo de lenguaje: es un agente de reinforcement learning especializado en un dominio cerrado (el juego de cartas Durak), con una arquitectura QNet de 1,28 millones de parámetros que combina un LSTM sobre el historial de jugadas con un MLP compartido que evalúa cada movimiento legal.

Su relevancia radica en que sirve como ejemplo reproducible de entrenamiento por Deep Monte Carlo (metodología popularizada por DouZero) aplicado a un juego imperfecto-information, con artefactos exportados a Rust y WebAssembly para ejecutar el bot íntegramente en el navegador (aidurak.ru). El modelo reporta una tasa de derrota (durak rate) del 31,4 % ± 0,3 sin búsqueda y del 29,2 % ± 0,7 con búsqueda por rollouts, frente a un bot de reglas (bot5) que resuelve el endgame exactamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QNet: LSTM (128) sobre historial de 32 movimientos + MLP compartido 4x512 con salida por movimiento y segunda cabeza para predecir la mano del oponente |
| Parametros totales | 1,28 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial fijo de 32 movimientos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio cerrado, no es un LLM) |
| Licencia | MIT |
| Formato de pesos | safetensors (+ config.json), .pt (checkpoint propio con pickle), .net (formato Rust/WASM), .cases (2000 decisiones de verificación) |

## Arquitectura y entrenamiento

La red `QNet` procesa tres entradas: un historial de 32 movimientos codificado mediante un LSTM de 128 unidades, la posición actual con 302 características (con el triunfo siempre codificado como palo 0) y cada movimiento legal. Todas ellas pasan por un MLP compartido de 4 capas de 512 unidades que produce un valor esperado por movimiento. Una segunda cabeza predice la mano del oponente, y esa predicción alimenta la búsqueda por rollouts para repartir cartas ocultas. Con el mazo vacío, el bot no consulta a la red: resuelve el endgame de forma exacta.

El entrenamiento siguió Deep Monte Carlo (como DouZero), durante 24 horas en una única RTX 3090, con aproximadamente 35 millones de partidas (80 % self-play, el resto contra bot1 y bot5) y 1.540 millones de posiciones. El proceso tuvo tres fases: 2 horas sobre resultados de partida desde cero (40 % contra bot5), 10 horas sobre los resultados de su propia búsqueda por rollouts, y finalmente promediado de pesos de los últimos checkpoints seguido de 12 horas adicionales con tasa de aprendizaje 3e-5. El modelo publicado es la media de los últimos 24 checkpoints (`d8-avg16-lr3e5/avg24`).

## Capacidades

- Selección de movimiento en Durak de dos jugadores (reglas Podkidnoy, 36 cartas), evaluando cada acción legal mediante un valor esperado de resultado de partida.
- Estimación de la mano oculta del oponente mediante una cabeza auxiliar de la red.
- Búsqueda por rollouts sobre 16 repartos y búsqueda exacta de las últimas cartas cuando el mazo está vacío.
- Resolución exacta del endgame sin consultar la red cuando el mazo está vacío.
- Exportación a Rust y WebAssembly para ejecución completa en navegador.
- Verificación cruzada entre implementaciones: el archivo `.cases` contiene 2000 decisiones con las respuestas de PyTorch para validar la red en Rust.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes multi-paso: es un agente de dominio cerrado.

## Casos de uso

- Investigación en reinforcement learning para juegos de información imperfecta: el repositorio proporciona código, entrenamiento, mediciones y checkpoints para reproducir o extender el experimento con Deep Monte Carlo.
- Bot jugable en navegador sin backend: los pesos `.net` se compilan a WebAssembly y el bot se ejecuta íntegramente en el cliente (aidurak.ru), lo que elimina coste de servidor y latencia de red.
- Benchmark de referencia para comparar algoritmos de self-play en Durak: la métrica de durak rate contra bot5 con intervalos de confianza del 95 % permite medir mejoras de forma directa.
- Integración en motores de juego en Rust: el formato `.net` y el ejemplo `netbot` permiten incrustar el agente en un motor nativo con búsqueda y solver incluidos.
- Validación de implementaciones portadas: el archivo `.cases` con 2000 decisiones y las salidas de PyTorch sirve como test de regresión al portar la red a otro lenguaje o runtime.
- Docencia y divulgación sobre Deep Monte Carlo: el proyecto documenta en `RESULTS.md` y `PLAN.md` el plan de entrenamiento, las fases y las mediciones, lo que lo convierte en material didáctico con resultados verificables.
- Estudio de búsqueda con información imperfecta: la combinación de predicción de la mano del oponente con rollouts sobre repartos ocultos es un caso concreto de cómo incorporar inferencia de estado oculto en la búsqueda.

## Benchmarks y rendimiento

La métrica reportada es el durak rate (porcentaje de partidas en las que el bot queda como perdedor) frente a bot5, un bot de reglas que resuelve el endgame exactamente y busca todas las disposiciones de cartas ocultas cuando quedan una o dos cartas en el mazo. Los intervalos son del 95 %.

| Bot | Durak frente a bot5 | Partidas |
|---|---|---|
| Esta red, sin búsqueda | 31,4 % ± 0,3 | 65.536 |
| Esta red + búsqueda por rollouts en 16 repartos + búsqueda de últimas cartas | 29,2 % ± 0,7 (gana el 66 %) | 16.384 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,28 millones de parámetros la huella de pesos es de unos pocos megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte PyTorch; el entrenamiento se realizó en una RTX 3090 durante 24 horas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con `safetensors` (sin pickle) o el checkpoint `.pt`; bot completo en Rust con `cargo run --release --example netbot`; compilación a WebAssembly mediante `nn/wasm/build.sh` para ejecución en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurodurak | 1,28 M | Historial de 32 movimientos | Durak rate 31,4 % ± 0,3 sin búsqueda; 29,2 % ± 0,7 con búsqueda frente a bot5 | MIT | Hugging Face + GitHub + demo web |
| DouZero (referencia metodológica citada) | no disponible | no disponible | no disponible | no disponible | no disponible |
| bot5 (bot de reglas del propio proyecto) | no aplica (reglas + solver) | no aplica | Referencia de comparación | no disponible | Incluido en el repositorio |

No se dispone de datos de otros agentes de Durak comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo dos jugadores y reglas Podkidnoy: hasta 6 cartas por combate, todos pueden añadir cartas, mueve primero quien tiene el triunfo más bajo y existen empates.
- La fuerza se midió contra bots de reglas, no contra jugadores humanos fuertes, y no se ha comprobado si existen debilidades explotables.
- La búsqueda está ajustada contra bot5; frente a bot1 no aporta mejora.
- El entrenamiento se realizó con un único autor y sin validación externa publicada; las cifras de rendimiento provienen de las mediciones del propio proyecto.
- El checkpoint `.pt` usa pickle, lo que implica riesgos de seguridad al cargarlo desde fuentes no confiables; para PyTorch se recomienda el par `avg24.safetensors` + `config.json`.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes, y el tamaño del repo es de 0,0 GB, por lo que la disponibilidad de los artefactos debe verificarse antes de integrarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/shakurvi/neurodurak
- Repositorio GitHub: https://github.com/vental/neurodurak
- Resultados de entrenamiento: https://github.com/vental/neurodurak/blob/main/RESULTS.md
- Plan de entrenamiento: https://github.com/vental/neurodurak/blob/main/PLAN.md
- Demo jugable en navegador: https://aidurak.ru
