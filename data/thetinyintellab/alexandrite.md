# TheTinyIntelLab/alexandrite

## Resumen

Alexandrite es un modelo logístico condicional de 1.599 coeficientes desarrollado por The Tiny Intelligence Lab (Animesh Singh y Arjun Vijay Prakash) que funciona como un prior de hábitos de movimiento para ajedrez orientado a predecir jugadas humanas. A diferencia de los motores tradicionales basados en búsqueda y evaluación, Alexandrite no busca la mejor jugada objetiva: puntúa cada movimiento legal de una posición dada con logits relativos que reflejan la probabilidad de que un jugador humano, con un nivel de Elo concreto, elija esa jugada.

El modelo forma parte del motor Alexandrite v1.0.0, que lo utiliza para ordenar candidatos dentro de grupos de atención y para ajustar su elección final cuando ha comprobado la respuesta del rival. Se entrenó con jugadas humanas de partidas de Lichess empleadas en el entrenamiento de Maia-2, sin usar Stockfish como fuente de objetivos. Su relevancia radica en que ofrece una alternativa ligera (ejecutable en CPU) para aplicaciones que necesitan comportamientos de ajedrez realistas, como entrenamiento adaptado al nivel del jugador, análisis de estilo o generación de oponentes con hábitos humanos.

No es un modelo de lenguaje ni un transformer: es un clasificador logístico lineal sobre características del tablero (pieza que mueve, casilla de destino, capturas, jaques, piezas colgadas, recapturas), por lo que su huella computacional es mínima y su despliegue no requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo logístico condicional (1.599 coeficientes) sobre características de la posición |
| Parametros totales | 1.599 coeficientes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado de entrada es una posición de ajedrez más el historial reciente para la característica de recaptura) |
| Tipos de cuantizacion | No disponible (checkpoint en `habits.npz`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; opera sobre notación de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (`habits.npz`), distribuido en el repositorio y en la release v1.0.0 |

## Arquitectura y entrenamiento

Alexandrite es un modelo logístico condicional que asigna logits relativos a cada movimiento legal de una posición de ajedrez. Las características de entrada incluyen la pieza que se mueve, la casilla de destino, si el movimiento es una captura, si da jaque, si deja piezas colgadas y si es una recaptura (para lo cual se emplea el último movimiento del historial). El modelo también condiciona sobre el rating del jugador que tiene el turno, de modo que la distribución de jugadas esperadas se desplaza según el nivel del jugador.

El checkpoint se ajustó a jugadas humanas de partidas de Lichess utilizadas en el entrenamiento de Maia-2, según se describe en el preprint de los autores. Stockfish no proporcionó objetivos de entrenamiento. El modelo se limita al prior de hábitos: la búsqueda, la evaluación y el componente de "estado de ánimo" de cuatro valores residen en el motor Alexandrite, no en este checkpoint. La precisión top-1 del prior en posiciones reservadas es del 36,7 %, y el motor completo Alexandrite v1 acertó 271 de 750 jugadas humanas (36,1 %) en posiciones reservadas de Maia-2, usando el rating registrado del jugador que mueve.

## Capacidades

- Puntuación de movimientos legales: devuelve logits relativos para cada jugada legal de una posición estándar de ajedrez.
- Condicionamiento por rating: ajusta la distribución de jugadas esperadas según el Elo del jugador que mueve.
- Uso de historial de movimientos: incorpora la última jugada para calcular la característica de recaptura.
- Integración en motor de ajedrez: ordena candidatos dentro de grupos de atención y ajusta la elección final del motor tras comprobar la respuesta del rival.
- Ejecución en CPU: no requiere GPU ni aceleradores.
- Distribución como binarios UCI y wheel de Python: disponible para Windows, macOS y Linux.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Generación de oponentes con hábitos humanos: el modelo puntúa jugadas legales condicionadas al rating del jugador, lo que permite construir bots que se comporten de forma realista en lugar de jugar de forma óptima, adecuado para entrenamiento y práctica.
- Análisis de estilo de juego: comparar las jugadas reales de un jugador con la distribución predicha por el modelo a su nivel para detectar desviaciones de estilo o cambios de nivel.
- Ordenación de candidatos en motores de ajedrez: el prior puede ordenar movimientos dentro de grupos de atención antes de la búsqueda, reduciendo el espacio explorado en motores que buscan jugadas plausibles para humanos.
- Ajuste de la elección final del motor: cuando el motor comprueba la respuesta del rival, el prior permite reordenar o corregir la jugada elegida hacia una opción más probable para un humano del nivel objetivo.
- Entrenamiento adaptativo: seleccionar ejercicios y posiciones donde el jugador comete errores frente a lo que el modelo esperaría a su rating, útil en plataformas de enseñanza.
- Investigación sobre comportamiento humano en ajedrez: estudiar sesgos y patrones de decisión por nivel, pieza y tipo de posición usando los coeficientes del modelo.
- Evaluación de modelos de ajedrez humano: usar el prior como línea base para medir hasta qué punto otro modelo reproduce jugadas humanas en posiciones reservadas.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Top-1 accuracy del prior | 36,7 % | Posiciones reservadas |
| Aciertos del motor Alexandrite v1 | 271 de 750 (36,1 %) | Posiciones reservadas de Maia-2, con el rating registrado del jugador que mueve |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el checkpoint es un archivo NPZ de 1.599 coeficientes y se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier equipo: el requisito principal es un entorno con Python 3.14 según el ejemplo oficial (con `uv`), o los binarios UCI para escritorio.
- Opciones de despliegue: wheel de Python (`alexandrite-1.0.0-py3-none-any.whl`), binarios UCI para Windows, macOS y Linux, y carga directa de `habits.npz` mediante el ejemplo del repositorio.
- Latencia y throughput: no disponibles; al ser un modelo logístico lineal, la inferencia es de coste despreciable frente a la generación de movimientos legales y la búsqueda del motor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alexandrite (prior) | Logístico condicional | 1.599 coeficientes | No disponible | 36,7 % top-1 en posiciones reservadas | Apache 2.0 | Hugging Face y release v1.0.0 |
| Maia-2 | Red neuronal de ajedrez | No disponible en la información | No disponible | No disponible en la información | No disponible en la información | Proyecto separado (arXiv:2409.20553) |
| Stockfish | Motor de búsqueda y evaluación | No aplica | No aplica | No disponible en la información | No disponible en la información | No disponible en la información |

La comparación directa con Maia-2 y Stockfish no es equivalente: Maia-2 es una red neuronal de predicción de jugadas humanas y Stockfish es un motor de búsqueda orientado a la mejor jugada objetiva, mientras que Alexandrite es un prior lineal de hábitos que se integra dentro de un motor. No se dispone de datos suficientes para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Una puntuación alta indica una jugada que el modelo espera que juegue una persona, no una jugada de buena calidad; no estima calidad, probabilidad de victoria ni rating.
- El checkpoint contiene únicamente el prior de hábitos; la búsqueda, la evaluación y el componente de estado de ánimo de cuatro valores residen en el motor Alexandrite.
- El modelo se ha evaluado en ajedrez estándar; no hay evidencia de funcionamiento en variantes.
- Los logits no tienen calibración de probabilidad demostrada.
- No se documentan sesgos específicos, pero el entrenamiento con partidas de Lichess implica que los hábitos aprendidos reflejan la población de esa plataforma.
- La licencia Apache 2.0 cubre los pesos originales de Alexandrite; las partidas de entrenamiento y los pesos de Maia-2 se distribuyen por separado bajo sus propios proyectos.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/alexandrite
- Release v1.0.0: https://github.com/TheTinyIntelLab/alexandrite/releases/tag/v1.0.0
- Repositorio de código: https://github.com/TheTinyIntelLab/alexandrite
- Preprint: https://github.com/TheTinyIntelLab/alexandrite/blob/main/paper/main.pdf
- The Tiny Intelligence Lab: https://thetinyintelligencelab.vercel.app/
- Maia-2 (arXiv): https://arxiv.org/abs/2409.20553
- Base de datos de Lichess: https://database.lichess.org/
