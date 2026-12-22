# nonsodev/ologbon-whot

## Resumen

Ọlọ́gbọ́n v0.1 es una red de política (policy network) entrenada mediante aprendizaje por refuerzo para jugar a Whot, un juego de cartas popular en Nigeria. Lo desarrolla el autor independiente nonsodev bajo el paraguas de Nonso Dev Labs y se publica con licencia MIT. Su particularidad es que un único modelo aprende a jugar bajo 128 combinaciones de reglas distintas, codificadas como entradas del propio modelo, de modo que se adapta a las variantes que cada jugador conozca sin necesidad de reentrenar.

Técnicamente es un perceptrón multicapa (MLP) pequeño: 193 entradas, tres capas ocultas de 256 neuronas y 55 salidas, con 195.383 parámetros en total. No es un transformer ni un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que produce directamente una acción de juego (jugar una carta, invocar un Whot y declarar una forma, o robar). El archivo de pesos en float32 ocupa 848 KB y está pensado para ejecutarse íntegramente en el navegador del usuario.

Su relevancia radica en ser un ejemplo compacto y reproducible de entrenamiento por self-play con PPO en un dominio de reglas configurables, con un diseño de observación estricto que evita el acceso a información oculta (la mano del rival o el orden del mazo). Todo el entrenamiento se completó en unos 100 minutos en un Mac, con aproximadamente 2 millones de partidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa): 193 entradas, 3 capas ocultas de 256, 55 salidas |
| Parametros totales | 195.383 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el estado del juego se codifica en 193 entradas) |
| Tipos de cuantizacion | no disponible; pesos en float32 sin cuantizar |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.bin`, float32 little-endian en crudo, en el orden que lee el loader de la pagina web; no es un formato de PyTorch |

## Arquitectura y entrenamiento

El modelo es un MLP de 195.383 parámetros que mapea una representación del estado del juego a una distribución sobre 55 acciones: jugar una de las 49 cartas posibles, jugar un Whot y declarar una de las cinco formas, o robar. Las 193 entradas codifican únicamente información observable por un jugador en la mesa: la mano propia, las cartas ya jugadas, las cartas no vistas por tipo, las formas que el rival ha demostrado no tener, los tamaños de mano y de mercado, penalizaciones pendientes y los interruptores de reglas. Se añadió posteriormente una pequeña cabeza de probabilidad de victoria para la vista de red de la interfaz.

El entrenamiento se realizó con PPO y una liga de oponentes: en cada partida el rival era el propio modelo (20 %), copias congeladas anteriores (15 %), un jugador escrito a mano (55 %) o un jugador aleatorio (10 %). Cada partida emplea una combinación aleatoria de reglas, con un 30 % de probabilidad de usar el conjunto de reglas con el que creció el autor. El proceso duró unos 100 minutos en un Mac y abarcó aproximadamente 2 millones de partidas. El modelo no realiza búsqueda (no hay MCTS ni rollout): la acción se obtiene directamente de la política.

## Capacidades

- Juego de Whot para dos jugadores bajo el conjunto de reglas whot-ng-v1.
- Adaptación a 128 combinaciones de reglas mediante interruptores codificados como entrada (tamaño de mano de 3 a 6, Pick Three, apilamiento, bloqueo con Whot, el 14 da turno extra, terminar con carta especial).
- Selección de acción entre 55 salidas, incluyendo la declaración de forma tras jugar un Whot.
- Inferencia en el navegador del usuario a partir de `model.bin`, sin envío de datos a servidor.
- Cabeza auxiliar de probabilidad de victoria para visualización.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Juego en navegador contra una persona: la página del juego descarga `model.bin` y ejecuta la política localmente, permitiendo partidas con las reglas que el usuario elija entre las 128 combinaciones disponibles.
- Evaluación de políticas de refuerzo en dominios de reglas configurables: sirve como caso de estudio reproducible de PPO con liga y self-play en un juego de información imperfecta.
- Investigación sobre generalización a reglas: al codificar las reglas como entrada, permite estudiar cómo una sola política se adapta a variantes sin reentrenar.
- Docencia de aprendizaje por refuerzo: el modelo es lo bastante pequeño (195.383 parámetros, 848 KB) para inspeccionar pesos y arquitectura en un entorno de clase.
- Benchmark de jugadores heurísticos: el jugador escrito a mano incluido en el entrenamiento y las métricas publicadas permiten comparar nuevas heurísticas frente a la política aprendida.
- Prototipado de agentes de juego en el cliente: el formato de pesos en crudo y el tamaño reducido facilitan integrar la política en aplicaciones web o móviles sin infraestructura de servidor.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Victorias frente al jugador escrito a mano (reglas del autor) | 88,7 % (20.000 partidas por tabla, asientos alternados) |
| Victorias frente al jugador escrito a mano (nueve conjuntos de reglas) | 77 % a 91 % |
| Referencia: jugador escrito a mano frente a juego aleatorio | 64 % |
| Copia sin permiso de robar con carta jugable frente a Master | 35 % de victorias (pierde 65 a 35) |
| Dos jugadores diseñados para explotar al modelo | pierden el 78 % y el 87 % de sus partidas |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en float32 (848 KB); el modelo cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en un Mac en unos 100 minutos.
- Cabe en cualquier GPU de consumo e incluso en CPU y en navegador.
- Opciones de despliegue: ejecución en navegador mediante el loader de la página del juego; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles; al ser un MLP de 195.383 parámetros, la inferencia por acción es del orden de microsegundos en CPU, aunque no se publican mediciones.

## Comparativa con modelos similares

No se conocen modelos comparables publicados en la información disponible. El modelo se describe como no probado frente a ningún otro programa o aplicación de Whot.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ọlọ́gbọ́n v0.1 | 195.383 | no aplica | 88,7 % vs. jugador heurístico (reglas del autor) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite dos jugadores; la mayoría de partidas reales de Whot son de tres o cuatro.
- Roba deliberadamente teniendo una carta jugable en la mano el 39 % del tiempo; es una estrategia aprendida, pero puede resultar extraña a un jugador humano.
- No se ha probado contra otros programas o aplicaciones de Whot, y apenas hay partidas registradas contra personas.
- La tasa de victoria seguía subiendo cuando se detuvo el entrenamiento, por lo que el modelo no está convergido.
- No ve la mano del rival ni el orden del mazo; una prueba verifica que reordenar las cartas ocultas no cambia su salida, lo que limita su techo de rendimiento.
- No realiza búsqueda; su política es puramente reactiva al estado codificado.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- El formato `model.bin` está pensado para el loader de la página del juego y no para PyTorch; usarlo fuera de ese entorno requiere reimplementar la lectura de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/nonsodev/ologbon-whot
- Página del juego (Nonso Dev Labs): no disponible como URL en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
