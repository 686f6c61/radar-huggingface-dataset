# samwenke/robo-smash64-ppo-5920

## Resumen

Robo Smash64 PPO — Update 5920 es una política de control (frame policy) de 13,42 millones de parámetros entrenada para jugar a Super Smash Bros. de Nintendo 64 directamente desde píxeles. La desarrolla el usuario samwenke y se publica en Hugging Face bajo el pipeline `reinforcement-learning`. El modelo recibe fotogramas RGB a 320 × 240 y emite dos acciones de mando independientes por observación, que el emulador ejecuta fotograma a fotograma a 60 Hz (30 observaciones por segundo).

La política se inicializó mediante clonación de conducta (behavior cloning) y se refinó con PPO durante 5.920 actualizaciones en un combate a tres minutos en el escenario Dream Land, con Mario controlado por la política y Fox, Pikachu y Samus controlados por CPU de nivel 9, con objetos activados. La arquitectura combina un codificador convolucional residual de fotogramas, un tronco de seis capas con gated delta-rule y atención de ventana deslizante, y una cabeza de controlador factorizada.

Su relevancia es acotada pero interesante: es un ejemplo reproducible de política visual con memoria recurrente para un entorno de juego clásico, con evaluación publicada sobre 240 combates y un paquete de inferencia aislado. No es un modelo de lenguaje ni de propósito general: es un agente especializado en una única tarea y un único entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional residual de fotogramas + tronco de 6 capas con gated delta-rule y atención de ventana deslizante + cabeza de controlador factorizada |
| Parametros totales | 13.421.207 (120 tensores) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de tokens; usa memoria recurrente con clave-valor en caché y ventana deslizante. La memoria se recorta cada `model.config.frames` decisiones |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de visión y control, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (config.json + model.safetensors + actions.json) |

## Arquitectura y entrenamiento

El modelo es una política de tipo actor para aprendizaje por refuerzo con observaciones visuales. Un codificador convolucional residual procesa cada fotograma RGB, redimensionado internamente a 120 × 160 tras convertir la imagen de sRGB uint8 a RGB lineal en el rango [-1, 1]. La representación pasa por un tronco de seis capas basado en gated delta-rule con atención de ventana deslizante, que aporta memoria recurrente entre observaciones mediante una caché clave-valor (`past_key_values`). La cabeza de salida es un controlador factorizado que produce dos acciones muestreadas de forma independiente por observación; cada acción corresponde a un fotograma de consola a 60 Hz, de modo que se generan 30 observaciones por segundo.

El entrenamiento partió de clonación de conducta sobre demostraciones y continuó con PPO durante 5.920 actualizaciones en un combate a tres minutos en Dream Land (Mario contra Fox, Pikachu y Samus, CPU nivel 9, objetos activados). El checkpoint de origen es `smash64-impala-ppo-damage-r1/update-5920`, exportado con Transformers 5.14.1 y PyTorch 2.11.0. El modelo no recibe observaciones de memoria del juego ni acciones previas: solo píxeles RGB y su propia memoria recurrente. El código de entrenamiento, la ROM, el crítico, el estado del optimizador y los conjuntos de demostración no se publican.

## Capacidades

- Control visual de un personaje (Mario) en Super Smash Bros. de N64 a partir únicamente de fotogramas RGB.
- Memoria recurrente entre observaciones mediante caché clave-valor, con recorte periódico de la memoria.
- Muestreo estocástico de dos acciones de mando independientes por observación, con temperaturas configurables (la evaluación usa temperatura 1,0).
- Salida de clases de controlador y probabilidades asociadas, más nombres decodificados de controlador.
- Inferencia en CPU con PyTorch y aceleración opcional en GPU con Flash Linear Attention, causal-conv1d y Flash Attention 4.
- No soporta tool calling, function calling, agentes de propósito general, generación de texto, código, matemáticas, visión general ni capacidades multilingües: es un agente especializado en una única tarea.

## Casos de uso

- Investigación en aprendizaje por refuerzo visual: sirve como línea base reproducible para comparar algoritmos de RL (PPO, IMPALA, clonación de conducta) en un entorno de juego con observaciones de píxeles y memoria recurrente.
- Evaluación de arquitecturas con estado recurrente: el tronco de gated delta-rule con atención de ventana deslizante permite estudiar el efecto de la memoria en tareas de control parcialmente observables, donde el agente debe recordar posiciones y estados del combate.
- Benchmark de agentes de juego en N64: el paquete incluye un script `example.py` y un fotograma de muestra que permiten verificar la inferencia y comparar políticas sobre el mismo entorno y las mismas condiciones de evaluación.
- Estudio de generalización frente a dificultad: la barrida de dificultad publicada (niveles 3 a 9, en solitario y a cuatro jugadores) sirve para analizar cómo degrada el rendimiento al aumentar la dificultad de la CPU.
- Integración en pipelines de emulación: la política se conecta a un emulador que avanza exactamente un fotograma por acción; es útil para montar entornos de entrenamiento o demostraciones automatizadas con captura de vídeo a 320 × 240 y 30 fps.
- Análisis de robustez y sesgos de políticas visuales: al depender solo de píxeles y no de memoria del juego, el modelo permite estudiar cuánta información del estado es recuperable desde la imagen y la memoria recurrente.
- Docencia y divulgación: ejemplo compacto (13,42 M de parámetros, repo de 0,1 GB) de un agente de RL visual con código de inferencia aislado y evaluación cuantitativa publicada.

## Benchmarks y rendimiento

Evaluación principal: 100 combates nuevos con semillas independientes en el entorno de entrenamiento, temperatura 1,0.

| Metrica | Resultado |
|---|---:|
| Combates completados | 100 |
| Victorias | 54 |
| Empates | 11 |
| Derrotas | 35 |
| Tasa de victoria | 54% |
| Tasa de victoria o empate | 65% |
| KOs acreditados medios | 4,12 |
| Caídas medias | 2,92 |
| Daño infligido medio | 589,79 |
| Daño recibido medio | 338,60 |
| Puntuación media (KOs menos caídas) | +1,20 |
| Retorno medio | 9,76895 |

Barrida de dificultad: 140 combates adicionales (10 episodios por nivel entre 3 y 9), Dream Land, tres minutos, temperatura 1,0.

| Dificultad CPU | Solo Fox V/E/D | Tasa solo | Cuatro jugadores V/E/D | Tasa cuatro |
|---:|---:|---:|---:|---:|
| 3 | 8/0/2 | 80% | 4/1/5 | 40% |
| 4 | 7/2/1 | 70% | 5/2/3 | 50% |
| 5 | 9/0/1 | 90% | 7/1/2 | 70% |
| 6 | 5/5/0 | 50% | 4/2/4 | 40% |
| 7 | 5/3/2 | 50% | 8/1/1 | 80% |
| 8 | 7/0/3 | 70% | 5/1/4 | 50% |
| 9 | 4/3/3 | 40% | 4/2/4 | 40% |

Agregados de la barrida: en solitario contra Fox, 45 victorias, 13 empates y 12 derrotas en 70 combates (64,3% de victorias); a cuatro jugadores, 37 victorias, 10 empates y 23 derrotas en 70 combates (52,9% de victorias). Todos los episodios terminaron con normalidad y los 240 vídeos de evaluación se verificaron a 320 × 240 y 30 fps. Cada condición de dificultad tiene solo diez ensayos, por lo que la incertidumbre de muestreo es alta.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 13,42 millones de parámetros, los pesos en fp32 ocupan aproximadamente 54 MB y en fp16 unos 27 MB; el cuello de botella es la caché recurrente y el coste por fotograma, no el tamaño del modelo.
- GPU recomendadas: cualquiera con soporte para Flash Linear Attention, causal-conv1d y Flash Attention 4 si se desea aceleración; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo y del repositorio (0,1 GB).
- Opciones de despliegue: el paquete incluye una implementación de inferencia aislada con `example.py` y carga mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`; se documenta inferencia en CPU con PyTorch y aceleración opcional en GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. La política produce 30 observaciones por segundo por construcción (dos acciones por observación a 60 Hz), pero no se publican mediciones de latencia ni de throughput de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. No obstante, por categoría (políticas visuales para juegos N64), las alternativas habituales serían agentes de RL propios entrenados sobre el mismo emulador; no se dispone de datos de parámetros, contexto, rendimiento ni licencia de esas alternativas en la información proporcionada.

| Modelo | Parametros | Contexto / memoria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robo Smash64 PPO 5920 | 13,42 M | Memoria recurrente con ventana deslizante; sin ventana de tokens | 54% de victorias en 100 combates (4 jugadores, nivel 9) | No disponible | Hugging Face, repo de 0,1 GB |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para un único personaje (Mario), un único escenario (Dream Land), un formato de combate concreto (tres minutos, objetos activados) y un conjunto fijo de oponentes (Fox, Pikachu, Samus). Los resultados no implican rendimiento contra jugadores humanos ni en otros escenarios o personajes.
- Sin licencia declarada: la licencia figura como "no disponible", por lo que no se puede asumir permiso de uso comercial ni redistribución sin consultar al autor.
- Código personalizado: el modelo requiere `trust_remote_code=True`; el propio autor recomienda revisar el código antes de habilitarlo.
- Dependencias opcionales específicas: la aceleración en GPU depende de Flash Linear Attention, causal-conv1d y Flash Attention 4, con posibles problemas de compatibilidad de versiones.
- Riesgo de alucinación en el sentido de acciones erróneas: al ser una política estocástica entrenada con PPO, puede tomar decisiones subóptimas o incoherentes, especialmente fuera de la distribución de entrenamiento o con temperatura alta.
- Evaluación con muestra limitada: la barrida de dificultad usa solo diez episodios por condición, con incertidumbre de muestreo sustancial; las tasas por nivel deben interpretarse con cautela.
- Sin información de sesgos ni de composición de datos: no se publican detalles del conjunto de demostraciones ni del entrenamiento, lo que dificulta auditar sesgos o comportamientos indeseados.
- Paquete incompleto para reproducir el entrenamiento: el código de entrenamiento, la ROM, el crítico, el estado del optimizador y los datos de demostración no se publican; solo se distribuyen pesos, configuración, arquitectura de inferencia y vocabulario de acciones.
- Uso legal del entorno: ejecutar el modelo requiere una ROM de Super Smash Bros. de N64 y un emulador, con las implicaciones legales que ello conlleva según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/samwenke/robo-smash64-ppo-5920
- Clip de juego de ejemplo (referenciado en la model card): `baseline-middle.gif` dentro del repositorio del modelo
