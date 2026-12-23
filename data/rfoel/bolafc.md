# rfoel/bolafc

## Resumen

bolafc es un conjunto de redes neuronales pequeñas entrenadas para jugar partidos de fútbol 11 contra 11 dentro de Bola FC, un videojuego de fútbol 3D que se ejecuta en el navegador. Lo desarrolla el usuario rfoel y lo publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni un modelo de visión: es una política de refuerzo (reinforcement learning) que decide acciones de jugadores en un simulador con física propia. Una red de 32.337 parámetros se comparte entre los diez jugadores de campo, y otra de 10.705 parámetros controla al portero.

El interés del proyecto es doble. Por un lado, demuestra cómo entrenar políticas multiagente compactas (menos de 50.000 parámetros en total) mediante imitación seguida de self-play con MAPPO, algo relevante para quien investigue RL aplicado a juegos y simulación. Por otro lado, publica los pesos exactos que se despliegan en producción en el juego, junto con casos de prueba (`cases.json`) y el código PyTorch de la red, lo que permite verificar la inferencia fuera del simulador.

Es importante subrayar que estas redes solo tienen sentido dentro de la física de Bola FC. No modelan fútbol real ni predicen partidos reales, aunque parte de su calibración de física y posicionamiento se derivó de datos de tracking del Mundial de 2022 (PFF), que no se incluyen en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña en PyTorch con capas compartidas por jugador y agregación por equipo (suma y máximo); no es un transformer |
| Parametros totales | 32.337 (jugadores de campo) + 10.705 (portero) = 43.042 en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la observación es un vector fijo de 438 números por equipo) |
| Tipos de cuantizacion | No disponible; pesos en float32 en el repo y enteros de 16 bits en el juego |
| Idiomas soportados | No aplica (modelo de RL, no de lenguaje); etiquetado como pt y en |
| Licencia | MIT |
| Formato de pesos | safetensors (`facil.safetensors`, `medio.safetensors`, `dificil.safetensors`, `goleiro.safetensors`) |

## Arquitectura y entrenamiento

La política de jugadores de campo recibe una observación de 438 números por equipo: 22 × 17 valores por jugador (posición, velocidad, slot en la formación, resistencia, atributos, estado en el campo, posesión, etc.), 14 valores del partido (posición y velocidad del balón, marcador, tiempo restante, línea de fuera de juego, etc.) y 10 × 5 valores sobre los posibles pases del jugador con balón. Cada jugador procesa esta información desde su propia perspectiva a través de las mismas capas pequeñas, y las representaciones se agregan por equipo mediante suma y máximo. La salida son logits sobre 42 acciones posibles (12 tipos de acción más pases rasos, bombeados y en profundidad a cada uno de los diez compañeros) y un vector de velocidad de 2 componentes para la acción "move", en unidades de 8 m/s con ataque hacia +x. La red del portero decide dónde colocarse, cuándo salir y a quién pasar; los reflejos y las estiradas son reglas escritas a mano en el juego, igual que las jugadas a balón parado.

El entrenamiento fue por fases. Primero se calibró la física del juego (aceleración, frenado, giro, vuelo y fricción del balón) con el dataset de tracking del Mundial 2022 de PFF, y se congeló. Después, una red separada de 9.272 parámetros aprendió posicionamiento sin balón a partir de 64 partidos. Con esa base, la red de jugadores de campo imitó a la IA escrita a mano durante 560 partidos, dando lugar a los pesos `facil`. Finalmente se aplicó self-play con MAPPO contra las IA escritas a mano y versiones anteriores de sí misma, durante aproximadamente 1 hora y 45 minutos y más de 10.000 partidos en un Apple M5, con un crítico que solo existe en entrenamiento. La recompensa combina goles, un potencial pequeño por tener y avanzar el balón y un coste por perderlo; la función de pérdida añade un coste por correr y un término que mantiene la red cerca de la imitación para no olvidar el posicionamiento. El portero siguió la misma receta: imitación de un profesor (posición mediana medida en el Mundial más reglas simples) y 45 minutos de juego. Los scripts de entrenamiento y el dataset de PFF no se incluyen en el repositorio.

## Capacidades

- Control de diez jugadores de campo con una única red de pesos compartidos y un portero con red propia.
- Toma de decisiones a 10 Hz: 12 tipos de acción (moverse, ir al balón, entrar al tackle, cuatro tipos de disparo, centro, regate a cada lado, amago y despeje) más pases rasos, bombeados y en profundidad a cada compañero.
- Enmascaramiento de acciones no posibles antes de aplicar softmax y muestrear, tal como indica la model card.
- Tres niveles de dificultad empaquetados: `facil` (solo imitación), `medio` (mezcla de fácil y difícil) y `dificil` (tras self-play).
- Aprendizaje multiagente con MAPPO y crítico centralizado solo en entrenamiento.
- Verificación de inferencia offline mediante `model.py` y `cases.json`, que comprueba que las salidas coinciden con las que debe dar el juego.
- No dispone de generación de texto, visión, tool calling ni razonamiento multi-paso fuera del bucle de decisión del simulador.

## Casos de uso

- Investigación en RL multiagente: como banco de pruebas reproducible de MAPPO con pesos compartidos entre agentes, útil para estudiar estabilidad de self-play y equilibrio entre imitación y exploración en un entorno de fútbol simulado.
- Estudio de políticas compactas: con 43.042 parámetros en total, sirve para analizar cuánta capacidad expresiva necesita una política para jugar fútbol 11 en un simulador con física propia, y para comparar arquitecturas de agregación por equipo (suma y máximo).
- Integración en el propio Bola FC: los pesos son exactamente los que se despliegan en el juego, por lo que cualquier modificación del simulador puede validarse ejecutando `python model.py` contra `cases.json` antes de publicar.
- Análisis de posicionamiento derivado de datos reales: la red de 9.272 parámetros aprendida de 64 partidos del Mundial 2022 permite estudiar cómo se traduce el posicionamiento sin balón observado en partidos reales a un entorno simulado.
- Evaluación de porteros y disparos: las tablas de conversión de tiros a gol por distancia y por tipo de portero permiten comparar políticas de portero (reglas escritas a mano frente a la red entrenada) en condiciones controladas con semillas no usadas en entrenamiento.
- Docencia y divulgación de RL: el tamaño reducido y la disponibilidad de tres niveles de dificultad hacen del modelo un ejemplo manejable para explicar imitación, self-play y recompensas conformadas en un curso o taller.
- Reutilización como referencia en proyectos de juegos deportivos en navegador: quien desarrolle un simulador propio puede tomar la interfaz de observación (438 números) y el esquema de acciones como punto de partida, siempre que reconstruya su propia observación y máscara de acciones.

## Benchmarks y rendimiento

Resultados medidos en el simulador del juego, con lados intercambiados y semillas no usadas en entrenamiento. Formato victorias-derrotas-empates (W-D-L):

| Enfrentamiento | Partidos | Resultado |
|---|---|---|
| `dificil` frente a la IA escrita a mano anterior del juego | 512 | 345-156-11 |
| `dificil` frente a esa IA con posicionamiento aprendido del Mundial | 512 | 261-215-36 |
| `dificil` con este portero frente a la IA anterior, completo | 128 | 76-39-13 |

Las dos primeras filas se midieron con el portero escrito a mano anterior en ambos lados.

Tiros a puerta que acaban en gol, por distancia:

| Desde | Mundial 2022 | Portero anterior | Este portero |
|---|---|---|---|
| Menos de 11 m | 52% | 39% | 44% |
| 11 a 18 m | 23% | 21% | 31% |
| 18 a 25 m | 14% | 18% | 19% |
| 25 m o más | 12% | 11% | 28% |
| Rebote | 46% | 37% | 61% |
| Total | 35% | 23% | 33% |

El reflejo del portero se ajustó a mano para el total, junto con esta red.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable. Con 43.042 parámetros en float32, los pesos ocupan menos de 200 KB; la observación por equipo son 438 números.
- GPU recomendadas: no se necesita GPU. El entrenamiento se realizó en un Apple M5; la inferencia puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU de consumo, y también en CPU y en dispositivos móviles o navegador.
- Opciones de despliegue: PyTorch directo con `model.py` y `load(name)`; el juego usa los pesos en enteros de 16 bits. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que las decisiones se toman a 10 por segundo dentro del juego.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia interna del propio proyecto, los tres niveles de dificultad comparten arquitectura (32.337 parámetros) y difieren en el entrenamiento: `facil` solo imitación, `medio` mezcla de fácil y difícil, y `dificil` tras self-play con MAPPO. El portero (10.705 parámetros) se usa en todos los niveles.

## Limitaciones y advertencias

- Cualquier cambio en la física del juego puede hacer que jueguen mal; los pesos están acoplados al simulador de Bola FC.
- No modelan fútbol real ni predicen partidos reales; el dataset de tracking del Mundial 2022 solo se usó para calibrar física y posicionamiento.
- Disparan mucho más que equipos reales: 1,85 tiros por minuto de balón en juego frente a 0,40 en el Mundial (la model card se corta en ese punto).
- Para usar los pesos fuera del juego hay que construir la observación (438 números) y la máscara de acciones posibles por cuenta propia, porque el código y el simulador del juego no son públicos.
- Los reflejos y las estiradas del portero, así como las jugadas a balón parado, son reglas escritas a mano, no aprendidas.
- El repositorio no incluye los scripts de entrenamiento ni el dataset de PFF; `cases.json` contiene jugadores en posiciones aleatorias, no datos de tracking.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte del autor.
- No se han documentado sesgos ni tasas de alucinación, porque no es un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/rfoel/bolafc
- Juego Bola FC: https://bolafc.com
- Dataset de tracking del Mundial 2022 de PFF: mencionado en la model card, sin enlace directo disponible
