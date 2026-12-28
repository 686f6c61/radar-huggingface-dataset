# sadasat/dead-air

## Resumen

Dead Air es un conjunto de políticas de refuerzo ligeras creadas por el usuario sadasat para el juego de navegador Dead Air, una suerte de televisor interactivo que aprende a jugar con la persona usuaria en su propio dispositivo. El repositorio incluye 28.364 bytes de pesos originales distribuidos en cinco ficheros binarios (eye, challenger, wayfinder, longtail y lodestone) que implementan desde Q-learning tabular hasta perceptrones multicapa con activaciones ReLU y tanh entrenados sobre millones de decisiones simuladas.

No se trata de un modelo de lenguaje ni de un checkpoint Transformer, sino de un conjunto de políticas específicas para un juego concreto, con interfaces en JavaScript y NumPy y un flujo de reproducción experimental documentado. Su relevancia radica en que demuestra investigación de aprendizaje por refuerzo, imitación y aprendizaje en línea reproducible con un presupuesto de almacenamiento inferior a 30 KB, lo que permite ejecutar inferencia en el navegador sin servidor.

El proyecto incluye dos políticas Q-learning para los personajes Hunter y Guide, un clasificador compartido para Challenger entrenado con 187.756 elecciones simuladas y tres redes para los puzzles (Wayfinder, Longtail y Lodestone) entrenadas con soluciones A* sobre 3.000 tableros por juego fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (Hunter, Guide); perceptrón multicapa 44-64-32 con ReLU y salida lineal sin sesgo (Challenger); redes de 24 unidades tanh con salida linear (Wayfinder, Longtail, Lodestone) |
| Parámetros totales | No es un modelo de parámetros en sentido estricto. El repositorio suministra 28.364 bytes de pesos originales repartidos en cinco ficheros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica, son políticas de juego) |
| Tipos de cuantización | No aplica. Los pesos se emiten como bytes tabulares (Q-learning) o float32 little-endian |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Binarios propietarios: `eye.bin` (224 bytes), `challenger.bin` (19.980 bytes), `wayfinder.bin` (1.248 bytes), `longtail.bin` (3.264 bytes), `lodestone.bin` (3.648 bytes), todos en formato propio documentado por el autor |

## Arquitectura y entrenamiento

Hunter y Guide son políticas Q-learning tabulares entrenadas sobre 12.000 duelos generados por simulación cada una (semilla 7192711). Cada política almacena únicamente la acción ganadora por cada uno de 112 estados, un byte por estado, y calcula la acción pública mediante división entera por el número de salidas legales, reservando el resto para la acción privada. Challenger es un clasificador compartido entrenado con 187.756 elecciones simuladas (semilla 6420371) minimizando entropía cruzada sobre respuestas legales; el fichero incluye las dimensiones 44, 64 y 32, dos capas ReLU con sesgo primero por neurona y una capa lineal de salida sin sesgo, con dos clasificadores en línea de decaimiento distinto que resumen el historial personal.

Las políticas de puzzles se entrenaron con 3.000 tableros por juego fuente (semillas 8101 a 8103) y una solución A* por tablero, omitiendo movimientos forzados. Wayfinder consume 11 características y produce una puntuación y 24 activaciones compartidas; Longtail y Lodestone se entrenaron con Wayfinder congelado para aprender correcciones independientes a partir de esas activaciones más 8 y 12 características respectivamente. La política sin escalar en `foundry/policy.js` suma Longtail en suelos hundibles y Lodestone hasta que la caja se acopla, y ninguna red se entrenó sobre el puzzle combinado Crossfade.

El autor documenta explícitamente que los pesos son congelados y que no contienen memoria ni trazas de juego de ninguna persona: todo el entrenamiento y la evaluación procede de simulación.

## Capacidades

- Toma de decisiones discreta en entornos de juego con acciones legales finitas.
- Predicción de la siguiente acción de un jugador humano mediante Challenger, con probabilidad condicional por cada respuesta legal.
- Selección de movimiento en puzzles de navegación y transporte de cajas con Wayfinder, Longtail y Lodestone.
- Generación de acciones públicas y privadas a partir de un estado del tablero (rankings de salidas y estado de bloqueo en `eye.bin`).
- Reproducción determinista de las decisiones con doble implementación: JavaScript sobre el juego real y Python/NumPy a partir de `features.json`.
- Estudio de transferencia entre tareas: el autor mide Wins en Longtail y Crossfade con y sin Longtail.
- No dispone de soporte de tool calling, function calling, razonamiento multi-paso genérico ni capacidades multilingües o multimodales.
- No emplea etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Investigación en aprendizaje por refuerzo con presupuesto mínimo: las políticas tabulares de Hunter y Guide permiten estudiar Q-learning y comparar extracción de acciones públicas y privadas con menos de un kilobyte de pesos por política, reproducible con `node console/train-eye.mjs`.
- Aprendizaje en línea en el navegador: Challenger integra dos clasificadores en línea con tasas de decaimiento distintas que resumen el historial personal, lo que permite ilustrar cómo un modelo adapta su comportamiento mientras la persona juega sin enviar datos a un servidor.
- Diseño de juegos y análisis de transferencia: las métricas públicas del autor (83,01% de acierto de Challenger frente a 71,37% del aprendiz en línea con Hunter sobre 33.751 elecciones no forzadas en 2.304 partidas) sirven de referencia para calibrar predictores de jugador y estudiar cómo una política especializada puede beneficiar o perjudicar en tareas combinadas (Longtail acierta 58 frente a 39 sin Longtail en Longtail/64, pero pierde en Crossfade: 83 frente a 119).
- Validación de reproducibilidad numérica: el flujo con `shasum -a 256 -c SHA256SUMS` y `node console/challenger-study.mjs fits 6420371` seguido de `cmp` permite verificar que una reimplementación en Python reproduce exactamente los bits de `challenger.bin`, útil para pipelines de CI que comprueban estabilidad numérica entre runtimes y build de BLAS.
- Educación en machine learning embebido: un conjunto total de 28.364 bytes cabe en cualquier página web y se ejecuta sin GPU ni servidor, adecuado para talleres y demostraciones de JavaScript en el navegador.
- Investigación sobre encuadre de puzzles con A*: los tableros generados con semillas 8101-8103 y las métricas con ventana de 64 y 256 movimientos permiten comparar políticas aprendidas frente a flood fill sin pesos (58 frente a 40 en Longtail, 83 frente a 70 en Crossfade).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Experimento | Política | Resultado |
|---|---|---|
| Predicción de la siguiente acción (33.751 elecciones no forzadas, 2.304 partidas) | Challenger | 83,01% de acierto |
| Predicción de la siguiente acción | Aprendiz en línea con Hunter | 71,37% de acierto |
| Puzzle Longtail / ventana 64 movimientos | Todas las habilidades aplicables | 58 victorias |
| Puzzle Longtail / ventana 64 movimientos | Sin Longtail | 39 victorias |
| Puzzle Longtail / ventana 64 movimientos | Flood fill sin pesos | 40 victorias |
| Puzzle Crossfade / ventana 256 movimientos | Todas las habilidades aplicables | 83 victorias |
| Puzzle Crossfade / ventana 256 movimientos | Sin Longtail | 119 victorias |
| Puzzle Crossfade / ventana 256 movimientos | Flood fill sin pesos | 70 victorias |

En Crossfade, Longtail rescató 27 salas pero perdió 63 que la política más simple sí resolvía. El comparativo del autor incluye las características suministradas a cada especialista y una puntuación heurística de solver filtrada por resolubilidad, por lo que los porcentajes no se generalizan a puzzles arbitrarios.

## Requisitos de hardware

- Inferencia: sin requisitos de GPU. La ejecución completa cabe en memoria principal y en el heap del navegador, dado el tamaño total de 28.364 bytes de pesos.
- GPU recomendadas: no aplica. El entrenamiento puntual documentado (`console/challenger-train.py`, `foundry/train.mjs`) puede ejecutarse en CPU; no se publican cifras de tiempo.
- Cabe en cualquier consumer GPU y también en dispositivo móvil o entorno sin aceleración.
- Despliegue: Node.js 24.12 o posterior para `node example.mjs`, y Python 3.13 con NumPy 2.3.3 mediante `uv run --no-project`; el propio juego se sirve como página estática de JavaScript.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo/alternativa | Naturaleza | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dead Air (sadasat/dead-air) | Políticas RL y de imitación para un juego concreto | 28.364 bytes en 5 ficheros | MIT | Hugging Face y Space público |
| Modelos de RL tabular genéricos (p. ej., Q-table de Gymnasium) | Q-learning tabular de propósito general | Descubierto por entorno | MIT/Apache | Bibliotecas estándar |
| Redes de políticas para juegos de navegador | Perceptrones entrenados por imitación | Kilobytes a megabytes | Variables | Repositorios de juegos específicos |
| Modelos de lenguaje pequeños (p. ej., 0,5 B a 1 B params) | LLM Transformer | Cientos de MB a GB | Variables | Hugging Face |

No se han publicado comparativas frente a modelos de la misma categoría en la información disponible; la tabla anterior es orientativa y las alternativas concretas figuran como "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos sociales; el proyecto no es un modelo de lenguaje.
- Riesgo de alucinación: no aplica como tal, pero las políticas dependen de características diseñadas a mano y de las acciones legales del juego, por lo que pueden fallar fuera de la distribución de tableros generados.
- Limitaciones de contexto o idioma: no hay ventana de contexto ni soporte idiomático; el modelo no procesa texto natural.
- Restricciones de licencia: MIT permite uso comercial y modificación, con obligación de incluir aviso de copyright y licencia; el repo incluye `SHA256SUMS` para verificar integridad.
- Caveats de producción: los pesos están congelados y no aprenden entre sesiones; el aprendizaje en línea ocurre en el dispositivo a partir de las interacciones de la persona jugadora. Reentrenar con `console/train-eye.mjs` o `foundry/train.mjs` sobrescribe cuatro ficheros de pesos y el manifiesto del puzzle, y el entrenamiento en coma flotante puede divergir entre runtimes y builds de BLAS.
- Las puntuaciones del autor sobre Crossfade y Longtail se obtuvieron con una búsqueda acotada filtrada por tableros resolubles y una estrategia de suma directa, no con el controlador afinado del juego, por lo que no deben extrapolarse sin recalibrar.
- No se dispone de idiomas, contexto, GPU recomendadas ni latencia documentados; el modelo no debe presentarse como un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sadasat/dead-air
- Space con los tres experimentos de Signal Lab: https://huggingface.co/spaces/sadasat/dead-air
- Consola jugable del juego: https://sadasant.github.io/dead-air/console/
- Documentación del código fuente en el propio repo: `console/broadcast.js`, `console/challenger.js`, `foundry/policy.js`, `example.mjs`, `example.py`
- Scripts de reproducción citados: `console/train-eye.mjs`, `console/challenger-train.py`, `console/challenger-study.mjs`, `console/return-signal.mjs`, `foundry/train.mjs`, `foundry/holdout.mjs`, `foundry/evaluate.mjs`
- Ficheros de integridad: `SHA256SUMS` en la raíz del repositorio
