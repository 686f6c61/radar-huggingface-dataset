# TheTinyIntelLab/alexandrite

## Resumen

Alexandrite es un modelo estadístico ligero desarrollado por The Tiny Intelligence Lab que predice el movimiento humano en ajedrez. No es un motor de ajedrez convencional ni un modelo de lenguaje: es un prior de hábitos de movimiento, un modelo logístico condicional con 1.599 coeficientes que puntúa cada jugada legal de una posición dada según la probabilidad de que un humano de una determinada valoración la juegue. Se distribuye como checkpoint `habits.npz` y se integra en un motor de ajedrez completo que utiliza estas puntuaciones para ordenar candidatos y ajustar su elección final.

El modelo se enmarca en la línea de investigación sobre imitación del comportamiento humano en ajedrez, relacionada con Maia-2 (arXiv:2409.20553), cuyos datos de entrenamiento (partidas de Lichess) se emplearon para ajustar los coeficientes. A diferencia de Stockfish, que optimiza la calidad de la jugada, Alexandrite modela el sesgo humano: qué mueve una persona real, no qué mueve mejor. Esto lo hace útil para entrenamiento, análisis de estilo, generación de oponentes realistas y estudios de comportamiento.

El repositorio tiene un tamaño de 0,0 GB (el checkpoint es un fichero NPZ de coeficientes, no pesos neuronales), no declara pipeline ni idiomas, y se publica bajo licencia Apache 2.0. La relevancia actual reside en su carácter reproducible, su ejecución en CPU y su enfoque estadístico interpretable frente a los grandes transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo logístico condicional (regresión logística multinomial sobre jugadas legales) |
| Parámetros totales | 1.599 coeficientes |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; usa posición e historial de jugadas) |
| Tipos de cuantización | no disponible (coeficientes en NPZ, sin cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | NPZ (`habits.npz`) |

## Arquitectura y entrenamiento

Alexandrite es un modelo logístico condicional que produce logits relativos de elección humana sobre el conjunto de jugadas legales de una posición. Sus 1.599 coeficientes operan sobre características extraídas de la posición: la pieza que se mueve, la casilla de destino, capturas, jaques, piezas colgadas y una característica de recaptura que requiere la última jugada del historial. La entrada es un tablero de ajedrez estándar más la valoración del jugador que mueve; la salida es una puntuación por jugada legal.

El checkpoint se ajustó a movimientos humanos de partidas de Lichess utilizadas para el entrenamiento de Maia-2, según el preprint del proyecto. Stockfish no proporcionó objetivos de entrenamiento. El modelo es puramente un prior de movimiento: la búsqueda, la evaluación y el mecanismo de "mood" de cuatro valores residen en el motor, no en el checkpoint. No hay RLHF, DPO ni decodificación especulativa; la innovación es el uso del prior para ordenar candidatos dentro de grupos de atención y modular la elección final cuando se comprueba la réplica del oponente.

## Capacidades

- Predicción de movimiento humano: puntúa cada jugada legal con logits relativos de elección humana.
- Condicionamiento por valoración: la puntuación depende de la valoración del jugador que mueve.
- Uso del historial: la característica de recaptura emplea la última jugada para afinar la predicción.
- Integración en motor: ordena candidatos dentro de grupos de atención y ajusta la elección final.
- Ejecución en CPU: el checkpoint es un NPZ de coeficientes, sin requisitos de GPU.
- Reproducibilidad: hashes de checkpoint y ficheros de release documentados.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Entrenamiento de ajedrecistas: el modelo predice qué jugaría un humano de una valoración dada, lo que permite generar ejercicios de "adivina el movimiento del rival" ajustados al nivel del alumno.
- Oponentes realistas en aplicaciones: integrado en el motor, produce respuestas que imitan hábitos humanos en lugar de juego óptimo, adecuado para partidas casuales y didácticas.
- Análisis de estilo: comparar la distribución de jugadas predicha con las jugadas reales de un jugador para estudiar desviaciones de hábito.
- Investigación en comportamiento: estudiar sesgos de movimiento (capturas, jaques, recapturas) por franjas de valoración de forma interpretable con 1.599 coeficientes.
- Generación de datos sintéticos de partidas humanas: usar el prior para muestrear jugadas plausibles a nivel humano en pipelines de aumento de datos.
- Docencia de ajedrez: explicar por qué un humano elige una jugada concreta a partir de las características del modelo (pieza, destino, captura, jaque).
- Benchmarking de motores: emplear la coincidencia con movimientos humanos como métrica complementaria a la fuerza de juego.

## Benchmarks y rendimiento

| Métrica | Alexandrite (prior solo) | Motor completo Alexandrite | Stockfish 19 (referencia externa) |
|---|---|---|---|
| Top-1 accuracy en posiciones retenidas | 36,7 % | no disponible | no disponible |
| Coincidencia con movimientos humanos (750 posiciones) | no disponible | 271 movimientos | 308 movimientos |

El benchmark de 750 posiciones compara el motor completo (búsqueda más rápida, evaluación ajustada y prior de hábitos) con el motor anterior (243 movimientos). La comparación del motor completo combina varios cambios y no aísla la contribución del checkpoint.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, pero no es necesario; el checkpoint es un NPZ de coeficientes.
- Opciones de despliegue: ejecución directa con Python 3.14 y `uv`; release de escritorio y UCI para jugar contra el motor.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo logístico sobre jugadas legales, la inferencia es de bajo coste.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alexandrite | Logístico condicional | 1.599 coeficientes | no aplica | Prior de hábitos humanos | Apache 2.0 | Hugging Face + GitHub |
| Maia-2 | Red neuronal | no disponible | no aplica | Imitación de movimiento humano | no disponible | Proyecto separado |
| Stockfish 19 | Motor alfa-beta/NNUE | no disponible | no aplica | Fuerza de juego óptima | GPL | Código abierto |

Maia-2 es la referencia directa en imitación humana y fuente de los datos de entrenamiento; Stockfish es la referencia externa de fuerza. Alexandrite se distingue por su interpretabilidad y su coste mínimo de ejecución.

## Limitaciones y advertencias

- Una puntuación alta indica una jugada esperada, no una jugada de calidad; no estima probabilidad de victoria ni valoración.
- El checkpoint contiene solo el prior de movimiento; búsqueda, evaluación y el mecanismo de mood residen en el motor.
- Los logits no tienen calibración probabilística demostrada.
- Evaluado únicamente en ajedrez estándar; no hay evidencia en variantes.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Riesgo de sesgo derivado de la distribución de partidas de Lichess empleadas en el ajuste.
- Licencia Apache 2.0 para los pesos; las partidas de entrenamiento y los pesos de Maia-2 se distribuyen por separado bajo sus propias licencias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de adopción no demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/alexandrite
- Preprint: https://github.com/TheTinyIntelLab/alexandrite/blob/v0.2.0/paper/main.pdf
- Código fuente: https://github.com/TheTinyIntelLab/alexandrite/tree/ffa7505ce9397afd5c952867ff53e465e62876ff
- Release v0.2.0 (escritorio y UCI): https://github.com/TheTinyIntelLab/alexandrite/releases/tag/v0.2.0
- Benchmark de 750 posiciones: https://github.com/TheTinyIntelLab/alexandrite/blob/v0.2.0/benchmarks.md
- The Tiny Intelligence Lab: https://thetinyintelligencelab.vercel.app/
- Paper Maia-2: https://arxiv.org/abs/2409.20553
- Base de datos Lichess: https://database.lichess.org/
