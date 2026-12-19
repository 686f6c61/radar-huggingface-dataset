# YianXie/LucidTree

## Resumen

LucidTree es un conjunto de redes de política y valor (policy-value networks) para Go 19×19, desarrolladas por YianXie como parte del motor de Go LucidTree, que combina la red neuronal con Monte Carlo Tree Search (PUCT al estilo AlphaZero) y minimax alfa-beta. El repositorio publica tres checkpoints: v1 (CNN de 10 capas), v2 (ResNet de 6 bloques) y v3 (misma arquitectura que v2, reentrenada con datos de self-play de KataGo). El problema que resuelve es el de proporcionar una evaluación de posición y una distribución de jugadas fiable para motores de Go, algo relevante para investigación en IA de juegos de tablero y para desarrolladores que quieran integrar un motor de Go con red neuronal en sus propias herramientas.

La relevancia actual del proyecto radica en que es un ejemplo completo y reproducible de entrenamiento supervisado de una policy-value network de Go a partir de partidas profesionales y de datos de self-play de KataGo, con código en Go y PyTorch, dataset publicado y métricas de fuerza (Elo) medidas frente a GnuGo. Los modelos son pequeños (1,71M y 1,84M de parámetros), lo que permite inferencia en CPU y en GPUs de consumo, y la licencia MIT facilita su reutilización.

Los checkpoints son ficheros `torch.save` de PyTorch; no hay pesos en formato GGUF ni safetensors publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | v1: CNN de 10 capas con GroupNorm; v2 y v3: ResNet de 6 bloques × 128 canales con BatchNorm y global pooling |
| Parámetros totales | v1: 1,71M; v2: 1,84M; v3: 1,84M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de planos del tablero: 6 planos en v1, 18 planos en v2 y v3) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de juego de tablero, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | checkpoints de PyTorch (`torch.save`), ficheros `v1.pt`, `v2.pt`, `v3.pt` |

## Arquitectura y entrenamiento

Todas las redes producen, para el bando al que le toca mover, una política de 362 logits (361 puntos del tablero 19×19 más el índice 361 para el pase) y un valor escalar en [-1, 1] mediante `tanh`, donde +1 indica que gana el bando que mueve. Ninguna red tiene entrada de komi. La v1 usa un tronco de 10 capas convolucionales de 128 canales (Conv → GroupNorm → ReLU), cabeza de política con convolución 1×1 y logit de pase desde el global average pooling, y cabeza de valor con convolución 1×1, capas lineales y `tanh`; su entrada son 6 planos (piedras negras, piedras blancas, puntos vacíos, bando a mover, última jugada y punto de ko), sin historial de jugadas. La v2 sustituye el tronco por un stem más 6 bloques residuales de 128 canales con BatchNorm, añade sesgo de global pooling al estilo de KataGo cada tercer bloque y en la cabeza de política, y usa cabeza de valor con pooling en lugar de aplanado; su entrada son 18 planos (piedras propias y del rival, vacío, unos, grupos propios y rivales con 1, 2 y 3+ libertades, ko, las últimas 6 jugadas y negras a mover). La v3 reutiliza la red, los planos de entrada y el schedule de learning rate de v2 sin cambios; solo cambian los datos y el objetivo del valor, y su `model_config` declara `"arch": "v2"`.

El entrenamiento de v1 y v2 es supervisado sobre unas 23k partidas profesionales 19×19 en SGF (dataset `YianXie/LucidTree-Dataset`). v1 usa todas las partidas, objetivo de valor igual al resultado de la partida, 2 simetrías aleatorias almacenadas por partida, AdamW con LR constante 2,8e-4, batch 256, entropía cruzada de política con label smoothing y MSE de valor. v2 filtra el dataset (descarta partidas con handicap o piedras de setup, no 19×19, sin resultado o de menos de 30 movimientos, y con komi fuera de 5,5–7,5), quedándose en 22.783 partidas y 4,9M de posiciones, divididas por partida (3,9M de entrenamiento); aplica las 8 simetrías del tablero al vuelo, LR máximo 1e-3 tras 1.000 pasos de warmup con decaimiento coseno hasta el 2%, 20 épocas (unos 78M de posiciones vistas) en batch 256 durante unas 22 h en GPU de Apple Silicon (MPS). La validación se estabiliza tras unos 50M de posiciones mientras la pérdida de entrenamiento sigue bajando, lo que sugiere que más datos ayudan más que más épocas. v3 añade 22 días de partidas de self-play público de KataGo kata1 (2026-11-12 a 2026-12-03, de katagoarchive.org): 305.032 partidas pasan los filtros y, conservando solo las posiciones buscadas por completo por KataGo (`weight > 0`), resultan 36,2M de posiciones (28,9M de entrenamiento), unas 7,4× los datos de v2. El objetivo de valor es mitad resultado de la partida y mitad evaluación de la búsqueda de KataGo; como la red no tiene entrada de komi, las posiciones kata1 solo entrenan la cabeza de valor en komi 7,0–7,5, lo que dejó el objetivo de valor enmascarado en el 58,9% de las posiciones, mientras la política aprende de todas. v3 se entrenó 5 épocas (unos 145M de posiciones vistas) en batch 256 durante 40,7 h en MPS, y la pérdida de validación seguía bajando al final.

## Capacidades

- Evaluación de posición de Go 19×19: produce una política sobre 362 acciones (361 puntos más pase) y un valor escalar de victoria para el bando que mueve.
- Predicción de jugada profesional: v2 alcanza 50,5% top-1 y 83,3% top-5 en test; v1 ronda 47% top-1 y 84% top-5 en validación.
- Juego con búsqueda: integración con Monte Carlo Tree Search (PUCT estilo AlphaZero) y con minimax alfa-beta en el motor LucidTree.
- Fuerza de juego medida: v3 supera a v2 en +315 Elo (86–14 en 100 partidas con 200 simulaciones MCTS por jugada); v1 con 200 simulaciones empata a +0 Elo contra GnuGo nivel 10 y gana +108 Elo a GnuGo nivel 1.
- Soporte de motor GTP y API dentro del proyecto LucidTree, con `download_checkpoint` para obtener el modelo por defecto (v3).
- No dispone de capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo específico de juego de tablero.

## Casos de uso

- Motor de Go para análisis de partidas: usar v3 como red de política y valor dentro de una búsqueda MCTS (PUCT) para analizar posiciones y sugerir jugadas en partidas de estudio, aprovechando sus 362 salidas de política y su valor calibrado en [-1, 1].
- Integración en interfaces GTP: conectar el checkpoint v3 al motor GTP de LucidTree para que clientes de Go (GUI de tablero, herramientas de análisis) puedan jugar y analizar partidas mediante el protocolo estándar.
- Entrenamiento e investigación en IA de juegos: emplear v1, v2 y v3 como punto de partida reproducible para experimentos de aprendizaje supervisado y de self-play, dado que el dataset de 22.783 partidas profesionales está publicado y el código de entrenamiento es abierto.
- Evaluación comparativa de algoritmos de búsqueda: usar la misma red (por ejemplo v2) con distintos presupuestos de simulaciones MCTS o con minimax alfa-beta para medir el efecto de la búsqueda sobre la fuerza, ya que el proyecto reporta Elo con 200 simulaciones por jugada.
- Generación de datos de entrenamiento: usar el motor con v3 para producir partidas de self-play o posiciones etiquetadas con política y valor, que sirvan para entrenar modelos derivados o para aumentar datasets propios.
- Despliegue en hardware modesto: al tener 1,84M de parámetros, v3 puede ejecutarse en CPU o en GPU de consumo para aplicaciones educativas, demos o servidores de bajo coste, con un coste de evaluación de aproximadamente 1,3× el de v1 en CPU.
- Benchmark de predicción de jugadas: utilizar v2 como predictor de jugadas profesionales (50,5% top-1 en test) para tareas de análisis de estilo o de detección de errores en partidas de jugadores humanos.

## Benchmarks y rendimiento

| Modelo | Red | Parámetros | Precisión top-1 / top-5 | Fuerza |
|---|---|---|---|---|
| v1 | CNN 10 capas, 128 canales, GroupNorm | 1,71M | ≈ 47% / 84% (validación) | +0 Elo vs GnuGo nivel 10 (200 sims); +108 Elo vs GnuGo nivel 1 |
| v2 | ResNet 6 bloques × 128 canales, BatchNorm | 1,84M | 50,5% / 83,3% (test) | referencia |
| v3 | igual que v2 | 1,84M | 46,5% / 79,2% (test con posiciones pro + KataGo) | +315 Elo sobre v2 (IC 95% +232 a +444; 86–0–14 en 100 partidas, 200 sims MCTS) |

Notas de medición: el test de v3 mezcla posiciones profesionales y de KataGo, por lo que su precisión no es directamente comparable con la de v2; v2 sigue siendo el mejor predictor de jugadas profesionales. La pérdida de test de v3 es 2,527 y la mejor de validación 2,524; la mejor pérdida de validación de v2 es 2,608. En el enfrentamiento v3 vs v2, 96 partidas terminaron por resignación y 4 por dos pases; en esas 4 el árbitro GnuGo falló y se usó la puntuación ingenua sin retirada de piedras muertas (v3 ganó 2 de ellas y seguiría liderando 84–16 si las 4 fueran para v2). v3 no se ha medido todavía en el test solo profesional de v2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,84M de parámetros y entradas de 18 planos de 19×19, el modelo es muy pequeño y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en GPU de Apple Silicon (MPS), y la inferencia es viable en CPU o en cualquier GPU con soporte PyTorch.
- Cabe en GPU de consumo: sí, por tamaño (1,84M de parámetros); no se detallan modelos concretos.
- Opciones de despliegue: checkpoints de PyTorch cargados con `torch.save`; el proyecto LucidTree incluye motor GTP, API y `download_checkpoint`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; solo se indica que la evaluación de v2 cuesta aproximadamente 1,3× la de v1 en CPU.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidTree v2 | YianXie | 1,84M | 18 planos | MIT | Hugging Face (YianXie/LucidTree) |
| LucidTree v3 | YianXie | 1,84M | 18 planos | MIT | Hugging Face (YianXie/LucidTree) |
| LucidTree v1 | YianXie | 1,71M | 6 planos | MIT | Hugging Face (YianXie/LucidTree) |
| KataGo (kata1) | KataGo | no disponible | no disponible | no disponible en la información | katagoarchive.org (datos de self-play citados) |
| GnuGo | proyecto GnuGo | no aplica (motor clásico) | no aplica | no disponible en la información | usado como árbitro y referencia de nivel 1 y 10 |

No se dispone de datos de parámetros, contexto ni licencia de KataGo ni de GnuGo en la información proporcionada; la comparación directa con ellos se limita a la fuerza medida (v1 frente a GnuGo nivel 1 y 10) y al uso de partidas kata1 como datos de entrenamiento de v3.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento se limita a partidas profesionales 19×19 con komi 5,5–7,5 (v2) y a partidas kata1 con komi 5,5–8,5 (v3), por lo que el comportamiento fuera de esos regímenes de komi no está garantizado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la red puede producir evaluaciones o políticas poco fiables en posiciones alejadas de la distribución de entrenamiento (handicap, tableros distintos de 19×19, komi extremo).
- Limitaciones de contexto o idioma: no hay contexto textual ni capacidades multilingües; la entrada es fija (6 o 18 planos) y no incluye komi, lo que obligó a enmascarar el objetivo de valor en el 58,9% de las posiciones de v3.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: v3 es el modelo por defecto y el más fuerte, pero su precisión de predicción de jugadas no es comparable con la de v2 porque su test incluye posiciones de KataGo; v3 aún no se ha evaluado en el test solo profesional de v2. En 4 de las 100 partidas del enfrentamiento v3 vs v2 el árbitro GnuGo falló y se usó puntuación ingenua. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los checkpoints son `torch.save`, por lo que requieren cargar código de PyTorch y no son formatos portables tipo GGUF o safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YianXie/LucidTree
- Dataset: https://huggingface.co/datasets/YianXie/LucidTree-Dataset
- Repositorio del proyecto: https://github.com/YianXie/LucidTree
- Archivo de partidas de self-play de KataGo kata1: https://katagoarchive.org/kata1/traininggames/
