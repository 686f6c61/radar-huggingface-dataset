# vedalken/uw_bogles

## Resumen

Bogles es una política neuronal de tamaño mínimo (123.970 parámetros según los pesos en safetensors, 124.162 según la model card) entrenada por el usuario vedalken para jugar el mazo Pauper Selesnya Bogles de Magic: The Gathering dentro de un motor de reglas real, Argentum. No es un modelo de lenguaje general: su única tarea es derrotar a un "goldfish" (un oponente con 60 Islands que nunca actúa) en el menor número de turnos posible, colocando una criatura, apilando auras sobre ella y atacando.

El modelo es un transformer de 3 capas con anchura 64 y 4 cabezas de atención que puntúa las opciones legales que le presenta el motor de reglas; la softmax se aplica únicamente sobre las opciones legales. Se entrenó con clonación supervisada de un oráculo de reglas y dos ciclos de expert iteration, y se acompaña de un scorer de mulligan independiente (un MLP) que decide qué manos mantener y qué cartas poner en el fondo.

Es relevante como ejemplo de cómo modelos extremadamente pequeños, bien diseñados y con un featurizado adecuado, pueden resolver tareas de decisión secuencial en dominios con reglas complejas. Su alcance es deliberadamente estrecho: un único mazo, un único oponente pasivo y un máximo de 12 turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas, anchura 64, 4 cabezas de atención; puntúa tokens de opción legal |
| Parametros totales | 123.970 (safetensors) / 124.162 (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens por decisión: token global, tokens de cartas visibles y tokens de opciones legales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `results.json`, `model.py`, `deck.dck`, `mulligan.py` y `mulligan/` |

## Arquitectura y entrenamiento

Cada decisión que solicita el motor de reglas se convierte en una secuencia de tokens: un token global (turno, vida, tierras, cartas robadas y hechizos lanzados este turno, tipo de decisión, fase y biblioteca), un token por cada carta visible con su zona y un token por cada opción legal. Un transformer de 3 capas (anchura 64, 4 cabezas) puntúa los tokens de opción y la softmax se ejecuta solo sobre las opciones legales. Bogles añade tres elementos a las entradas compartidas: tipos de decisión extra (`target`, `search`, `color`), embeddings de "attachments" que hacen que un aura comparta slot con la criatura que encanta y una opción de objetivo con su objetivo, y estadísticas de carta (fuerza, resistencia, puede atacar) cuyos pesos quedaron a cero porque se añadieron después del entrenamiento.

El entrenamiento siguió cuatro fases: un oráculo de reglas (Forest primero, una criatura, Utopia Sprawl, luego las auras sobre la criatura más grande, cada regla conservada solo si era más rápida en partidas de validación emparejadas), clonación supervisada del oráculo, dos ciclos de expert iteration (3 rondas de 480 partidas cada una, con relabelado del scorer de mulligan entre medias) y selección del checkpoint sobre 1000 partidas de validación. En expert iteration se prueban todas las opciones legales en hasta 8 decisiones no obvias por partida sobre 4 futuros rebarajados terminados por el modelo, y la más rápida se convierte en etiqueta. Las partidas no ganadas en el turno 12 cuentan como 13.

## Capacidades

- Selección de acciones en un motor de reglas de Magic: The Gathering (Argentum) para un mazo concreto.
- Decisiones de objetivo (`target`), búsqueda en biblioteca (`search`) y elección de color (`color`, para Utopia Sprawl y Benevolent Blessing).
- Modelado de attachments: qué aura lleva cada criatura y qué objetivo acompaña a cada opción.
- Scorer de mulligan independiente (MLP en `mulligan/`) que decide mantener o hacer mulligan y qué cartas poner en el fondo.
- No soporta tool calling, function calling, agentes multi-paso generales, visión, audio ni capacidades multilingües.
- No tiene modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación de políticas de decisión en dominios con reglas complejas: sirve como referencia de hasta dónde llega un transformer de 124K parámetros con un featurizado cuidado en un juego de cartas con reglas formales.
- Investigación en expert iteration y clonación de oráculos: el repositorio incluye el pipeline completo (oráculo, clonación, relabelado, selección de checkpoint), útil para reproducir o adaptar la metodología a otros mazos.
- Benchmark de motores de reglas: al jugar contra un goldfish con semillas fijas (10000–10999), permite medir de forma reproducible la latencia y corrección de un motor como Argentum.
- Estudio del impacto del mulligan: el scorer separado permite cuantificar cuánto aporta la decisión de mano inicial (0,42 turnos sobre la regla escrita a mano) frente al resto de la política.
- Docencia sobre aprendizaje por refuerzo aplicado: ejemplo compacto de cómo convertir peticiones de un bridge en tensores y entrenar una política con etiquetas generadas por búsqueda.
- Integración en demos interactivas: el Space `vedalken/pauper_goldfish` muestra al modelo jugando junto a los modelos de otros mazos, útil para visualizar políticas entrenadas.

## Benchmarks y rendimiento

Resultados sobre 1000 partidas de test (semillas 10000–10999, ejecución única):

| Metrica | Valor |
|---|---|
| Turno de victoria medio | 5,646 |
| Victorias en turno 4 o antes | 10,8% |
| Victorias en turno 5 o antes | 52,7% |
| Tasa de victoria | 99,7% |
| Decisiones reales por turno | 3,08 |
| Ganancia del scorer de mulligan sobre la regla manual | 0,42 turnos |
| Ganancia adicional de expert iteration | ~0,04 turnos |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (123.970 parámetros en safetensors); el consumo real lo domina el motor de reglas Argentum, no la red.
- GPU recomendadas: cualquier GPU, incluida CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo y en CPU sin problema.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` y el `model.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el coste por decisión es despreciable frente a la simulación del motor de reglas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política para mazos de Magic con los que comparar parámetros, contexto, rendimiento o licencia. El Space `vedalken/pauper_goldfish` menciona modelos de otros mazos, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Entrenado solo contra un goldfish: hexproof nunca importa y el modelo ignora bloqueadores y removal.
- Una única lista de mazo (`deck.dck`, solo main deck) y un máximo de 12 turnos por partida.
- Los ataques, el pago de maná y las confirmaciones sí/no están guionizados por el bridge, no los elige el modelo.
- Los pesos de las estadísticas de carta (fuerza, resistencia, puede atacar) son cero porque se añadieron después del entrenamiento; el modelo juega exactamente como se entrenó.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite instrucciones.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de sobreajuste al oráculo y al oponente pasivo.
- Licencia MIT, que permite uso comercial, pero el alcance práctico del modelo es experimental y de investigación.
- Sin datos de sesgos, idiomas ni cuantizaciones; no debe presentarse como una política general para Magic.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedalken/uw_bogles
- Space de demostración: https://huggingface.co/spaces/vedalken/pauper_goldfish
- Motor de reglas Argentum: https://github.com/wingedsheep/argentum-engine
