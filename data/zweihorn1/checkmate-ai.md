# Zweihorn1/checkmate-ai

## Resumen

checkmate-ai es una familia de siete modelos transformer de pequeno tamano disenados para predecir el movimiento que un jugador humano elegiria en una posicion de ajedrez dada. Lo desarrolla el usuario Zweihorn1 y se distribuye bajo licencia MIT. A diferencia de los motores de ajedrez clasicos, que buscan jugadas optimas mediante busqueda, estos modelos no realizan busqueda: aprenden a imitar el comportamiento humano en un rango de nivel (Elo) concreto, lo que los hace utiles para modelado cognitivo, analisis de partidas y generacion de jugadas realistas.

El repositorio contiene seis modelos organizados por banda de Elo (en torno a 1200, 1400 y 1600) y por tamano: tres configuraciones de 1,2 millones de parametros (d_model 128, 4 capas) y tres de 5,6 millones (d_model 256, 6 capas). Ademas incluye una carpeta `early/` con los experimentos iniciales previos al pipeline por bandas de Elo. El modelo lee una posicion en formato FEN codificada en 69 tokens y puntua los 1968 movimientos posibles en notacion UCI, enmascarando los ilegales.

La relevancia actual reside en su enfoque de prediccion de movimiento humano por nivel de habilidad, un area de investigacion activa (relacionada con propuestas como Maia) que combina ajedrez, aprendizaje profundo y modelado del comportamiento. Su tamano reducido permite entrenamiento e inferencia en hardware modesto, y su empaquetado (pesos, configuracion, manifiesto de dataset y metricas) facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder sobre tokens de posicion FEN) |
| Parametros totales | 1,2 M (d128x4) y 5,6 M (d256x6) segun variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 69 tokens (posicion FEN) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (dominio ajedrez; entrada FEN, salida UCI) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch, incluye pesos, configuracion y metricas finales) |

## Arquitectura y entrenamiento

La arquitectura es un transformer descrito en `model/transformer.py` del repositorio de codigo; los hiperparametros completos se almacenan en cada `model.pt` bajo la clave `config`. La entrada es una posicion FEN tokenizada en 69 tokens mediante el tokenizer del repositorio, y la salida es una puntuacion sobre los 1968 movimientos UCI posibles con mascara de ilegalidad. Existen dos escalas: d_model 128 con 4 capas (1,2 M parametros) y d_model 256 con 6 capas (5,6 M parametros).

El entrenamiento usa partidas rapidas valoradas de la base de datos abierta de Lichess (julio a septiembre de 2026 para entrenamiento, octubre de 2026 para test), filtradas a partidas donde ambos jugadores estan a mas o menos 50 puntos Elo del centro de la banda y que duran al menos 10 plies. Cada banda emplea aproximadamente 1 millon de partidas y 60 millones de posiciones. El dataset Lichess es CC0. La metrica de validacion es la coincidencia top-1 y top-5 con el movimiento realmente jugado; no se menciona RLHF ni DPO, sino aprendizaje supervisado de imitacion.

## Capacidades

- Prediccion del movimiento humano mas probable en una posicion dada, condicionada a una banda de Elo (1200, 1400, 1600).
- Puntuacion de los 1968 movimientos UCI con enmascaramiento de jugadas ilegales.
- Salida de ranking top-1 y top-5 de jugadas plausibles para un nivel de habilidad concreto.
- Modelado de estilo y errores tipicos de jugadores de un rango Elo determinado.
- No realiza busqueda ni evaluacion posicional de fuerza; imita, no juega de forma optima.
- No dispone de tool calling, capacidades de agente, vision, audio ni multilingues.

## Casos de uso

- Analisis de partidas por nivel: dado un FEN y el Elo del jugador, el modelo indica que jugada era la mas probable para ese nivel, permitiendo detectar desviaciones de estilo o errores atipicos.
- Generacion de jugadas realistas para entrenamiento: crear posiciones y lineas que reflejen el juego de aficionados de 1200-1600 Elo para ejercicios de tactica o aperturas.
- Modelado cognitivo y estudios de comportamiento: comparar la distribucion de jugadas del modelo con la de jugadores reales para investigar sesgos y patrones de decision por nivel.
- Motores de entrenamiento personalizados: construir un sparring que juegue al nivel del usuario, seleccionando la variante de Elo adecuada y muestreando entre las jugadas top-k.
- Deteccion de trampas o anomalias: comparar la jugada real con la prediccion del modelo para el Elo declarado; desviaciones sistematicas hacia jugadas de mayor nivel pueden senalar asistencia externa.
- Anotacion automatica de partidas: etiquetar jugadas como tipicas o atipicas para el nivel del jugador en plataformas de ajedrez o materiales docentes.
- Investigacion en imitacion de comportamiento: usar los modelos como linea base ligera (1,2-5,6 M parametros) para experimentos de prediccion de acciones humanas en dominios discretos.

## Benchmarks y rendimiento

Datos de validacion publicados en la model card (coincidencia con el movimiento jugado):

| Variante | Elo | Parametros | Val top-1 | Val top-5 |
|---|---|---:|---:|---:|
| elo1200_d128x4 | 1150-1250 | 1,2 M | 43,3 % | 80,7 % |
| elo1400_d128x4 | 1350-1450 | 1,2 M | 43,7 % | 81,4 % |
| elo1600_d128x4 | 1550-1650 | 1,2 M | 43,5 % | 81,5 % |
| elo1200_d256x6 | 1150-1250 | 5,6 M | 50,7 % | 87,7 % |
| elo1400_d256x6 | 1350-1450 | 5,6 M | 51,5 % | 88,7 % |
| elo1600_d256x6 | 1550-1650 | 5,6 M | 52,3 % | 89,4 % |

La model card indica que la carpeta `benchmark/` compara todos los modelos con Maia-2 sobre partidas reservadas de octubre de 2026 (precision de coincidencia de movimientos), pero no se incluyen los resultados numericos de esa comparacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cualquiera de las variantes; los modelos de 1,2 M y 5,6 M parametros ocupan unos pocos MB en precision completa.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe holgadamente en GPU de consumo (GTX 1060, RTX 3060, RTX 4090) y en CPU.
- Despliegue: la model card solo documenta uso mediante PyTorch y el repositorio `checkmate_ai` (clonado con `uv sync` y descarga via `hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| checkmate-ai | 1,2-5,6 M | Prediccion de movimiento humano por banda Elo | 69 tokens (FEN) | MIT | Hugging Face |
| Maia-2 | no disponible | Prediccion de movimiento humano por nivel | no disponible | no disponible | Referenciado en la model card como comparador |
| Motores clasicos (Stockfish, Leela) | variable | Busqueda y juego optimo | no aplica | GPL / otras | Amplia |

La model card menciona a Maia-2 como referencia de comparacion en la carpeta `benchmark/`, pero no se aportan cifras de dicha comparacion ni especificaciones detalladas de Maia-2 en la informacion disponible. Los motores clasicos no son comparables en objetivo: buscan la mejor jugada, no imitar al humano.

## Limitaciones y advertencias

- Los modelos imitan movimientos humanos de una fuerza determinada; no estan disenados para jugar bien al ajedrez y no realizan busqueda.
- La precision se mide como acuerdo con el movimiento realmente jugado, no como calidad de la jugada.
- Cobertura limitada a tres bandas de Elo (en torno a 1200, 1400 y 1600); no hay variantes para niveles muy bajos o de maestro.
- Entrenados solo con partidas rapidas de Lichess de un periodo concreto (2026-07 a 2026-09); pueden no generalizar a otros formatos, plataformas o epocas.
- Entrada restringida a posiciones FEN de 69 tokens; sin soporte para variantes de ajedrez ni contextos mas alla de la posicion.
- No se documentan sesgos especificos, pero al aprender de una poblacion concreta de Lichess pueden reproducir sesgos de esa comunidad.
- Riesgo de alucinacion en el sentido de jugadas plausibles pero no optimas; el enmascaramiento de ilegales reduce, pero no elimina, salidas poco realistas en posiciones raras.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa.
- No se han publicado resultados de cuantizacion ni de despliegue en motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zweihorn1/checkmate-ai
- Repositorio de codigo: https://github.com/Zweihorn1/checkmate_ai
- Base de datos de Lichess: https://database.lichess.org/
- Licencia CC0 del dataset: https://creativecommons.org/publicdomain/zero/1.0/
