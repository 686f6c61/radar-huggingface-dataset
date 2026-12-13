# NewSonnet/flychess

## Resumen

Flychess (FlyNet) es un modelo de política para ajedrez desarrollado por NewSonnet (con el código fuente alojado en el repositorio de EF-Code). Se trata de una red neuronal recurrente dispersa entrenada desde inicialización aleatoria sobre posiciones etiquetadas por Stockfish, que mapea una representación inspeccionable del tablero a una política sobre un vocabulario fijo de acciones UCI y a una estimación acotada de valor desde la perspectiva del lado que mueve.

El modelo no es un modelo de lenguaje: es un agente de decisión específico para ajedrez. Su interés técnico reside en la arquitectura, un grafo recurrente firmado y disperso de 1.024 nodos y 32.000 aristas dirigidas, con tres actualizaciones síncronas del estado, que se aparta del transformer convencional y del enfoque de AlphaZero (que usa redes residuales convolucionales). No se emplean pesos preentrenados: todo el aprendizaje parte de semillas registradas.

La relevancia de esta ficha es limitada pero concreta: el modelo es pequeño (repo de 0,1 GB), se publica con recibos de procedencia verificables (hashes de tensores, semillas, metadatos del dataset) y su rendimiento está documentado de forma honesta como acuerdo con el profesor Stockfish, no como fuerza de juego. Es un artefacto de investigación reproducible más que un motor listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente dispersa (grafo firmado dirigido con 3 actualizaciones síncronas), con cabezas lineal de política y de valor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; entrada de 851 características por posición) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin capacidades de lenguaje) |
| Licencia | other (licencia personalizada; consultar términos en el repositorio) |
| Formato de pesos | SafeTensors (`flynet.safetensors`) más grafo en NumPy comprimido (`flynet-graph.npz`) y metadatos JSON |

Otras especificaciones del contrato del modelo:

| Propiedad | Valor |
|---|---|
| Características de entrada | 851 |
| Acciones de política | 4.544 formas de movimiento UCI fijas |
| Salida de valor | Escalar en [-1, 1] desde la perspectiva del lado que mueve |
| Grafo publicado | 1.024 nodos y 32.000 aristas dirigidas firmadas |
| Actualizaciones recurrentes | 3 |
| Gestión de movimientos legales | Aplicada por el entorno de ajedrez tras el puntuado neuronal |
| Serialización | Tensores PyTorch en SafeTensors; grafo en arrays NumPy comprimidos |

## Arquitectura y entrenamiento

La entrada son 851 valores que codifican doce planos de piezas, el lado que mueve, los derechos de enroque, un plano one-hot de captura al paso, contadores de movimientos y recuentos normalizados de piezas. Esta entrada pasa por una proyección lineal con layer norm y tanh que genera una señal de impulso (*drive*). A partir de ahí, el estado se propaga por el grafo disperso durante tres pasos: en cada paso, los mensajes hacia cada nodo se calculan como la suma de `sign[source,target] * gain[source,target] * state[source]`, y el estado se actualiza con una mezcla `0.65 * state + 0.35 * tanh((messages + drive + bias) * scale[step])`. Tras la recurrencia, los nodos de lectura pasan por una lineal con layer norm y activación GELU, y de ahí salen la cabeza de política (logits sobre 4.544 movimientos) y la cabeza de valor (tanh, acotada a [-1, 1]).

El entrenamiento es puramente supervisado: 500.000 posiciones etiquetadas por Stockfish durante tres épocas, con 495.000 posiciones de entrenamiento y 5.000 de validación retenidas. El grafo se genera a partir de una semilla entera registrada y todos los tensores entrenables se inicializan desde semillas registradas, sin usar pesos preentrenados. Stockfish actúa como profesor externo y no está embebido en los pesos. El recibo de publicación registra el commit exacto del código fuente, los hashes de los tensores, el resumen del grafo, los metadatos del dataset, la configuración de entrenamiento y los resultados de verificación. El autor advierte explícitamente que el diseño del grafo es una abstracción de ingeniería con regiones nombradas y no una reconstrucción de un conectoma biológico.

## Capacidades

- Selección de movimientos de ajedrez sobre una política de 4.544 formas UCI, con enmascaramiento de movimientos legales aplicado fuera del grafo neuronal.
- Estimación de valor acotada en [-1, 1] desde la perspectiva del lado que mueve, utilizable como señal de evaluación de posición.
- Representación del tablero inspeccionable (851 características con planos explícitos), lo que facilita el análisis y la depuración.
- Inferencia en CPU: el ejemplo de la model card carga el modelo con `device="cpu"` y ejecuta una decisión legal.
- Reproducibilidad verificable mediante semillas, hashes y recibos de publicación.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo permite estudiar si un grafo recurrente disperso puede aprender una política de ajedrez frente a una red convolucional residual, sirviendo como línea base reproducible en experimentos académicos.
- Análisis de posiciones con señal de valor: la cabeza de valor acotada permite ordenar posiciones por evaluación estimada en herramientas de análisis o anotación de partidas, siempre con la cautela de su error absoluto medio de 0,3066.
- Generación de datasets sintéticos de ajedrez: la política puede producir movimientos sobre posiciones etiquetadas para aumentar corpus de entrenamiento o para estudios de destilación, dado su bajo coste computacional.
- Docencia y demostraciones de aprendizaje supervisado: el contrato claro (entradas, acciones, salidas) y la ausencia de pesos preentrenados lo hacen adecuado para explicar pipelines completos de entrenamiento con profesor.
- Verificación de reproducibilidad: los recibos con hashes y semillas permiten auditar que una ejecución local reproduce exactamente los artefactos publicados, un caso de uso en ingeniería de ML orientada a la trazabilidad.
- Integración en aplicaciones web de ajedrez: el repositorio fuente incluye una aplicación de navegador, por lo que el modelo puede servir como oponente ligero o asistente en demos interactivas.
- Pruebas de infraestructura de despliegue: por su tamaño reducido, es útil para validar pipelines de carga de SafeTensors, gestión de grafos en NumPy y evaluación con `python-chess` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados sobre el conjunto de validación retenido (5.000 posiciones):

| Métrica | Resultado |
|---|---:|
| Acuerdo top-1 con el profesor (Stockfish) | 20,84 % |
| Acuerdo top-5 con el profesor (Stockfish) | 45,34 % |
| Error absoluto medio de la cabeza de valor | 0,3066 |

No se han publicado resultados de benchmarks de fuerza de juego (Elo), MMLU, HumanEval, GSM8K ni de ningún otro estándar en la información disponible. El propio autor indica que estas métricas miden el acuerdo con Stockfish y la precisión de la cabeza de valor, y no establecen fuerza de juego ni validez biológica; una afirmación de fuerza requeriría un benchmark de partidas fijas con ajustes de motor, controles de tiempo, colores y suite de evaluación documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero el repositorio completo ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera con soporte PyTorch; el ejemplo oficial usa CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: el runtime propio de Flychess (`flychess.flynet` y `flychess.flynet_training`), instalable con `pip install -e '/content/flychess[flynet]'`; requiere `torch`, `numpy`, `safetensors`, `huggingface_hub` y `python-chess`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La inferencia implica una proyección lineal, tres pasos de propagación sobre 32.000 aristas y dos cabezas ligeras, lo que sugiere coste muy bajo por posición, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flychess (FlyNet) | RNN dispersa sobre grafo | no disponible (repo de 0,1 GB) | 851 características | 4.544 acciones + valor | other | Hugging Face + GitHub |
| AlphaZero (referencia) | ResNet convolucional + MCTS | no disponible en la información | Planos de tablero | Política + valor | no disponible | No público como pesos |
| Leela Chess Zero | ResNet + MCTS | no disponible en la información | Planos de tablero | Política + valor | GPL (código) | Pesos públicos en su web |

La comparación con AlphaZero y Leela Chess Zero es únicamente cualitativa: ambos emplean búsqueda de árbol (MCTS) acoplada a la red, mientras que Flychess publica solo la política neuronal sin búsqueda documentada. No se dispone de datos de parámetros, contexto ni rendimiento de los competidores en la información proporcionada, por lo que no es posible una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El acuerdo top-1 con Stockfish es del 20,84 %, lo que indica que en cuatro de cada cinco posiciones el movimiento elegido no coincide con el del profesor; no debe interpretarse como un motor de ajedrez competitivo.
- No se ha publicado ninguna evaluación de fuerza de juego (Elo) ni benchmark de partidas; cualquier uso como oponente debe calibrarse empíricamente.
- El error absoluto medio de la cabeza de valor (0,3066) es alto para uso en análisis serio de posiciones.
- El modelo no aísla el efecto de la arquitectura recurrente dispersa: el autor reconoce que un modelo feed-forward con el mismo número de parámetros entrenado sobre las mismas posiciones sería la comparación arquitectónica adecuada, y no se ha publicado.
- Licencia "other": es imprescindible revisar los términos exactos del repositorio antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- No hay datos sobre sesgos, idiomas ni alucinación porque el modelo no procesa lenguaje natural; los riesgos propios de los LLM no aplican, pero sí el riesgo de sobreinterpretar sus métricas.
- El grafo es una abstracción de ingeniería y el autor declara explícitamente que no guarda relación con conectomas biológicos ni con cognición animal.
- El repositorio tiene solo 3 descargas y 0 likes, sin comunidad ni soporte documentado más allá de la model card y el repositorio fuente.
- La fecha de creación registrada (2026-09-17) es posterior a la fecha actual, lo que conviene verificar antes de citar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/flychess
- Repositorio fuente de Flychess: https://github.com/EF-Code/flychess
- No se han encontrado papers, blogs, demos ni otros enlaces en la información disponible.
