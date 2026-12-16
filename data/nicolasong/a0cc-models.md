# NicolasOng/a0cc-models

## Resumen

`a0cc-models` es una coleccion de redes neuronales entrenadas con AlphaZero para el juego Chinese Checkers (damas chinas), publicada por Nicolas Ong como parte de su tesis de master en la Universidad de Alberta, titulada *Investigating AlphaZero's Value Targets Using Strongly Solved Chinese Checkers*. El repositorio no contiene un modelo de lenguaje, sino ocho checkpoints exportados a ONNX (dos por tablero, uno final y otro intermedio) para cuatro configuraciones de tablero: 4x4 con 3 fichas, 5x5 con 6 fichas, 6x6 con 6 fichas y 7x7 con 4 fichas.

La relevancia del proyecto es doble. Por un lado, sirve como material reproducible para estudiar el efecto de los objetivos de valor TD(lambda) en AlphaZero sobre juegos fuertemente resueltos. Por otro, los ficheros ONNX estan optimizados para inferencia en navegador: BatchNorm plegada en las convoluciones, capas densas grandes cuantizadas a int8 y el resto en float16, con una coincidencia de aproximadamente 0,001 en el valor respecto a los modelos originales de JAX/Flax. El repositorio ocupa 0,8 GB e incluye ademas datos de solucion exacta (`solve/`) para cada tablero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (3 bloques residuales de 256 canales, stem convolucional 3x3) con cabezas de politica y valor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de juego, no de lenguaje) |
| Tipos de cuantizacion | int8 (capas densas grandes, escala por columna de salida) y float16 (resto); BatchNorm plegada en convoluciones |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`16-3-final.onnx`, `16-3-half.onnx`, `25-6-final.onnx`, `25-6-half.onnx`, `36-6-final.onnx`, `36-6-half.onnx`, `49-4-final.onnx`, `49-4-half.onnx`) |

## Arquitectura y entrenamiento

La red es un residual network con stem convolucional 3x3, tres bloques residuales de 256 canales, una cabeza de politica (convolucion 1x1 seguida de una capa densa a todos los pares from->to) y una cabeza de valor (densa de 256 y densa de 1 con tanh). Fue entrenada en JAX/Flax con el algoritmo AlphaZero, usando objetivos de valor TD(lambda) con lambda = 0,9. La entrada es un tensor float32 `[B, 2, n, n]` con dos canales (fichas del jugador en turno y del oponente); para el segundo jugador el tablero se rota 180 grados de modo que la red siempre ve al jugador en turno dirigiendose a la misma esquina. Las salidas son `value` (`[B, 1]`, tanh, entre -1 y +1) y `policy` (`[B, n^4]`, logits sobre movimientos con indice `from * n^2 + to`).

Cada tablero dispone de dos checkpoints de la misma ejecucion de entrenamiento: uno final (completamente entrenado) y otro intermedio ("half"), que gana aproximadamente la mitad de veces que el final frente a la linea base, para ilustrar la progresion del aprendizaje. El checkpoint final de 16-3 se entreno hasta la iteracion 121; los de 25-6, 36-6 y 49-4 hasta la iteracion 200. La exportacion a ONNX pliega BatchNorm en las convoluciones y cuantiza a int8 las dos capas densas grandes con una escala por columna de salida, dequantizando al cargar; el resto queda en float16. En posiciones aleatorias, los exports coinciden con los modelos Flax originales con un error de aproximadamente 0,001 en el valor y eligen el mismo mejor movimiento legal.

## Capacidades

- Evaluacion de posiciones de Chinese Checkers: devuelve un valor escalar en [-1, +1] que estima el resultado esperado para el jugador en turno.
- Generacion de politica de movimientos: produce logits sobre todos los pares from->to del tablero, que deben enmascararse a movimientos legales y normalizarse con softmax.
- Integracion en busquedas MCTS: disenado para usarse como evaluador dentro de Monte Carlo Tree Search (en los benchmarks se emplea con 512 muestras y c_puct = 0,25).
- Inferencia en navegador: los ficheros ONNX estan optimizados para ejecutarse en el cliente web del proyecto.
- Soporte de cuatro tableros distintos: 4x4 con 3 fichas, 5x5 con 6 fichas, 6x6 con 6 fichas y 7x7 con 4 fichas.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni agentes multi-paso; no es un modelo generativo de texto.

## Casos de uso

- Motor de juego en navegador: los ficheros ONNX se cargan en el sitio web companion del autor para que un usuario humano juegue contra la red directamente en el cliente, sin backend, gracias al formato ONNX y a la cuantizacion int8/float16 que reduce el tamano (entre 9,3 MB y 40,6 MB por checkpoint).
- Investigacion sobre objetivos de valor en AlphaZero: los pares final/half permiten comparar el efecto de TD(lambda) con lambda = 0,9 frente a otros esquemas de objetivo de valor en un juego fuertemente resuelto, usando los datos de solucion exacta (`solve/`) como referencia.
- Evaluacion de agentes de busqueda: la red sirve como evaluador de posiciones dentro de MCTS para medir la fuerza de distintos presupuestos de simulacion (por ejemplo, 512 muestras con c_puct = 0,25, como en los benchmarks del autor).
- Benchmarking de tecnicas de exportacion: el pipeline de plegado de BatchNorm y cuantizacion int8 por columna es un caso practico para validar que un export ONNX mantiene la precision del modelo original (error de ~0,001 en valor y misma mejor jugada legal).
- Docencia y divulgacion: los checkpoints "half" y "final" permiten mostrar visualmente el progreso del entrenamiento por refuerzo en un juego con espacio de estados manejable.
- Verificacion de soluciones exactas: los ficheros `solve/<board>.pack` permiten contrastar las predicciones de la red con el valor exacto win/loss/draw de cada posicion, util para auditar la calidad del entrenamiento.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son las tasas de victoria frente a la linea base de la tesis (UCT MCTS con rollouts DistEval, 256 partidas jugando ambos asientos, AlphaZero con 512 muestras y c_puct = 0,25):

| Fichero | Tablero | Checkpoint | Iteracion | Tasa de victoria vs baseline | Tamano |
|---|---|---|---|---|---|
| `16-3-final.onnx` | 4x4, 3 fichas | final | 121 | 99,6% | 9,3 MB |
| `16-3-half.onnx` | 4x4, 3 fichas | half | 3 | 49,6% | 9,3 MB |
| `25-6-final.onnx` | 5x5, 6 fichas | final | 200 | 98,0% | 12,9 MB |
| `25-6-half.onnx` | 5x5, 6 fichas | half | 8 | 66,0% | 12,9 MB |
| `36-6-final.onnx` | 6x6, 6 fichas | final | 200 | 96,1% | 21,5 MB |
| `36-6-half.onnx` | 6x6, 6 fichas | half | 8 | 57,0% | 21,5 MB |
| `49-4-final.onnx` | 7x7, 4 fichas | final | 200 | 95,7% | 40,6 MB |
| `49-4-half.onnx` | 7x7, 4 fichas | half | 8 | 49,6% | 40,6 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los checkpoints individuales ocupan entre 9,3 MB y 40,6 MB en disco, y la inferencia requiere solo unos pocos MB adicionales para activaciones.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeno que la latencia estara dominada por el overhead de lanzamiento de kernels. No hay requisitos especificos publicados.
- Cabe en GPU consumer: si, en cualquier GPU consumer, e incluso en CPU y en navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (incluida la variante web para navegador), y conversiones a otros runtimes compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de AlphaZero para Chinese Checkers ni datos de otros proyectos similares.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades de vision, audio ni tool calling.
- Ambito restringido a Chinese Checkers y a los cuatro tableros concretos (4x4/3, 5x5/6, 6x6/6, 7x7/4); no generaliza a otros juegos ni a otros tamanos de tablero.
- La politica de salida son logits sobre pares from->to; es responsabilidad del integrador enmascarar movimientos ilegales y aplicar softmax antes de usarla.
- La red asume un marco de referencia concreto: para el segundo jugador el tablero debe rotarse 180 grados antes de la inferencia; omitir esta rotacion invalida las predicciones.
- Riesgo de alucinacion en el sentido de que la red puede asignar valores optimistas a posiciones no vistas durante el entrenamiento; los datos de solucion exacta (`solve/`) permiten auditarlo, pero no se documenta cobertura de todos los estados.
- Licencia CC BY 4.0: permite uso comercial y modificaciones con atribucion; no se indican restricciones adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion externa de la comunidad.
- La fecha de creacion indicada (2026-11-28) es posterior a la redaccion de esta ficha; conviene verificar la vigencia de los datos.
- Los checkpoints "half" no deben usarse como motores de juego en produccion: estan pensados para ilustrar el progreso del entrenamiento y su tasa de victoria frente a la linea base es notablemente inferior a la de los finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NicolasOng/a0cc-models
- Tesis de master de referencia: *Investigating AlphaZero's Value Targets Using Strongly Solved Chinese Checkers* (Nicolas Ong, University of Alberta); no se proporciona URL directa en la informacion disponible.
- Solucion de referencia de Chinese Checkers: Sturtevant, *Strongly Solving Chinese Checkers* (2020); no se proporciona URL directa en la informacion disponible.
- Sitio web companion del autor (inferencia en navegador): no se proporciona URL directa en la informacion disponible.
- Repositorio del sitio con el formato de los ficheros `solve/` (`tools/solver/cc.c`): no se proporciona URL directa en la informacion disponible.
