# xlychee/spire-bot

## Resumen

Spire Bot es una red neuronal entrenada mediante aprendizaje por refuerzo para jugar a Slay the Spire con el personaje Ironclad en Ascensión 20, con el objetivo de derrotar al Corazón. Lo desarrolla el usuario xLychee y se distribuye como un único archivo ONNX de aproximadamente 22 millones de parámetros (92 MB) que la librería Spire Bot carga en `models/model.onnx`. No es un modelo de lenguaje: es un modelo de política y valor específico para un juego, que recibe como entrada las características que produce el simulador `spire_sim` para cada decisión y devuelve `logits` (una puntuación por opción legal) junto con dos estimaciones del devenir de la partida (`value` y `bvalue`).

El modelo decide todas las elecciones de una partida: cartas a jugar y sus objetivos, pociones, recompensas de cartas, reliquias, eventos, tiendas, descansos y la ruta en el mapa. La integración se realiza mediante el puente Spire Bot, que selecciona la opción de mayor puntuación (las opciones a menos de 0,0001 de la mejor se consideran empatadas y se toma la primera, de modo que todos los ordenadores eligen lo mismo). En combates contra élites y jefes el puente puede activar una búsqueda que prueba las mejores opciones sobre copias del combate y elige la que deja al modelo en mejor situación media.

Su relevancia es acotada pero concreta: es un artefacto pequeño, reproducible y de licencia permisiva que permite evaluar agentes de refuerzo en un juego de cartas con decisiones secuenciales de horizonte largo, sin necesidad de infraestructura de GPU. La documentación publicada mide su rendimiento en el juego real (29,5 % de victorias contra el Corazón en 220 semillas fijas, sin búsqueda), lo que da una referencia cuantitativa poco habitual en modelos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (tipo no detallado; se infiere una política con cabeza de valor, sin confirmar transformer ni MoE) |
| Parametros totales | Aproximadamente 22 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un vector de características por decisión) |
| Tipos de cuantizacion | No disponible (se distribuye un único archivo ONNX de 92 MB, presumiblemente FP32) |
| Idiomas soportados | No disponible (no procesa lenguaje natural; el juego está en inglés) |
| Licencia | CC BY 4.0 (atribución: "Spire Bot model by xLychee") |
| Formato de pesos | ONNX, con metadato `format = spire-bot-model-1` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. Lo que sí se especifica es la interfaz: la entrada son las características que genera el simulador `spire_sim` para una decisión concreta, y las salidas son `logits` (una puntuación por cada opción legal, con tamaño de lote y número de opciones variables) más dos estimaciones escalares del resultado de la partida (`value` y `bvalue`), que alimentan el panel del bot y la búsqueda en élites y jefes. El tamaño de 22 millones de parámetros y el formato ONNX apuntan a una red densa de tamaño moderado, pero no se confirma la topología.

El entrenamiento se realizó mediante aprendizaje por refuerzo, según las etiquetas del repositorio, con el objetivo de maximizar la probabilidad de derrotar al Corazón en Ascensión 20. No se publica el número de pasos de entrenamiento, la composición del dataset, ni si hubo ajuste fino con preferencias humanas. La model card indica explícitamente que "cómo se entrenó el modelo no forma parte de esta publicación", por lo que cualquier afirmación sobre el proceso de entrenamiento más allá de lo citado sería especulativa.

Como innovación destacable, el paquete incorpora una búsqueda opcional en combates de élite y jefe: cuando el modelo no está seguro, prueba sus mejores opciones sobre copias del combate (redibujando las cartas pendientes) y juega la que deja al modelo en mejor situación media. Esta búsqueda está desactivada por defecto (`search = "0"` en `spire-bot.toml`) y las métricas publicadas corresponden al modo sin búsqueda.

## Capacidades

- Toma de decisiones completa en Slay the Spire con Ironclad: selección de cartas a jugar y sus objetivos, uso de pociones, elección de recompensas de cartas, reliquias, eventos, compras en tiendas, descansos y ruta en el mapa.
- Política con puntuación por opción legal, con desempate determinista (opciones a menos de 0,0001 de la mejor se consideran empatadas y se toma la primera).
- Estimación del devenir de la partida mediante dos cabezas de valor (`value` y `bvalue`).
- Búsqueda opcional en élites y jefes sobre copias del combate, activable con `search = "1"`.
- Soporte de tamaño de lote y número de opciones variables en la entrada ONNX.
- Sin capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso genérico.

## Casos de uso

- Evaluación de agentes de refuerzo en juegos de cartas: el modelo sirve como referencia cuantitativa (29,5 % de victorias contra el Corazón en 220 semillas fijas) para comparar nuevos agentes en un entorno con decisiones secuenciales de horizonte largo y aleatoriedad controlada por semilla.
- Automatización de partidas completas de Slay the Spire: el puente Spire Bot carga el ONNX y juega de principio a fin sin intervención, útil para generar trazas de partidas para análisis o para estudiar estrategias del juego.
- Investigación sobre planificación con búsqueda: la opción `search = "1"` permite comparar el rendimiento de la política pura frente a la política con búsqueda en subconjuntos de combates (élites y jefes), un escenario habitual en estudios de Monte Carlo tree search y métodos relacionados.
- Educación en aprendizaje por refuerzo: al ser un artefacto pequeño (92 MB, 22 millones de parámetros) con licencia CC BY 4.0, es adecuado para demostraciones y cursos sobre políticas entrenadas, cabezas de valor y despliegue en ONNX sin GPU.
- Pruebas de integración de puentes juego-modelo: el formato ONNX con tamaño de lote variable y el metadato `format = spire-bot-model-1` permiten validar pipelines de inferencia en distintos sistemas operativos (se han hecho comprobaciones de 20 partidas en Mac y Windows).
- Análisis de fallos y robustez: la documentación identifica fallos concretos (terminar turnos con energía y cartas jugables, jugar dos veces un poder ya activo como Barricade o Corruption), lo que permite usar el modelo como caso de estudio de errores sistemáticos en políticas de refuerzo.
- Benchmark de inferencia en CPU: al ser un modelo ONNX pequeño, sirve para medir latencia de inferencia en CPU en un bucle de decisión con búsqueda opcional, que según la model card tarda unos segundos en algunos pasos de élites y jefes.

## Benchmarks y rendimiento

Los resultados publicados se midieron en el juego real, con Ironclad, Ascensión 20 y objetivo el Corazón, sobre 220 semillas fijas (5800001 a 5800228), cada una jugada una vez desde el inicio, en Mac, con el mod SuperFastMode y sin búsqueda. La compilación medida cargaba una exportación ONNX anterior de los mismos pesos (solo puntuaciones, lote fijo).

| Metrica | Resultado |
|---|---|
| Victorias contra el Corazón (todas las semillas) | 65 de 220 (29,5 %) |
| Victorias contra el Corazón (partidas terminadas) | 65 de 215 (30,2 %) |
| Error estándar aproximado | Unos 3 puntos porcentuales |
| Partidas no terminadas | 5 de 220 (4 por pérdida de seguimiento del puente, 1 por fallo al abrir la ventana) |
| Semillas con victoria que alcanzaron el piso 57 | Todas |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible, ni mediciones a gran escala del modo con búsqueda activada.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el archivo ONNX ocupa 92 MB y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, y no es necesario hardware de datacenter (A100, H100) para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime a través del puente Spire Bot; el archivo se carga desde `models/model.onnx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras. La model card indica que con la búsqueda activada el bot tarda unos segundos en algunos pasos de combates de élite y jefe; sin búsqueda no se da una medida de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los agentes de refuerzo para Slay the Spire publicados en la comunidad no se citan en la model card, y no se han encontrado datos de parámetros, contexto ni rendimiento de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spire Bot (xlychee) | ~22 M | No aplica | 29,5 % de victorias contra el Corazón (220 semillas, sin búsqueda) | CC BY 4.0 | ONNX en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo funciona con Ironclad. Se pueden configurar niveles de Ascensión inferiores en el paquete, pero el rendimiento del modelo en ellos no se ha medido.
- Solo conoce el juego base: no soporta cartas, reliquias, monstruos ni eventos de mods.
- Con la búsqueda activada tarda unos segundos en algunos pasos de combates de élite y jefe, lo que puede romper flujos en tiempo real.
- Errores sistemáticos conocidos: a veces termina un turno con energía y cartas jugables disponibles, y a veces juega un poder que ya está activo (Barricade, Corruption).
- Riesgo de alucinación no aplica en el sentido habitual, pero sí hay riesgo de decisiones erróneas por sobreestimación de valor; las cabezas `value` y `bvalue` son estimaciones, no garantías.
- La licencia CC BY 4.0 permite uso comercial con atribución ("Spire Bot model by xLychee"), pero el proyecto no está afiliado a Mega Crit y el uso del juego puede estar sujeto a los términos de sus propietarios.
- La documentación del entrenamiento no forma parte de la publicación, lo que dificulta la reproducibilidad y la auditoría del modelo.
- El rendimiento medido corresponde a una compilación anterior del paquete y a una exportación ONNX distinta (solo puntuaciones, lote fijo); la compilación publicada solo se ha validado con comprobaciones de 20 partidas en Mac y Windows.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xlychee/spire-bot
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Slay the Spire (Mega Crit): no se proporciona enlace en la información disponible
- Repositorio del paquete Spire Bot: no disponible en la información proporcionada
- Paper o blog de entrenamiento: no disponible en la información proporcionada
