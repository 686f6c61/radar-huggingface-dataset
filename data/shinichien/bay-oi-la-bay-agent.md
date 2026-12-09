# ShiniChien/bay-oi-la-bay-agent

## Resumen

`bay-oi-la-bay-agent` es una política de aprendizaje por refuerzo entrenada con PPO para jugar a *Bẫy Ơi Là Bẫy*, un videojuego de plataformas de tipo "troll" (bloques ocultos, suelos falsos y trampas que penalizan el abuso del salto) con niveles generados a partir de una semilla. El autor es ShiniChien y el modelo se publica bajo licencia MIT como un artefacto pequeño y autocontenido orientado a la experimentación en RL.

No es un modelo de lenguaje: se trata de una red neuronal convolucional pequeña (unos 348.664 parámetros) que recibe una rejilla de observación de 17×32 celdas con la apariencia visual de cada celda y 13 variables de estado del jugador, y emite una de 7 acciones discretas. Su relevancia es la de un caso de estudio reproducible de RL aplicado a videojuegos: entrenado únicamente en CPU, con recompensas diseñadas para castigar el avance falso y la muerte, y con evaluación sobre niveles no vistos.

El modelo se distribuye como pesos en `policy.json` (formato base64 float32 para su ejecución en navegador) y `model.pt` (state_dict de PyTorch). No dispone de contexto lingüístico, cuantizaciones ni capacidades generativas; cualquier uso fuera del juego para el que fue entrenado carece de sentido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: rejilla one-hot → 3 convoluciones (16, 32, 32 canales) → concatenación del vector de jugador → capa fully connected de 256 → cabeza de política (7 acciones) + cabeza de valor |
| Parámetros totales | 348.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 17×32 celdas + 13 variables de estado) |
| Tipos de cuantización | no disponible (pesos float32 en `policy.json` y `model.pt`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `policy.json` (float32, base64, layouts de torch) y `model.pt` (state_dict de PyTorch) |

## Arquitectura y entrenamiento

La política es una red convolucional pequeña que procesa una rejilla one-hot de 17×32 celdas que representa lo que cada celda *parece* alrededor del jugador (vacía, con aspecto sólido, peligro visible, enemigo, moneda, bloque ?, meta, checkpoint, objeto, jugador), más un vector de 13 números de estado del jugador. Las trampas ocultas no forman parte de la observación y el suelo falso se ve como suelo real, de modo que la observación es "justa" respecto a lo que ve un humano en pantalla. La salida es una distribución sobre 7 acciones (noop, izquierda, derecha, salto, izquierda+salto, derecha+salto, abajo), cada una mantenida 4 fotogramas (1/15 s).

El entrenamiento usa PPO durante 5.632.000 pasos del agente (22.528.000 fotogramas del juego), solo en CPU (4 núcleos, sin GPU), con dificultad 1 y un nivel aleatorio nuevo en cada episodio, de forma que nunca entrena sobre los niveles de evaluación. La función de recompensa otorga +0,1 por cada celda de progreso máximo *nuevo*, −0,3 por muerte, +10 solo por alcanzar la meta real (las banderas falsas no pagan nada) y −0,001 por paso; las monedas no dan recompensa porque son cebo. La muerte no termina el episodio: el agente reaparece en el último checkpoint, y el episodio acaba al alcanzar la meta o tras 1500 pasos.

## Capacidades

- Control de un agente en un juego de plataformas 2D con observación visual por rejilla y 7 acciones discretas.
- Navegación con progreso medido por celdas nuevas alcanzadas, con política voraz (greedy) en evaluación.
- Gestión de checkpoints y reaparición tras muerte dentro del mismo episodio.
- Generalización limitada a niveles generados por semilla no vistos durante el entrenamiento.
- Ejecución en navegador cargando `policy.json` desde el repositorio de Hugging Face.
- Reproducción de partidas grabadas fotograma a fotograma para inspección.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- **Estudio de referencia (baseline) en RL para videojuegos**: sirve como punto de partida reproducible para comparar algoritmos de RL (PPO frente a otras variantes) sobre el mismo entorno y semillas, dado que el autor lo describe explícitamente como un baseline pequeño entrenado en CPU.
- **Docencia y demostraciones de PPO**: el repositorio incluye la curva de entrenamiento (`progress.csv`) y un vídeo del proceso (`journey.mp4`), lo que permite ilustrar el efecto del diseño de recompensas y del currículo de dificultad en un curso de aprendizaje por refuerzo.
- **Investigación sobre recompensas y "troll" en entornos**: el juego castiga el abuso del salto y usa cebos (monedas sin recompensa, banderas falsas), lo que lo convierte en un banco de pruebas para estudiar cómo distintos diseños de recompensa afectan al comportamiento exploratorio.
- **Integración en el navegador como agente jugador**: al cargar `policy.json` desde Hugging Face, el juego ejecuta la política en el cliente; útil para demostraciones interactivas sin infraestructura de servidor.
- **Análisis de observabilidad parcial**: como la observación solo incluye lo visible en pantalla, el modelo permite estudiar el rendimiento de agentes con información parcial y trampas ocultas, sin acceso a estado privilegiado del entorno.
- **Reproducción y auditoría de partidas**: cada ejecución se graba como una partida humana y puede reproducirse con `node tests/replay.js`, lo que facilita la depuración de comportamientos y la verificación de resultados de evaluación.

## Benchmarks y rendimiento

Evaluación con política voraz, un intento por nivel, sobre 32 niveles no vistos (semillas `test-0` en adelante), 1500 pasos (100 s) por nivel y reaparición en checkpoints tras cada muerte:

| Dificultad | Progreso máximo | Niveles superados | Muertes por nivel |
|---|---|---|---|
| 1 | 24,1 % | 0,0 % | 11,1 |
| 2 | 16,1 % | 0,0 % | 12,7 |
| 3 | 14,2 % | 0,0 % | 13,6 |

Como referencia, el autor indica que políticas simples (aleatoria, siempre a la derecha, derecha + salto repetido) alcanzan alrededor del 4 % de progreso y no superan ningún nivel. Durante el entrenamiento, muestreando acciones, se alcanzó aproximadamente un 30 % de progreso en niveles frescos de dificultad 1; en la última ventana de entrenamiento el retorno fue 5,684, el progreso 0,308 y la tasa de superación 0,005. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento se realizó solo en CPU (4 núcleos, sin GPU) y la política es de 348.664 parámetros, por lo que la inferencia cabe holgadamente en cualquier CPU moderna.
- GPU: no se requiere GPU; no hay datos publicados sobre aceleración con GPU ni sobre latencia con hardware específico.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en entornos sin GPU, dado el tamaño del modelo.
- Despliegue: navegador (carga de `policy.json` desde Hugging Face) y Python con PyTorch (`model.pt` y la clase `Policy` de `rl/train_ppo.py`).
- vLLM, llama.cpp, Ollama y TGI no son aplicables: no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bay-oi-la-bay-agent | Política RL (PPO) para plataformas 2D | 348.664 | no aplica | 24,1 % de progreso a dificultad 1; 0 % de niveles superados | MIT | Hugging Face |
| Políticas simples del mismo entorno (aleatoria, siempre derecha, derecha + salto) | Heurísticas / baseline | no disponible | no aplica | ~4 % de progreso; 0 % de niveles superados | no disponible | Referenciadas en la model card |
| Agentes RL para otros juegos de plataformas (p. ej. entrenados con PPO sobre entornos tipo Gym) | Política RL | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un agente pequeño y de primera generación, descrito por el propio autor como baseline y no como jugador fuerte: no supera ningún nivel de evaluación en las 32 semillas de prueba.
- El rendimiento cae con la dificultad (24,1 % a dificultad 1 frente a 14,2 % a dificultad 3) y la política voraz rinde peor que el muestreo usado durante el entrenamiento (≈30 % de progreso en niveles frescos de dificultad 1).
- La observación es parcial y no incluye trampas ocultas; el suelo falso se percibe como suelo real, lo que limita la planificación.
- Riesgo de sobreajuste al generador de niveles: aunque se evalúa en semillas no vistas, todos los niveles proceden del mismo generador y de la misma dificultad de entrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente, no soporta tool calling, no es multilingüe y no tiene capacidades de visión general, audio ni modo de pensamiento.
- La licencia MIT permite uso comercial y modificación, pero el código del juego y de entrenamiento (`ShiniChien/CatSupermario`) es privado por ahora, lo que puede dificultar la reproducción completa.
- El enlace al juego apunta a un artefacto de Claude; su disponibilidad a largo plazo no está garantizada.
- No se han publicado datos sobre sesgos, calibración ni robustez fuera del entorno del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShiniChien/bay-oi-la-bay-agent
- Pesos para navegador: https://huggingface.co/ShiniChien/bay-oi-la-bay-agent/resolve/main/policy.json
- Juego (artefacto de Claude): https://claude.ai/artifact/CXZjRfTwA1FhPJ6adWFXdw
- Código del juego y de entrenamiento (GitHub, privado por ahora): ShiniChien/CatSupermario
- Repositorio del modelo en Hugging Face (archivos `model.pt`, `eval.json`, `progress.csv`, `journey.mp4`): https://huggingface.co/ShiniChien/bay-oi-la-bay-agent/tree/main
