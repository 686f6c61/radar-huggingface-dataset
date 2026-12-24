# shakurvi/neurodurak

## Resumen

Neurodurak es una red neuronal de refuerzo (QNet) diseñada para jugar al Durak, concretamente a la variante Podkidnoy para dos jugadores con baraja de 36 cartas. Desarrollada por el usuario shakurvi en colaboración con el repositorio abierto github.com/vental/neurodurak, la red aprende a seleccionar la jugada legal óptima entre las disponibles prediciendo el resultado esperado de la partida. El objetivo es construir un bot competitivo que pueda ejecutarse tanto en Python/PyTorch como en el navegador mediante WebAssembly.

El modelo es deliberadamente compacto: 1,28 millones de parámetros en una MLP compartida de 4 capas de 512 unidades más un LSTM de 128 unidades para el historial de jugadas. Se entrenó desde cero con Deep Monte Carlo (siguiendo el enfoque de DouZero) durante unas 24 horas en una única RTX 3090, acumulando aproximadamente 35 millones de partidas y 1.540 millones de posiciones. Su relevancia radica en que demuestra que un modelo pequeños bien entrenado con self-play puede competir —e incluso ganar en el 66% de las partidas con búsqueda— frente a un bot heurístico fuerte que resuelve el final de la partida de forma exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP compartida (4×512) + LSTM (128 unidades) + cabeza auxiliar de predicción de mano rival |
| Parametros totales | 1,28 M |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | 302 features de posición + 128 de historial (últimas 32 jugadas); no es un modelo de contexto textual |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors, .pt y .net) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (.pt), formato propio Rust/WebAssembly (.net) |

## Arquitectura y entrenamiento

QNet procesa cada decisión en dos vías: la posición actual se codifica en 302 features que pasan por una MLP compartida de 4 capas de 512 unidades, mientras que las últimas 32 jugadas se procesan mediante un LSTM de 128 unidades. Para cada jugada legal se añaden sus features a la codificación de contexto y la MLP compartida devuelve el valor esperado de esa acción. Los embeddings de cartas y tipos de jugada se comparten entre el historial y las jugadas candidatas. Una segunda cabeza predice la mano del rival a partir de la misma representación de contexto.

El entrenamiento se realizó desde cero con Deep Monte Carlo (técnica popularizada por DouZero): 24 horas en una RTX 3090, ~35 millones de partidas (80% self-play, 20% contra bots basados en reglas), 1.540 millones de posiciones. El proceso se estructuró en tres fases: 2 horas sobre resultados de partida desde cero (40% contra un bot fuerte basado en reglas), 10 horas sobre resultados de su propia búsqueda rollout y, por último, promediado de los últimas pesos y 12 horas adicionales con tasa de aprendizaje 3e-5. El checkpoint publicado (avg24) es la media de los últimos 24 checkpoints.

## Capacidades

- Selección de jugada en Durak Podkidnoy para dos jugadores (baraja de 36 cartas), devolviendo el valor esperado de cada jugada legal.
- Predicción de la mano del oponente mediante una cabeza auxiliar.
- Integración con búsqueda rollout y resolución exacta del final cuando la baraja está vacía.
- Búsqueda de últimas cartas (last-cards search) para reducir la incertidumbre sobre las cartas ocultas.
- Ejecución en Python (PyTorch) y en Rust, con compilación a WebAssembly para uso en navegador.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de texto libre.

## Casos de uso

- Bot de Durak para aplicaciones web: el modelo se exporta a WebAssembly (módulo de 333 KB y pesos de 4,9 MB) y puede integrarse en un sitio web para que los usuarios jueguen contra él en el navegador, como en aidurak.ru.
- Investigación en aprendizaje por refuerzo: el código y los pesos proporcionan una referencia reproducible de Deep Monte Carlo con self-play y búsqueda rollout para juegos de cartas imperfectos.
- Benchmark de algoritmos de RL en juegos de cartas: el modelo sirve como línea base frente a bots heurísticos (bot5), con métricas públicas de durak rate y número de partidas.
- Desarrollo de bots de otros juegos de baraja: la arquitectura (MLP + LSTM con features de posición y jugadas) es adaptable a juegos similares con información imperfecta.
- Asistente de entrenamiento en pipelines de RL: los checkpoints intermedios y las scripts de evaluación permiten trazar la evolución del rendimiento desde cero.
- Demostraciones docentes de RL aplicado: la baja huella de cómputo (24 horas en una RTX 3090) lo hace viable para cursos o talleres que no disponen de grandes clusters.

## Benchmarks y rendimiento

La métrica principal es el «durak rate»: porcentaje de partidas en las que el bot acaba siendo el durak (el perdedor) contra el bot basado en reglas fuerte (bot5), que resuelve el final exactamente y busca todas las configuraciones de cartas ocultas cuando quedan una o dos cartas en la baraja. Cintas de error al 95%.

| Bot | Durak rate | Partidas |
|---|---|---|
| Esta red, sin búsqueda | 31,4% ± 0,3 | 65.536 |
| Esta red + búsqueda rollout en 16 deals + búsqueda de últimas cartas | 29,2% ± 0,7 (gana 66%) | 16.384 |

## Requisitos de hardware

- Inferencia en Python/PyTorch: 1,28 M de parámetros; cabe con holgura en cualquier GPU consumer (RTX 2060, RTX 3060, RTX 4090) y también en CPU.
- Inferencia en Rust: con el formato .net, la red es aún más ligera; puede correr en CPU y en navegador (WebAssembly, 333 KB + 4,9 MB de pesos).
- Entrenamiento: se realizó en una única RTX 3090 durante 24 horas; no se publican requisitos de VRAM específicos para entrenamiento.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante Python (PyTorch), Rust (binario `netbot`) o WebAssembly.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Contexto / tipo | Tamaño | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurodurak (este modelo) | Durak Podkidnoy 2 jugadores (36 cartas) | 1,28 M | 31,4% durak rate sin búsqueda; 29,2% con búsqueda | MIT | Hugging Face, GitHub, WebAssembly |
| DouZero | Dou Dizhu (3 jugadores) | No especificado en esta ficha | Referencia en su juego | Código disponible | Repositorio público |
| Bots rule-based (p. ej. bot5) | Durak Podkidnoy 2 jugadores | N/A | Fuerte, resuelve final exactamente | MIT (según proyecto) | En el mismo repositorio |

No se dispone de otros modelos de referencias entrenados para Durak en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta dos jugadores y la variante Podkidnoy de Durak: hasta 6 cartas por bout, todos tiran al centro, mueve primero el que tiene el triunfo más bajo y se admiten empates.
- El rendimiento se ha medido únicamente frente a bots basados en reglas, no contra jugadores humanos fuertes ni se ha analizado vulnerabilidad a estrategias explotadoras.
- La búsqueda está ajustada contra el bot basado en reglas fuerte; contra un bot débil no aporta mejoras.
- No se conocen sesgos de idioma u otros propios de modelos de lenguaje, dado que no es lingüístico.
- Licencia MIT: uso comercial permitido con atribución y aviso de licencia; no se han declarado restricciones adicionales.
- Los pesos se distribuyen en varios formatos; el .pt incluye pickle (relevante desde el punto de vista de seguridad al cargar modelos ajenos).

## Enlaces

- Hugging Face: https://huggingface.co/shakurvi/neurodurak
- Repositorio del proyecto: https://github.com/vental/neurodurak
- Resultados (RESULTS.md): https://github.com/vental/neurodurak/blob/main/RESULTS.md
- Plan (PLAN.md): https://github.com/vental/neurodurak/blob/main/PLAN.md
- Demo jugable: https://aidurak.ru
- Arquitectura (diagrama SVG): https://huggingface.co/shakurvi/neurodurak/blob/main/qnet.svg
