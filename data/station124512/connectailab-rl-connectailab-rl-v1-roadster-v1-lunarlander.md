# station124512/connectailab-rl-connectailab-rl-v1-roadster-v1-lunarlander

## Resumen

connectailab-rl-connectailab-rl-v1-roadster-v1-lunarlander es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo DQN (Deep Q-Network) para resolver el entorno LunarLander-v3 de Gymnasium. Lo desarrolla el usuario station124512 en el marco de una colaboración entre CONNECT AI LAB y AI CITY BUILDERS, dentro de un curso de refuerzo (etiquetado como "quinta lección de IA de refuerzo"). No es un modelo de lenguaje: es una política neuronal compacta que mapea un vector de estado de 8 dimensiones a una de cuatro acciones discretas.

El interés del artefacto es fundamentalmente didáctico y de referencia: ilustra el ciclo completo de entrenamiento DQN (replay buffer, red objetivo, exploración epsilon-greedy) sobre un problema de control continuo con recompensa densa. El autor declara una puntuación media de 215,6 en 10 episodios no vistos, por encima del umbral de 200 que el propio autor fija como criterio de éxito en LunarLander-v3.

El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con una red de tres capas densas (8-128-128-4) cuyos pesos ocupan unos pocos cientos de kilobytes. No hay información publicada sobre licencia, idiomas ni datos de entrenamiento más allá de la configuración de hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con activación ReLU: 8 → 128 → 128 → 4 |
| Parametros totales | Aproximadamente 18.692 (8×128 + 128 + 128×128 + 128 + 128×4 + 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de refuerzo con estado de 8 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante de PyTorch, `model.pt`) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, `state_dict` serializado con `torch.save`) |

## Arquitectura y entrenamiento

La política es una red neuronal totalmente conectada de tres capas lineales con ReLU entre ellas. La entrada son 8 variables de estado del módulo lunar (posición x e y, velocidad x e y, ángulo, velocidad angular y contacto de cada una de las dos patas); la salida son 4 valores Q correspondientes a las acciones "no hacer nada", "motor izquierdo", "motor principal" y "motor derecho". La acción se selecciona por `argmax` sobre esos valores Q.

El entrenamiento sigue el esquema DQN clásico con red objetivo y actualización periódica. Los hiperparámetros declarados por el autor son: 200.000 pasos totales, 128 unidades ocultas, tasa de aprendizaje 0,0005, factor de descuento gamma 0,99, fracción de exploración 0,3, frecuencia de sincronización de la red objetivo cada 500 pasos y tamaño de lote 128. No se especifica el tamaño del replay buffer, la política de decaimiento de epsilon ni la semilla utilizada. No hay indicios de entrenamiento con datos supervisados, RLHF ni DPO, ya que el paradigma es puramente de refuerzo sobre recompensa del entorno.

## Capacidades

- Control de aterrizaje en LunarLander-v3: decide en cada paso entre cuatro acciones discretas para posar el módulo entre las dos banderas.
- Política greedy determinista: dado un estado de 8 números, devuelve la acción de mayor valor Q mediante `argmax`.
- Inferencia en CPU: la red es tan pequeña que se ejecuta sin GPU y con latencia despreciable por paso.
- Integración directa con Gymnasium: el bucle de evaluación puede conectar la salida del modelo con `env.step(action)`.
- Reproducibilidad del artefacto: los pesos se cargan con `torch.load` y `load_state_dict` sobre la arquitectura declarada.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia de DQN: sirve como referencia funcional para comparar implementaciones propias del algoritmo sobre LunarLander-v3, ya que el autor publica hiperparámetros y puntuación media.
- Verificación de pipelines de RL: se puede usar como política "base" en pruebas de integración de entornos Gymnasium para comprobar que el bucle de evaluación, el renderizado y el cálculo de recompensa funcionan.
- Benchmark interno de entornos de control: al fijar una puntuación de 215,6 en 10 episodios, permite contrastar variantes del entorno (cambios de gravedad, viento o recompensa) frente a una política ya entrenada.
- Demostración en charlas y talleres: el vídeo `replay.mp4` y la política permiten mostrar el comportamiento aprendido sin necesidad de reentrenar.
- Punto de partida para fine-tuning con técnicas más modernas (Double DQN, Dueling DQN, PPO): los pesos iniciales sirven como inicialización en experimentos comparativos.
- Pruebas de robustez de entornos: evaluar la política en configuraciones alteradas de LunarLander-v3 para medir degradación del rendimiento y estudiar transferencia.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el `model-index` de la model card. La métrica es la puntuación media en 10 episodios no vistos, con umbral de éxito fijado por el autor en 200.

| Metrica | Entorno | Valor | Verificado |
|---|---|---|---|
| Puntuación media en 10 episodios no vistos | LunarLander-v3 | 215,6 | No (`verified: false`) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, número de episodios hasta convergencia, desviación típica entre episodios o comparación con soluciones de referencia de la comunidad) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB; los pesos de la red ocupan unos pocos cientos de kilobytes en punto flotante de 32 bits.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) ejecuta la inferencia de forma trivial.
- Cabe en cualquier GPU consumer y también en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: PyTorch nativo (`torch.load` + `state_dict`), exportación a TorchScript u ONNX si se necesita, o inclusión directa en un bucle Python con Gymnasium.
- Latencia y throughput: no publicados. Por el tamaño de la red, se espera latencia por debajo del milisegundo en CPU moderna, pero no hay medición oficial.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. Como referencia cualitativa, cualquier política DQN, Double DQN o PPO entrenada sobre LunarLander-v3 sería directamente comparable, pero no se aportan datos de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-...-lunarlander | ~18.692 | No aplica | 215,6 (media 10 episodios, no verificado) | No disponible | Hugging Face |
| Alternativas DQN/PPO en LunarLander-v3 | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización total: la política solo funciona en LunarLander-v3 con el espacio de observación y acción original; no generaliza a otros entornos ni a variantes con distinta dimensionalidad.
- Métrica no verificada: el valor 215,6 está marcado como `verified: false` en el `model-index`; procede del propio autor y no ha sido replicado de forma independiente.
- Falta de información de entrenamiento: no se documentan semilla, tamaño del replay buffer, decaimiento de epsilon ni número de ejecuciones, lo que dificulta la reproducibilidad exacta.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos: al ser un agente de control, no aplican sesgos lingüísticos, pero sí puede presentar comportamientos frágiles en estados poco representados durante el entrenamiento.
- Riesgo de sobreajuste al entorno: con 200.000 pasos y una red pequeña, es probable que el rendimiento caiga si se modifican parámetros físicos del entorno.
- Ausencia de mantenimiento declarada: el repositorio no muestra descargas ni "likes", y no hay garantía de soporte o actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/station124512/connectailab-rl-connectailab-rl-v1-roadster-v1-lunarlander
- Repositorio de CONNECT AI LAB citado en la model card: https://github.com/wonseokjung/connect-tycoon
- Curso de refuerzo de AI CITY BUILDERS citado en la model card: https://www.aicitybuilders.com/robot
