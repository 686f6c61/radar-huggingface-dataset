# PBatch23888/clashroyale

## Resumen

ClashRoyaleBuildABot Models es un conjunto de modelos ONNX de vision por computador publicados por el desarrollador PBatch23888 como soporte del proyecto de codigo abierto ClashRoyaleBuildABot. No se trata de un modelo de lenguaje, sino de una coleccion de cinco redes neuronales pequenas (entre 210 KB y 4,4 MB) mas un fichero de embeddings de referencia, cuyo objetivo es extraer el estado de una partida de Clash Royale a partir de capturas de pantalla RGB de 368 x 652 pixeles. El paquete resuelve la percepcion del juego para que un agente automatico pueda tomar decisiones: detecta unidades en el campo de batalla, identifica las cartas en la mano y la siguiente carta, y lee los digitos del HUD (vida de las torres, temporizador y contador de elixir).

La pieza central es `units_tiles.onnx`, un detector de objetos basado en una columna vertebral MobileNetV4 que combina caracteristicas multi-escala (1/8, 1/16 y 1/32) y que en lugar de predecir cajas delimitadoras opera directamente sobre una rejilla de media casilla de 64 x 36 celdas, con 110 clases de unidades (55 tropas por bando) y un desplazamiento de pies por celda. Se complementa con `card_embedder.onnx`, que proyecta recortes de 72 x 56 a un espacio de 128 dimensiones comparado por similitud coseno contra 183 vectores de referencia, y con tres pequenas CNN de lectura de digitos decodificadas con CTC.

El conjunto es relevante para quienes construyen agentes de vision para videojuegos o sistemas de extraccion de estado en tiempo real, porque demuestra un diseno compacto y desplegable en CPU o GPU NVIDIA mediante `onnxruntime`, con todos los pasos de casteo, escalado y transposicion de layout plegados en el grafo. La licencia MIT y el reducido tamano del repositorio (0,1 GB) facilitan su reutilizacion, aunque su aplicacion esta acotada al dominio especifico de Clash Royale con el HUD estandar en vertical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 multi-escala (detector de unidades); CNN pequenas para embeddings y OCR; decodificacion CTC en los lectores de digitos |
| Parametros totales | No disponible (pesos repartidos en cinco ficheros ONNX de 210 KB a 4,4 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen fija por modelo) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en ONNX en precision flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no procesa lenguaje natural; los digitos del HUD son numericos) |
| Licencia | MIT |
| Formato de pesos | ONNX; embeddings de referencia en `.npz` |

## Arquitectura y entrenamiento

`units_tiles.onnx` emplea una columna vertebral MobileNetV4 que extrae caracteristicas a tres escalas (1/8, 1/16 y 1/32) y las combina para predecir, sobre una rejilla de media casilla de 64 x 36, dos tensores: `tile_probs` con forma `[1, 220, 64, 36]` (110 clases por ambos bandos, donde la clase `2*i` corresponde al aliado y `2*i+1` al enemigo) y `foot_offsets` con forma `[1, 2, 64, 36]`, que indica por celda el desplazamiento (fila, columna) hacia donde se situan los pies de la unidad detectada. Las celdas por encima de un umbral de confianza de 0,4 se proyectan a su posicion de pies y se fusionan por canal dentro de un radio de 0,6 casillas, lo que permite mantener separadas unidades de enjambre vecinas y a la vez deduplicar activaciones en los bordes de celda. La entrada es la franja vertical de la captura que cubre la arena (del 5 % al 80 % de la altura, 489 x 368 RGB).

El detector se entreno con fotogramas de batalla sinteticos compuestos a partir de sprites de unidades pegados sobre arenas vacias con barras de vida, hechizos y elementos de ruido, usando texturas del juego y el dataset KataCR (Clash-Royale-Detection-Dataset). `card_embedder.onnx` se entrena para que cada ranura de carta quede proxima a su arte de referencia tanto en color completo como atenuada con cuña de elixir, elevada o como vista previa reducida de la siguiente carta; la asignacion entre ranuras se resuelve con el algoritmo hungaro sobre similitud coseno. Los tres lectores de digitos son CNN pequenas entrenadas con numeros renderizados en la fuente del juego sobre fondos reales mas recortes de batalla reales, y se decodifican con CTC voraz (la clase 0 es el caracter en blanco).

## Capacidades

- Deteccion de unidades en el campo de batalla sobre rejilla de media casilla, con 110 clases (aliado y enemigo por tropa) y localizacion de pies por celda.
- Identificacion de las cuatro cartas en mano y de la siguiente carta mediante embeddings de 128 dimensiones y similitud coseno con asignacion hungara.
- Extension del catalogo de cartas sin reentrenar el embedder: basta anadir el vector de referencia de la carta nueva a `card_embeddings.npz` (183 entradas actuales, incluidas evoluciones `<card>_ev1` y `blank`).
- Lectura OCR de la vida de las seis torres en un solo lote (lienzo 32 x 80, 20 pasos de tiempo, 11 clases).
- Lectura OCR del temporizador de batalla (lienzo 40 x 64, 16 pasos, 13 clases, con `+` para prorroga).
- Lectura OCR del contador de elixir (lienzo 32 x 32, 8 pasos, 11 clases).
- Ejecucion con `onnxruntime` en CPU o GPU NVIDIA (CUDA), con casteo, escalado y transposicion de layout integrados en el grafo.
- No soporta tool calling, agentes de lenguaje, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modulo de percepcion visual.

## Casos de uso

- Agente automatico de juego: el paquete completo alimenta al bot ClashRoyaleBuildABot con el estado de la partida (unidades, cartas, vida, tiempo y elixir) en cada fotograma, permitiendo que la logica de decision opere sobre datos estructurados en lugar de pixeles.
- Extraccion de estado para analitica de partidas: procesar grabaciones o capturas en lote con `units_tiles.onnx` y los lectores OCR para reconstruir la evolucion de la batalla y calcular metricas como elixir gastado, unidades desplegadas o curvas de vida de torres.
- Investigacion en vision para videojuegos: servir de referencia para disenos de deteccion sin cajas delimitadoras sobre rejillas densas, con offsets de pies y fusion por radio, aplicable a otros juegos con perspectiva cenital.
- Deteccion de unidades en tiempo real en hardware modesto: al ser modelos de pocos megabytes y ejecutarse en CPU con `onnxruntime`, permiten inferencia continua sin GPU dedicada en equipos de escritorio o portatiles.
- Reconocimiento de cartas robusto a estados visuales: el embedder con similitud coseno y asignacion hungara sirve para identificar cartas aunque esten atenuadas, elevadas o en vista previa, util en herramientas de seguimiento de mazo y estadisticas de mano.
- Lectura de HUD en capturas reales: los tres lectores CTC pueden reutilizarse como base para extraer cifras de interfaz en otros juegos con fuentes y lienzos similares, ajustando el entrenamiento.
- Validacion de pipelines de percepcion: el conjunto permite comparar estrategias de fusion multi-fotograma (el bot aplica filtrado de mazo, mascaras de torre y rio, y seguimiento temporal) frente a la deteccion por fotograma aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los modelos (210 KB a 4,4 MB) la huella en memoria es minima y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA y `onnxruntime-gpu`; no se requiere hardware de gama alta.
- CPU: los modelos estan disenados para ejecutarse tambien en CPU mediante `onnxruntime`, sin necesidad de GPU.
- GPU consumer: si, cabe en cualquier RTX o GTX moderna e incluso en iGPU, dado el reducido tamano de los ficheros.
- Opciones de despliegue: `onnxruntime` (CPU y CUDA); el proyecto integra la descarga y verificacion SHA-256 automatica mediante `clashroyalebuildabot install`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClashRoyaleBuildABot Models | Deteccion en rejilla + embeddings + OCR (ONNX) | No disponible (5 ficheros de 210 KB a 4,4 MB) | No aplica | MIT | Hugging Face y GitHub |
| KataCR (Clash-Royale-Detection-Dataset) | Dataset de deteccion de Clash Royale | No aplica | No aplica | No disponible | GitHub |
| Detectores genericos tipo YOLO | Deteccion con cajas delimitadoras | Millones (segun variante) | No aplica | Variable | Multiples repositorios |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Disenado exclusivamente para capturas de Clash Royale redimensionadas a 368 x 652 con el HUD estandar en vertical; no generaliza a otras resoluciones, layouts ni juegos sin reentrenamiento.
- `units_tiles.onnx` se entrena con fotogramas sinteticos; en batallas reales puede omitir unidades muy ocluidas o confundir tropas visualmente similares. El bot lo mitiga con filtrado de mazo, mascaras de torre y rio, y seguimiento multi-fotograma.
- Los lectores de digitos descartan lecturas con confianza inferior a 0,8 cuando ventanas emergentes o sprites ocluyen el texto del HUD, lo que puede producir huecos en el estado extraido.
- Riesgo de error en la asignacion de cartas si el arte de una carta nueva no se anade a `card_embeddings.npz`, ya que el embedder no la reconocera.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- No se documentan sesgos eticos ni de representacion, al tratarse de un modelo de percepcion sobre un videojuego concreto.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene revisar la licencia del proyecto ClashRoyaleBuildABot para los terminos completos.
- El uso de bots en Clash Royale puede contravenir los terminos de servicio del juego; la licencia del modelo no exime de esa responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/clashroyale
- Repositorio ClashRoyaleBuildABot: https://github.com/Pbatch/ClashRoyaleBuildABot
- Licencia del proyecto: https://github.com/Pbatch/ClashRoyaleBuildABot/blob/main/LICENSE.md
- Codigo del detector de unidades: https://github.com/Pbatch/ClashRoyaleBuildABot/blob/main/clashroyalebuildabot/detectors/unit_detector.py
- Dataset KataCR (Clash-Royale-Detection-Dataset): https://github.com/wty-yy/Clash-Royale-Detection-Dataset
