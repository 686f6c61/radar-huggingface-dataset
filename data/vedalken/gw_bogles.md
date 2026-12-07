# vedalken/gw_bogles

## Resumen

Bogles es una política neuronal de tamaño mínimo (124.162 parámetros) entrenada para jugar el mazo Selesnya Bogles de Pauper en Magic: The Gathering dentro de un motor de reglas real, Argentum. No es un modelo de lenguaje general: su única tarea es matar a un "goldfish" (un oponente pasivo con 60 Islands que nunca actúa) en el menor número de turnos posible, colocando una criatura en el campo, apilando todas las auras sobre ella y atacando. Lo desarrolla el usuario vedalken y se publica bajo licencia MIT.

La relevancia del modelo no está en su escala, sino en su enfoque: demuestra que un transformer de 3 capas y anchura 64 puede aprender una política de juego casi óptima mediante clonación de un oráculo de reglas y ciclos de expert iteration, alcanzando un turno medio de victoria de 5,646 sobre 1000 partidas de test con una tasa de victoria del 99,7 %. Es un caso de estudio de RL aplicado a dominios con reglas formales y espacio de acciones discreto.

El modelo se acompaña de un scorer de mulligan independiente (un MLP) que decide qué manos mantener y qué cartas poner en el fondo según las reglas de Londres, y de un espacio de demostración en Hugging Face donde se puede ver jugar a este y a otros modelos de mazos del mismo proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas, anchura 64, 4 cabezas de atención |
| Parámetros totales | 123.970 (124.162 según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens por decisión: token global + una por carta visible + una por opción legal) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; opera sobre tokens de estado de juego) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) más `config.json`, `results.json`, `model.py`, `deck.dck`, `mulligan.py` y `mulligan/` |

## Arquitectura y entrenamiento

Cada decisión que solicita el motor de reglas se convierte en una secuencia de tokens: un token global (turno, vida, tierras, cartas robadas y hechizos lanzados en el turno, tipo de decisión, fase y biblioteca), un token por cada carta visible con su zona y un token por cada opción legal. Un transformer de 3 capas con anchura 64 y 4 cabezas puntúa los tokens de opción, y la softmax se aplica únicamente sobre las opciones legales. El modelo añade tres particularidades respecto a las entradas compartidas del proyecto: tipos de decisión extra (`target`, `search`, `color`), embeddings de attachment que comparten ranura entre un aura y la criatura que encanta (y entre una opción de objetivo y su objetivo), y estadísticas de carta (fuerza, resistencia, puede atacar) cuyos pesos quedaron a cero porque se añadieron después del entrenamiento.

El entrenamiento parte de un oráculo de reglas construido a mano (bosque primero, una criatura, Utopia Sprawl, luego las auras sobre la criatura más grande; cada regla se conserva solo si es más rápida en partidas de validación emparejadas), seguido de clonación supervisada del oráculo y dos ciclos de expert iteration (3 rondas de 480 partidas cada uno, con reetiquetado del scorer de mulligan entre medias), eligiendo el checkpoint sobre 1000 partidas de validación. En la expert iteration se prueban hasta 8 decisiones no obvias por partida, evaluando cada opción legal sobre 4 futuros rebarajados terminados por el modelo; la opción más rápida se convierte en etiqueta. Las partidas no ganadas en el turno 12 cuentan como turno 13.

## Capacidades

- Toma de decisiones discretas sobre opciones legales en un motor de reglas de Magic: The Gathering (Argentum).
- Selección de objetivos para auras (`target`), búsquedas en biblioteca (`search`) y elección de color (`color`, para Utopia Sprawl y Benevolent Blessing).
- Modelado de attachments: identifica qué criatura lleva qué aura mediante embeddings compartidos.
- Scorer de mulligan independiente (MLP) que predice el turno medio de muerte al mantener una mano con un conjunto dado de cartas en el fondo.
- No soporta tool calling, function calling, agentes multi-paso genéricos, visión, audio ni capacidades multilingües.
- No genera texto libre: su salida es una distribución de probabilidad sobre opciones legales del motor.

## Casos de uso

- Investigación en RL aplicado a juegos con reglas formales: sirve como banco de pruebas reproducible para comparar clonación de oráculo, expert iteration y otras variantes con un coste computacional mínimo.
- Evaluación de motores de reglas: al jugar contra un goldfish con una política fija, permite detectar regresiones en el motor Argentum (cambios en resolución de hechizos, manejo de auras o prioridad) midiendo el turno medio de victoria.
- Generación de datos sintéticos de partidas: las 1000 partidas de test y las partidas de entrenamiento pueden usarse como corpus de estados y acciones para entrenar otros modelos o para validar heurísticas.
- Estudio de la importancia del mulligan: el scorer permite cuantificar cuánto aporta una decisión de apertura frente a una regla escrita a mano (0,42 turnos de mejora en este caso).
- Componente en pipelines de agentes para Magic: puede integrarse como política de un mazo concreto dentro de un sistema mayor que orqueste varios modelos por mazo mediante el bridge de Argentum.
- Docencia y divulgación: ejemplo compacto (124k parámetros) de cómo formular un problema de decisión secuencial como clasificación sobre opciones legales, apto para cursos de RL y de ingeniería de sistemas de juego.
- Benchmark de eficiencia: referencia para medir el coste mínimo de un transformer que resuelve una tarea de planificación con horizonte de 12 turnos.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Turno medio de victoria (1000 partidas, semillas 10000–10999, una pasada) | 5,646 |
| Victorias en turno 4 o antes | 10,8 % |
| Victorias en turno 5 o antes | 52,7 % |
| Tasa de victoria | 99,7 % |
| Decisiones reales por turno | 3,08 |
| Mejora del scorer de mulligan sobre regla manual | 0,42 turnos |
| Mejora adicional de expert iteration | 0,04 turnos |
| Turno equivalente de mulligan a 6, 5 y 4 cartas | 6,59 / 7,08 / 7,87 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos del transformer; el repositorio ocupa 0,0 GB. Cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un microcontrolador con suficiente RAM.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Una RTX 4090, A100 o H100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en todas, incluidas integradas.
- Opciones de despliegue: PyTorch nativo con `safetensors.torch.load_file` y el `model.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (3 capas, anchura 64), la inferencia por decisión es del orden de microsegundos en CPU y el cuello de botella real es el motor de reglas Argentum.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vedalken/gw_bogles | 124.162 | no disponible | Turno medio 5,646; 99,7 % victorias | MIT | Hugging Face |
| Otros modelos del proyecto Pauper Goldfish (por mazo) | no disponible | no disponible | no disponible | no disponible | Espacio `vedalken/pauper_goldfish` |
| Políticas de referencia de Argentum | no disponible | no disponible | no disponible | no disponible | Repositorio `wingedsheep/argentum-engine` |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente contra un goldfish: las mecánicas de hexproof nunca importan y el modelo ignora bloqueadores y removal.
- Una sola lista de mazo (`deck.dck`, solo banco principal) y un máximo de 12 turnos por partida; las partidas no ganadas cuentan como turno 13.
- Los ataques, el pago de maná y las peticiones de sí/no están guionizados por el bridge, no los elige el modelo.
- Los pesos de las estadísticas de carta (fuerza, resistencia, puede atacar) son cero porque se añadieron después del entrenamiento; el modelo juega exactamente como fue entrenado, sin aprovechar esa información.
- Riesgo de sobreajuste al oráculo de reglas y a la distribución de semillas de validación; no se documentan evaluaciones fuera de ese rango.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni genera explicaciones; cualquier uso requiere el featurizador y el bridge de Argentum.
- Licencia MIT permite uso comercial, pero la aplicabilidad comercial es prácticamente nula fuera de investigación o herramientas de análisis de Magic.
- No se documentan sesgos sociales ni de idioma porque el modelo no procesa texto libre; el riesgo relevante es el sesgo estratégico derivado de entrenar solo contra un oponente pasivo.

## Enlaces

- Hugging Face: https://huggingface.co/vedalken/gw_bogles
- Demo del goldfish player: https://huggingface.co/spaces/vedalken/pauper_goldfish
- Motor de reglas Argentum: https://github.com/wingedsheep/argentum-engine
