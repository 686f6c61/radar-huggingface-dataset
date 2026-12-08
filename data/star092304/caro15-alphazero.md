# star092304/caro15-alphazero

## Resumen

Caro15-AlphaZero es una red neuronal de tipo policy-value con arquitectura ResNet, entrenada mediante self-play siguiendo el paradigma AlphaZero para jugar a gomoku libre (cinco en raya) en un tablero de 15×15. El modelo ha sido desarrollado y publicado por el usuario star092304 en Hugging Face, aunque los pesos originales provienen del proyecto initial-h/AlphaZero_Gomoku_MPI, entrenado originalmente en TensorFlow/TensorLayer y convertido posteriormente a PyTorch sin reentrenamiento.

El modelo resuelve el problema de la seleccion de jugadas en un juego de tablero de informacion perfecta, combinando una cabeza de politica (distribucion de probabilidad sobre las 225 casillas del tablero) con una cabeza de valor (evaluacion escalar de la posicion). Es relevante como ejemplo compacto y reproducible de AlphaZero aplicado a un dominio acotado, y como componente de un motor de busqueda MCTS para gomoku.

Con solo 1,66 millones de parametros y una entrada de 9×15×15, es un modelo extremadamente ligero que puede ejecutarse en CPU. No es un modelo de lenguaje ni procesa texto: su unico dominio es el tablero de gomoku 15×15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet policy-value (AlphaZero), cuerpo convolucional con 19 bloques residuales de 64 filtros 3×3 |
| Parametros totales | 1,66 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija 9×15×15, zero-padded a 19×19) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (los repositorios originales no incluyen fichero de licencia; copia para investigacion y educacion) |
| Formato de pesos | PyTorch state_dict (.pt); se menciona tambien ONNX en los tags |

## Arquitectura y entrenamiento

La red recibe un tensor de 9×15×15 compuesto por 4 planos de historial por jugador mas 1 plano indicando el turno, con relleno de ceros hasta 19×19. El cuerpo aplica una convolucion 1×1 de 64 canales seguida de 19 bloques residuales con 64 filtros de 3×3. La cabeza de politica usa una convolucion 1×1 de 2 canales, normalizacion por lotes, ReLU y una capa totalmente conectada que produce 225 salidas con log-softmax. La cabeza de valor usa una convolucion 1×1 de 1 canal, normalizacion por lotes, ReLU, una capa densa de 256, ReLU y una capa final de 1 neurona con tanh.

El entrenamiento original se realizo mediante self-play con busqueda MCTS en el proyecto initial-h/AlphaZero_Gomoku_MPI, publicado como modelo `model_15_15_5`. Esta copia no ha sido reentrenada: solo se ha convertido el checkpoint de TensorFlow a un state_dict de PyTorch mediante la herramienta `tools/convert_tf_to_torch.py`. La conversion se valido en posiciones tacticas, comprobando que el modelo encuentra victorias inmediatas en las cuatro direcciones. No se documentan en la informacion disponible el numero de partidas de self-play, la composicion del dataset ni detalles sobre iteraciones de entrenamiento.

## Capacidades

- Evaluacion de posiciones de gomoku 15×15 mediante una cabeza de valor escalar en el rango [-1, 1].
- Generacion de una distribucion de probabilidad sobre las 225 casillas legales para la siguiente jugada (cabeza de politica).
- Deteccion de victorias inmediatas en las cuatro direcciones (validado en posiciones tacticas).
- Integracion como red de evaluacion dentro de busqueda MCTS (se reporta MCTS con 200 playouts).
- Inferencia en CPU sin necesidad de GPU.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento textual: es un modelo especifico de juego.
- El codigo de uso asume utilidades `Board` y `NetWrapper` de un repositorio companion o Space, no incluidas en los pesos.

## Casos de uso

- Motor de gomoku para investigacion en AlphaZero: el modelo sirve como red de evaluacion dentro de un bucle MCTS para reproducir experimentos de aprendizaje por refuerzo en un dominio acotado y de bajo coste computacional.
- Ensenanza de aprendizaje por refuerzo: permite ilustrar el paradigma policy-value y el self-play en un entorno con estado finito y reglas simples, con un modelo de 1,66 M de parametros ejecutable en portatil.
- Baseline para comparacion de algoritmos de busqueda: al ser reproducible y ligero, puede usarse como referencia fija mientras se varian parametros de MCTS (playouts, c_puct, temperatura).
- Agente de demostracion en interfaces web o notebooks: la inferencia en CPU permite desplegar un bot de gomoku en un Space de Hugging Face o en un entorno educativo sin infraestructura GPU.
- Generacion de datos sinteticos de partidas: combinado con MCTS, puede producir trayectorias etiquetadas para entrenar otros modelos o heurísticas.
- Pruebas de conversion de frameworks: el par de scripts de conversion TF→PyTorch sirve como caso de estudio para portar checkpoints entre ecosistemas.
- Validacion tactica automatizada: la red puede usarse como oraculo rapido para comprobar si una posicion contiene una victoria inmediata en alguna direccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (comprobacion rapida en CPU):

| Enfrentamiento | Resultado |
|---|---|
| Red cruda (argmax, sin busqueda) vs bot heuristico de pattern-scoring | 4–0 |
| MCTS con 200 playouts vs bot heuristico | 4–0 |

No se han publicado resultados de benchmarks estandar (Elo, win rate frente a motores de referencia como KataGomo o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision FP32; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobredimensionada para la red, aunque acelera el self-play o el barrido de MCTS.
- Cabe en GPU consumer: si, en todas las GPU consumer con al menos 1 GB de memoria; tambien en CPU.
- Opciones de despliegue: PyTorch nativo, exportacion a ONNX (tag presente en el repo), integracion en un Space de Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que la comprobacion de fuerza se realizo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caro15-AlphaZero (este) | 1,66 M | Gomoku 15×15 | Entrada fija 9×15×15 | other (sin fichero en originales) | Hugging Face, pesos PyTorch |
| initial-h/AlphaZero_Gomoku_MPI (`model_15_15_5`) | no disponible | Gomoku 15×15 | Entrada fija | sin licencia declarada | GitHub, TensorFlow/TensorLayer |
| AlphaZero original (DeepMind) | no disponible | Ajedrez, shogi, go | no aplica | no disponible | no disponible (no publicado como pesos) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de gomoku 15×15: no generaliza a otros tableros, variantes con reglas distintas (renju, gomoku con restricciones) ni a otros juegos sin reentrenamiento.
- Sesgos de entrenamiento: al provenir de self-play, su estilo de juego refleja las heuristicas aprendidas por el agente original; puede tener puntos ciegos en aperturas o lineas poco exploradas durante el entrenamiento.
- Riesgo de evaluacion erronea: la red cruda sin busqueda puede pasar por alto tacticas profundas; la model card solo valida victorias inmediatas en cuatro direcciones.
- Licencia ambigua: los repositorios originales no incluyen fichero de licencia; la copia se distribuye para investigacion y educacion, por lo que el uso comercial no esta claramente autorizado.
- Dependencia de codigo externo: el ejemplo de uso requiere `Board` y `NetWrapper` de un repositorio companion o Space no incluido en los pesos; sin ese codigo el checkpoint no es directamente utilizable.
- Detalle de implementacion critico: `Board.encode()` invierte las filas verticalmente para coincidir con el layout de entrenamiento original, y la politica usa indexacion `row*15+col`; ignorar esto produce jugadas incorrectas.
- Sin datos de idiomas, cuantizacion ni benchmarks estandar: no apto para tareas de lenguaje, vision o audio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/star092304/caro15-alphazero
- Repositorio original de entrenamiento: https://github.com/initial-h/AlphaZero_Gomoku_MPI
- Publicacion original del modelo: https://github.com/deep-reinforcement-learning-book/Chapter15-AlphaZero
- Script de conversion TF→PyTorch: `tools/convert_tf_to_torch.py` (referenciado en la model card, dentro del repo)
