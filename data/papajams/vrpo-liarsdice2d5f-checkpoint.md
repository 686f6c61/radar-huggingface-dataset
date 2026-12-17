# Papajams/vrpo-liarsdice2d5f-checkpoint

## Resumen

`Papajams/vrpo-liarsdice2d5f-checkpoint` es un checkpoint de PyTorch (fichero `ckpt_2000.pt`, 50.222.027 bytes) generado durante la reproduccion a escala del articulo arXiv 2605.19235, *GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning*. El artefacto corresponde a la iteracion 2000 de un entrenamiento con el algoritmo VRPO (variante de policy optimization para juegos de informacion imperfecta) sobre el juego Liar's Dice 2D5F (`liarsdice2d5f`), con semilla de reproduccion 0. Lo publica el participante individual `Papajams` en el marco del NeurIPS 2026 Repro Hackathon.

No es un modelo de lenguaje generativo ni una red neuronal de proposito general: es una politica entrenada para jugar a un juego concreto de informacion imperfecta, empaquetada junto con los diccionarios de estado del critico, del optimizador, los contadores de iteracion y la configuracion de entrenamiento (`train_config` con `game_name=liarsdice2d5f`, `algo_name=vrpo`, arquitectura `v1.3` y `exact_exploitability` como rutina de evaluacion). Su relevancia es metodologica: sirve como referencia de oponente fuerte y como evidencia reproducible de que VRPO reduce la exploitability exacta frente a IPPO en este juego.

El propio autor advierte de que el checkpoint se produjo con el stack de entrenamiento MARVEL de los autores del articulo, no mediante un post-entrenamiento lanzado a traves del servidor OpenEnv empaquetado, por lo que no cumple por si solo el requisito estricto de artefacto de modelo post-entrenado; el artefacto principal conforme es `Papajams/liarsdice-openenv-qwen35-lora`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL; arquitectura interna etiquetada como `v1.3` en `train_config` (detalle de capas no disponible) |
| Parametros totales | no disponible (el fichero pesa 50.222.027 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de juego, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto es un checkpoint PyTorch (`ckpt_2000.pt`) sin cuantizar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (`.pt`), con `agent_resume_state_dict`, estado del critico, estado del optimizador, contadores de iteracion y `train_config` |
| Algoritmo | VRPO |
| Juego / entorno | Liar's Dice 2D5F (`liarsdice2d5f`) |
| Iteracion | 2000 |
| Semilla de reproduccion | 0 |
| SHA-256 | `dd43d7bcf04e4a6096a4d50286a12bb9ec6f80118112e3cee1fd36a3eab311d4` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es el resultado de un entrenamiento de self-play con reinforcement learning en un juego de informacion imperfecta. El algoritmo empleado es VRPO, comparado en el articulo de referencia con IPPO (independent PPO) para mostrar que el uso de GAE resulta insuficiente en este regimen. La configuracion registrada en el checkpoint incluye `game_name=liarsdice2d5f`, `algo_name=vrpo`, arquitectura `v1.3` y `exact_exploitability` como rutina de evaluacion. El checkpoint se inspecciono sin deserializar tensores y contiene el estado reanudable del agente, el critico, el optimizador y los contadores de iteracion.

El entrenamiento se ejecuto con el stack MARVEL de los autores del articulo durante la reproduccion, no a traves del servidor OpenEnv empaquetado. El comando de reproduccion completa (`./run_reproduction.sh`) lanza las ramas VRPO e IPPO; el coste registrado en Modal para el dia de reproduccion fue de 11,358455 USD, con un componente de recurso A10G de 10,445805 USD, equivalentes a unas 9,5 horas de GPU A10G a 1,10 USD/hora, incluyendo relanzamientos por caidas. Las filas de exploitability exacta cerca de la iteracion 2000 tardaron entre 767 y 798 segundos por rama. No se dispone de datos sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, porque no aplica a este tipo de artefacto.

## Capacidades

- Politica de juego para Liar's Dice 2D5F en regimen de informacion imperfecta: selecciona acciones legales a partir del conjunto de informacion del jugador que actua.
- Actua como oponente fuerte de referencia en auditorias de post-entrenamiento: supera de forma material a los oponentes scriptados (random y heuristico) en el benchmark de politica heuristica fija.
- Evaluacion mediante exploitability exacta, una medida mas robusta frente a reward hacking que la recompensa episodica.
- Integracion con el conector oficial Kagami/MARVEL mediante un puente en Python puro (`training/marvel_opponent.py`), validado frente al conector oficial en 20 infosets con una diferencia maxima de probabilidad de accion de 1,5364419514440897e-08.
- No expone informacion oculta: las entradas del puente son la informacion legal del jugador que actua; los dados del oponente y las semillas de episodio no se exponen a los agentes evaluados.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, capacidades de agente multi-paso ni soporte multilingue.

## Casos de uso

- Referencia de oponente fuerte en auditorias de post-entrenamiento: se usa como rung de oponente en la evaluacion de modelos post-entrenados sobre Liar's Dice, ya que el checkpoint supera claramente a los oponentes scriptados y permite detectar politicas que solo mejoran contra rivales debiles.
- Reproduccion cientifica del articulo arXiv 2605.19235: permite repetir la comparacion VRPO frente a IPPO en la fila LiDi 2D5F con semilla 0 y contrastar la exploitability exacta medida con la publicada.
- Validacion de puentes de entorno: el checkpoint y el puente `marvel_opponent.py` sirven para verificar que una implementacion propia del conector reproduce las probabilidades de accion del conector oficial de Kagami/MARVEL con error del orden de 1e-8.
- Deteccion de reward hacking: al disponer de exploitability exacta, se puede comprobar si una politica entrenada mejora la recompensa episodica a costa de explotabilidad, en lugar de limitarse a la recompensa media por episodio.
- Entrenamiento de politicas con mezcla de oponentes: el checkpoint se emplea como rival fijo en remediaciones de entrenamiento mixto para intentar mejorar la transferencia de politicas post-entrenadas frente a un oponente fuerte.
- Analisis de algoritmos de RL en juegos de informacion imperfecta: permite comparar curvas de exploitability de VRPO e IPPO a lo largo de las iteraciones y estudiar el efecto de GAE en self-play.

## Benchmarks y rendimiento

Exploitability exacta tras 2000 iteraciones (fila LiDi 2D5F):

| Politica | Exploitability exacta |
|---|---|
| VRPO, iteracion 2000 (articulo) | 0,092 ± 0,002 |
| VRPO, iteracion 2000 (esta reproduccion) | 0,09944040497167361 |
| IPPO, iteracion 2000 (articulo) | 0,111 ± 0,002 |
| IPPO, iteracion 2000 (esta reproduccion) | 0,11779644605657283 |
| Baseline uniforme sobre acciones legales 2D5F (evaluador independiente) | 0,890597630829 |

Benchmark de politica heuristica fija, 240 episodios por celda:

| Oponente | Recompensa media de la politica heuristica | Tasa de victoria de la politica heuristica |
|---|---|---|
| Scripted random | +0,650 | 82,5% |
| Scripted heuristico | +0,075 | 53,8% |
| MARVEL muestreado | -0,042 | 47,9% |
| MARVEL argmax | -0,425 | 28,8% |

El autor califica el resultado como soporte acotado, no como verificacion completa de la Tabla 7 del articulo: una semilla, un juego y una linea base no permiten estimar la banda de SEM a cinco semillas. La direccion de falsacion seria que IPPO quedase a 1-2 SEM de VRPO o que la reduccion de VRPO fuese muy inferior al 15%; esta ejecucion no puede comprobar esa banda. El baseline uniforme no equivale a una red neuronal inicializada aleatoriamente, por lo que la tabla evidencia calidad de politica entrenada y potencial anti-reward-hacking, no una comparacion completa base frente a entrenada.

## Requisitos de hardware

- Inferencia: el checkpoint pesa 50.222.027 bytes (unos 50 MB), por lo que la politica cabe holgadamente en CPU y en cualquier GPU consumer; el requisito dominante es el coste de la evaluacion de exploitability, no el de la inferencia.
- GPU recomendadas: no hay requisitos especificos publicados; el entrenamiento de reproduccion se ejecuto en GPU A10G (unas 9,5 horas de A10G en total para ambas ramas).
- GPU consumer: si, cabe en cualquier GPU consumer e incluso en CPU; el autor publica ademas un baseline ligero para CPU (`Papajams/liarsdice-openenv-linear-policy`).
- Coste de evaluacion: las filas de exploitability exacta cerca de la iteracion 2000 tardaron entre 767 y 798 segundos por rama.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`ckpt_2000.pt`) con el stack MARVEL/Kagami o mediante el puente `training/marvel_opponent.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Papajams/vrpo-liarsdice2d5f-checkpoint` | Checkpoint RL (VRPO), Liar's Dice 2D5F, iteracion 2000 | no disponible (50,2 MB) | no aplica | Exploitability exacta 0,0994; recompensa heuristica -0,042 (muestreado) / -0,425 (argmax) | no disponible | Hugging Face |
| `Papajams/liarsdice-openenv-qwen35-lora` | LoRA post-entrenado sobre Qwen, artefacto principal conforme | no disponible | no disponible | Mejoro frente al oponente heuristico pero empeoro frente a este checkpoint; la remediacion mixta no mejoro significativamente la transferencia a MARVEL | no disponible | Hugging Face |
| `Papajams/liarsdice-openenv-linear-policy` | Baseline lineal ligero para CPU | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Rama IPPO de la misma reproduccion | Politica RL (IPPO), Liar's Dice 2D5F, iteracion 2000 | no disponible | no aplica | Exploitability exacta 0,1178 | no disponible | No publicada como artefacto independiente |

## Limitaciones y advertencias

- Alcance cientifico acotado: una semilla, un juego y una linea base; no permite estimar la banda de SEM a cinco semillas del articulo ni verificar por completo la Tabla 7.
- Cumplimiento: el checkpoint no se post-entreno a traves del servidor OpenEnv empaquetado, por lo que no satisface por si solo el requisito estricto de artefacto de modelo post-entrenado; debe usarse como oponente de referencia fuerte.
- Ausencia de evaluacion base: no existe una evaluacion de una base no entrenada de la misma arquitectura emparejada contra este checkpoint en las tareas empaquetadas.
- El baseline uniforme sobre acciones legales no es equivalente a una red neuronal inicializada aleatoriamente, por lo que no sirve como comparacion base frente a entrenada completa.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Especificidad del dominio: la politica solo es valida para Liar's Dice 2D5F; no generaliza a otros juegos ni a tareas de lenguaje.
- Riesgo de sobreajuste al oponente: el propio autor documenta que una LoRA post-entrenada mejoro contra el oponente heuristico pero empeoro contra este checkpoint, lo que ilustra el riesgo de transferencia deficiente entre oponentes.
- Riesgo de reward hacking: la recompensa episodica por si sola no es una medida fiable; debe acompanarse de exploitability exacta.
- No se han publicado datos sobre sesgos, alucinacion o limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Papajams/vrpo-liarsdice2d5f-checkpoint
- Dataset de entorno: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Modelo post-entrenado principal: https://huggingface.co/Papajams/liarsdice-openenv-qwen35-lora
- Baseline lineal para CPU: https://huggingface.co/Papajams/liarsdice-openenv-linear-policy
- Space de reproduccion: https://huggingface.co/spaces/Papajams/repro-2605.19235-vrpo
- Articulo de referencia: arXiv 2605.19235, *GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning*
