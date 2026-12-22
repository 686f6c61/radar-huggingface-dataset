# zamiulrashid/SuperZero

## Resumen

SuperZero es un agente de tipo AlphaZero para Ultimate Tic-Tac-Toe (UTTT), un juego de tablero de dos jugadores con un espacio de estados mucho mayor que el tres en raya clasico. Lo desarrolla el autor independiente Zamiul Rashid y se publica en Hugging Face bajo licencia MIT. El modelo combina una red neuronal convolucional de 1.560.835 parametros con una busqueda en arbol Monte Carlo (MCTS) para seleccionar jugadas.

La red recibe el tablero a dos escalas (una rejilla de 9x9 de celdas y otra de 3x3 de tableros locales) codificada en 289 caracteristicas expandidas a 8 planos de 9x9 desde el punto de vista del jugador que mueve. Produce 81 logits de politica (una por accion posible) y un valor escalar en [-1, 1] que estima la ventaja de la posicion; ademas entrena una cabeza de valor-accion que se expone mediante `model.forward_all`.

Su relevancia es practica para quien investiga o ensena busqueda con aprendizaje por refuerzo: el repositorio incluye pesos en safetensors, ONNX y checkpoints propios, codigo de reglas y definicion de red, y una evaluacion reproducible con intervalos bootstrap. No es un modelo de lenguaje ni un modelo multimodal; es un agente de juego de proposito especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder convolucional estilo U-Net con bloques residuales |
| Parametros totales | 1.560.835 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es un estado de tablero fijo de 289 caracteristicas) |
| Tipos de cuantizacion | No disponible (pesos publicados en precision nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de juego) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, checkpoints `.pt` (PyTorch pickle) |
| Entrada | 289 caracteristicas, expandidas a 8 planos de 9x9 |
| Salidas | 81 logits de politica y un valor en [-1, 1]; cabeza de valor-accion adicional |
| Tamano por fichero | Aproximadamente 6 MB por fichero de pesos |
| Tamano del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

La red es un encoder-decoder convolucional de estilo U-Net con bloques residuales, disenado para procesar simultaneamente las dos escalas del Ultimate Tic-Tac-Toe: la rejilla de 9x9 celdas y la de 3x3 tableros locales. La codificacion de entrada parte de 289 caracteristicas que se reorganizan en 8 planos de 9x9, siempre desde la perspectiva del jugador que tiene el turno, lo que aporta invariancia respecto al color de las fichas. La salida consta de 81 logits de politica (una accion es `tablero * 9 + celda`) y un valor escalar en [-1, 1]; el metodo `forward_all` devuelve ademas la cabeza de valor-accion entrenada.

El entrenamiento sigue el esquema AlphaZero: primero se generaron 150.000 partidas de arranque (bootstrap) y despues se ejecutaron 6.000 iteraciones en linea con 96.000 partidas programadas. Los oponentes durante el entrenamiento fueron el propio modelo, snapshots anteriores, bots de busqueda clasica, MCTS de OpenSpiel y uttt.ai. La red guia una busqueda MCTS en tiempo de inferencia; la evaluacion publicada usa 512 simulaciones MCTS por jugada. No se documenta el uso de RLHF ni DPO, que no aplican a este dominio.

## Capacidades

- Seleccion de jugadas en Ultimate Tic-Tac-Toe mediante politica de 81 acciones y valoracion de posicion.
- Busqueda en arbol Monte Carlo (MCTS) guiada por la red, con presupuesto de simulaciones configurable.
- Evaluacion de posiciones: devuelve un valor en [-1, 1] desde la perspectiva del jugador que mueve.
- Cabeza de valor-accion adicional accesible via `model.forward_all`.
- Inferencia en PyTorch (safetensors o checkpoint propio) y en ONNX Runtime sin dependencia de PyTorch.
- Integracion con el repositorio de codigo del proyecto, que aporta reglas del juego, codificacion de estados y comandos de torneo.
- No soporta tool calling, agentes multi-paso fuera del juego, capacidades multilingues, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: SuperZero sirve como caso de estudio reproducible de AlphaZero en un juego de tablero con espacio de estados grande; el repositorio incluye el codigo de entrenamiento y evaluacion para replicar el pipeline.
- Evaluacion de algoritmos de busqueda: al estar separadas la red de politica/valor y el MCTS, se puede medir el efecto de distintos presupuestos de simulaciones (por ejemplo, comparar 128 frente a 512 simulaciones por jugada) sobre la fuerza de juego.
- Ensenanza de MCTS y redes de politica: el modelo permite ilustrar como una red pequena de 1,56 millones de parametros guia una busqueda en arbol y como se combinan politica y valor.
- Servicio web de demostracion: el proyecto publica una imagen Docker (`ghcr.io/zamiul-rashid/super-tic-tac-toe:latest`) que expone el juego en el navegador en el puerto 8000, util para demos y pruebas de integracion.
- Benchmarking de motores de juego: el modelo puede actuar como oponente de referencia frente a bots clasicos como AlphaBeta a distintas profundidades (4, 6 y 10) o MCTS de OpenSpiel, con protocolos de torneo reproducibles.
- Inferencia ligera sin PyTorch: la version ONNX de aproximadamente 6 MB permite desplegar el agente en entornos donde no se quiere instalar el stack de PyTorch, por ejemplo en un contenedor pequeno o en un servicio de inferencia en CPU.
- Generacion de datos de entrenamiento: al ser un agente entrenado por self-play, puede usarse para generar partidas etiquetadas con politica y valor que sirvan de datos para entrenar o ajustar otros modelos de UTTT.

## Benchmarks y rendimiento

Todos los resultados corresponden a la red final con 512 simulaciones MCTS por jugada, asientos espejados y 20 partidas por oponente. Los intervalos son intervalos bootstrap del 95 % sobre pares de aperturas.

| Oponente | V-E-D | Puntuacion | Intervalo 95 % |
|---|---:|---:|---:|
| uttt.ai, 128 simulaciones | 6-10-4 | 55,0 % | 35-75 % |
| Ejecucion historica, iteracion 6000 | 9-9-2 | 67,5 % | 52,5-82,5 % |
| AlphaBeta profundidad 10, limite de 50M nodos | 16-2-2 | 85,0 % | 72,5-95 % |
| AlphaBeta profundidad 6 | 17-2-1 | 90,0 % | 77,5-100 % |
| AlphaBeta profundidad 4 | 20-0-0 | 100 % | No aplica (todas ganadas) |
| OpenSpiel MCTS, 100 simulaciones | 20-0-0 | 100 % | No aplica (todas ganadas) |

En un round robin de 1.560 partidas con 13 participantes, la red quedo primera con un Elo relativo a la pool de 2489 ± 74 (AlphaBeta profundidad 4 fijado en 1500). uttt.ai quedo segundo con 2385 ± 69.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,56 millones de parametros y ficheros de pesos de unos 6 MB, la red ocupa del orden de decenas de MB en memoria, incluido el overhead del runtime.
- GPU recomendadas: no se requieren GPU; el modelo funciona en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero el cuello de botella real es el numero de simulaciones MCTS, no la red.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: PyTorch con safetensors o checkpoint `.pt`, ONNX Runtime, y la imagen Docker del proyecto para el servicio web de demostracion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La latencia dependera del presupuesto de simulaciones MCTS (512 en la evaluacion publicada) y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperZero | 1.560.835 | Estado de tablero UTTT (289 caracteristicas) | Elo relativo a pool 2489 ± 74; 55 % frente a uttt.ai | MIT | Hugging Face, safetensors/ONNX/`.pt`, codigo en GitHub |
| uttt.ai | No disponible | No disponible | Segundo en el round robin, Elo 2385 ± 69 | No disponible | Servicio externo |
| OpenSpiel MCTS | No aplica (sin red) | No disponible | 0-20 frente a SuperZero con 100 simulaciones | No disponible | Libreria OpenSpiel |
| AlphaBeta (profundidad 4/6/10) | No aplica (sin red) | No disponible | 0-20, 1-17-2 y 2-16-2 frente a SuperZero | No disponible | Implementacion del proyecto |

## Limitaciones y advertencias

- Cada enfrentamiento consta de solo 20 partidas, por lo que los intervalos de confianza son amplios; SuperZero y uttt.ai estan empatados dentro del error de muestreo.
- Buena parte de la ventaja de Elo procede de partidas contra snapshots anteriores de la propia ejecucion de entrenamiento.
- uttt.ai, OpenSpiel MCTS, AlphaBeta y los snapshots previos fueron tambien oponentes de entrenamiento; los resultados no indican como se comporta la red frente a oponentes no vistos.
- Igualar el numero de simulaciones no equivale a igualar el computo; ademas, el entrenamiento no se repitio con una segunda semilla.
- El modelo solo juega Ultimate Tic-Tac-Toe; no es un modelo de lenguaje ni tiene capacidades fuera del dominio del juego.
- Los ficheros `.pt` son pickles de PyTorch; el cargador del proyecto los abre con `weights_only=True`, pero conviene mantener esa precaucion al cargarlos.
- La licencia MIT permite uso comercial y modificacion, siempre que se conserve el aviso de copyright y la licencia.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a un agente de juego.

## Enlaces

- Hugging Face: https://huggingface.co/zamiulrashid/SuperZero
- Codigo, entrenamiento y evaluacion: https://github.com/Zamiul-rashid/Super-Tic-Tac-Toe
- Informe completo: https://github.com/Zamiul-rashid/Super-Tic-Tac-Toe/blob/main/docs/report/README.md
- Imagen Docker de demostracion: ghcr.io/zamiul-rashid/super-tic-tac-toe:latest
- uttt.ai: https://uttt.ai
