# ShiniChien/bay-oi-la-bay-agent

## Resumen

Bay-oi-la-bay-agent es una politica de aprendizaje por refuerzo (RL) entrenada con PPO para jugar a *Bẫy Ơi Là Bẫy*, un plataformas tipo "troll" con bloques ocultos, suelos falsos y trampas que castigan el spam de salto. Lo desarrolla el usuario ShiniChien y se publica en Hugging Face bajo licencia MIT, con un tamano de repositorio de 0,2 GB. No es un modelo de lenguaje: es un agente de control para un videojuego de navegador, con unas 351.530 parametros y una red convolucional pequena.

El interes practico esta en que el agente juega en el navegador cargando directamente `policy.json` desde el repositorio, y en que el diseno de la recompensa y de la observacion es inusualmente cuidadoso: la observacion solo incluye lo que un jugador veria en pantalla, y las muertes por trampas ocultas se penalizan de forma diferenciada. Se entrena integramente en CPU (4 nucleos, sin GPU) durante 153,4 millones de pasos de agente (613,7 millones de fotogramas), lo que lo convierte en un caso interesante de RL de bajo coste.

Su relevancia actual es limitada fuera del propio juego: no soporta idiomas, no genera texto ni codigo, y su rendimiento en niveles dificiles es bajo (0 % de niveles completados en dificultad 4 o superior sobre niveles no vistos). Sirve sobre todo como referencia reproducible de entrenamiento PPO y como componente de un juego web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (3 capas conv de 16, 32 y 32 canales) + concatenacion de vector de estado del jugador + capa fully connected de 256 unidades, con cabezas de politica (7 acciones) y valor |
| Parametros totales | Aproximadamente 351.530 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; la observacion es una rejilla de 17x32 celdas mas 13 numeros de estado del jugador (y 5 numeros adicionales en la variante con memoria) |
| Tipos de cuantizacion | No disponible; los pesos se publican en float32 |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `policy.json` (float32 en base64 con layouts de PyTorch, para el navegador) y `model.pt` (`state_dict` de PyTorch) |

## Arquitectura y entrenamiento

La red recibe una rejilla one-hot de 17x32 celdas que representa lo que cada celda *parece* ser en pantalla (vacio, solido, peligro visible, enemigo, moneda, bloque ?, meta, checkpoint, objeto, jugador), mas 13 numeros de estado del jugador. La variante con memoria (cnn3-fc256-mem-mot-v6) anade 2 planos de entrada con las celdas donde el agente murio antes en el nivel (marcas rojas que el juego muestra al jugador) y 5 numeros extra: muertes cerca de la posicion actual, distancia a la siguiente marca de muerte, muertes en el nivel y `alarm`, la senal sonora de aviso del juego. Tambien recibe movimiento: 2 planos adicionales con la velocidad (x, y) del objeto de cada celda, porque un solo fotograma no muestra hacia donde se mueve una plataforma o un enemigo. Las acciones son 7 (noop, izquierda, derecha, salto, izquierda+salto, derecha+salto, abajo), cada una mantenida 4 fotogramas (1/15 s).

El entrenamiento usa PPO durante 153.415.680 pasos de agente (613.662.720 fotogramas de juego) solo en CPU, con 4 nucleos. Cada episodio genera un nivel aleatorio nuevo, de modo que nunca entrena sobre los niveles de evaluacion. La mezcla de niveles de entrenamiento esta sesgada hacia trampas anti-spam de salto, ocultas y de espera (`antiSpam`: 0,4; `hidden`: 3; `wait`: 2; `sprinkle`: 1,3; `groups`: 1,4, mas un desglose `focus` con pesos entre 2 y 3 para rams, dogs, boulder, gauntlet, fakeWall, confuse, lowSpikes, glass, springs, lift, burn, chase, anvil y spitter). La recompensa da +0,1 por baldosa de progreso maximo nuevo, +10 solo por la meta real (las banderas falsas no pagan nada), -0,001 por paso, +1 por checkpoint, +0,25 por moneda, 0 por enemigo pisado (una vez cada uno) y +0,15 por bloque ? abierto. Las muertes se juzgan: 0 la primera vez que una trampa oculta engana al agente, -0,3 al repetir en ese punto, -0,6 si la causa era visible o anunciada por el sonido de aviso, -0,2 adicionales por cada repeticion en el mismo punto, y se devuelve 1 x lo pagado al superar un punto donde se murio. La muerte no termina el episodio: se reaparece en el ultimo checkpoint y el episodio acaba en la meta o a los 1500 pasos.

## Capacidades

- Control de un agente en un plataformas 2D de navegador: 7 acciones discretas mantenidas 4 fotogramas cada una.
- Percepcion basada en rejilla de 17x32 celdas con representacion one-hot de apariencia de celda, mas vector de estado del jugador.
- Memoria de muertes previas en el nivel y deteccion de la senal sonora de aviso (`alarm`) en la variante con memoria.
- Percepcion de movimiento mediante planos de velocidad (x, y) por celda.
- Ejecucion en navegador: el juego descarga `policy.json` y lo ejecuta en JavaScript (`js/ai.js`).
- Reproduccion de partidas: cada ejecucion se graba y se puede ver fotograma a fotograma en el juego o con `node tests/replay.js`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Demostracion de agente RL en navegador: el juego carga `policy.json` desde el repositorio y el agente juega en tiempo real al marcar "AI chơi" o pulsar la tecla I; es util para mostrar RL en vivo sin servidor de inferencia.
- Evaluacion reproducible de PPO: el repositorio incluye `eval.json` y `progress.csv`, de modo que un investigador puede reproducir la curva de entrenamiento y comparar hiperparametros sobre los mismos niveles con semillas `test-0` en adelante.
- Estudio de diseno de recompensas: el esquema de penalizacion diferenciada de muertes (trampa oculta frente a peligro visible) sirve como ejemplo para tareas donde el castigo debe distinguir entre error del agente y trampa del entorno.
- Investigacion de memoria en RL parcialmente observable: la variante con planos de marcas de muerte y senal de alarma permite medir cuanto aporta la memoria a corto plazo en un entorno con informacion oculta.
- Integracion en un juego web como oponente o modo automatico: al ser un JSON de float32 en base64, se puede incrustar en el cliente sin backend y con coste de computo minimo (351.530 parametros).
- Generacion de datos de demostracion: las partidas grabadas y reproducibles permiten construir un conjunto de trayectorias etiquetadas para imitacion o para depurar el comportamiento del agente.
- Benchmark de RL de bajo coste: el entrenamiento completo se hizo en CPU con 4 nucleos, por lo que sirve como referencia de lo que se puede lograr sin GPU en un entorno de juguete.

## Benchmarks y rendimiento

Resultados con politica greedy, un intento por nivel, sobre 16 niveles no vistos en entrenamiento (semillas `test-0` en adelante), 1500 pasos (100 s) por nivel y reaparicion en checkpoints tras morir:

| Dificultad | Progreso maximo | Niveles completados | Muertes por nivel |
|---|---|---|---|
| 1 | 72,0 % | 18,8 % | 3,2 |
| 2 | 60,8 % | 25,0 % | 3,2 |
| 3 | 48,9 % | 12,5 % | 4,3 |
| 4 | 26,8 % | 0,0 % | 5,9 |
| 5 | 29,0 % | 0,0 % | 4,1 |
| 6 | 19,4 % | 0,0 % | 6,3 |
| 7 | 17,1 % | 0,0 % | 5,6 |
| 8 | 16,1 % | 0,0 % | 4,4 |

Referencias del propio autor: las politicas simples (aleatoria, siempre derecha, derecha con spam de salto) alcanzan alrededor del 4 % de progreso y no completan ningun nivel; el primer agente (v1, 5,6 millones de pasos, sin memoria) llego al 24 %, 16 % y 14 % de progreso en dificultad 1, 2 y 3, sin completar ninguno. En la ultima ventana de entrenamiento (acciones muestreadas, mezcla de niveles de entrenamiento) el retorno fue 10,284, el progreso 0,519 y la tasa de completado 0,12.

## Requisitos de hardware

- Inferencia en navegador: sin GPU dedicada; la red tiene unas 351.530 parametros en float32 (alrededor de 1,4 MB de pesos), por lo que se ejecuta en CPU del cliente con latencia despreciable.
- Inferencia en Python: cualquier CPU; no requiere GPU y cabe en memoria muy reducida.
- GPU recomendadas: no aplica; no se ha publicado ningun requisito de GPU para inferencia.
- Cabe en cualquier GPU de consumo y tambien en CPU, dado el tamano del modelo.
- Despliegue: el juego carga `policy.json` directamente desde Hugging Face (se puede cambiar con `?model=owner/repo`); en Python se usa `hf_hub_download` y `torch.load` con la clase `Policy` de `rl/train_ppo.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; la accion se mantiene 4 fotogramas a 1/15 s, es decir, una decision cada 0,267 s de tiempo de juego.
- Entrenamiento: se realizo en CPU con 4 nucleos y sin GPU durante 153,4 millones de pasos de agente.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion proporcionada. Como referencias internas del propio autor, se dispone del agente v1 (5,6 millones de pasos, sin memoria) y de politicas simples (aleatoria, siempre derecha, derecha con spam de salto), cuyos resultados se recogen en la seccion de benchmarks. No se dispone de comparaciones con otros agentes publicados para este juego.

## Limitaciones y advertencias

- Rendimiento bajo en dificultad alta: 0 % de niveles completados en dificultad 4 o superior sobre niveles no vistos, con progreso maximo del 26,8 %.
- El propio autor indica que es un agente pequeno entrenado en CPU y que sigue lejos de un jugador fuerte.
- La observacion es deliberadamente parcial: las trampas ocultas no aparecen y el suelo falso parece suelo, por lo que el agente depende de la memoria de muertes y de la senal de alarma para evitarlas.
- La mezcla de niveles de entrenamiento esta sesgada hacia trampas anti-spam, ocultas y de espera, distinta de la del juego normal; el rendimiento en la distribucion normal del juego puede diferir.
- El codigo del juego y del entrenamiento (ShiniChien/CatSupermario en GitHub) era privado en el momento de publicar la model card, lo que dificulta la reproducibilidad completa.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, pero no hay garantia de ningun tipo.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal, y no tiene capacidades de texto, codigo, vision general ni multilingues.
- El juego se distribuye como artefacto de Claude AI (`claude.ai/artifact/...`), una dependencia externa que puede no estar disponible de forma permanente.
- No se han publicado analisis de sesgos ni de robustez frente a cambios en el entorno del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShiniChien/bay-oi-la-bay-agent
- Juego *Bẫy Ơi Là Bẫy*: https://claude.ai/artifact/L1jmuD5Gb5MggCZgGNmrtE
- Repositorio de juego y entrenamiento: ShiniChien/CatSupermario en GitHub (privado en el momento de la publicacion)
- Pesos para navegador: https://huggingface.co/ShiniChien/bay-oi-la-bay-agent/resolve/main/policy.json
