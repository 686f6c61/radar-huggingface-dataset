# wwqcleverghost/junimo-kart-ppo

## Resumen

Junimo Kart PPO es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la libreria Stable-Baselines3. Su tarea es jugar a Junimo Kart, el minijuego de carrito de mina que aparece en la taberna de Stardew Valley. El modelo no procesa texto ni imagenes: consume un vector de observacion de 626 dimensiones construido a partir del estado del juego y emite una accion discreta binaria (mantener o soltar el boton de salto) cada 3 fotogramas.

El autor, wwqcleverghost, publica el agente junto con el codigo del mod de SMAPI que expone el minijuego a traves de un puente TCP/JSON local. El entrenamiento acumula aproximadamente 200 millones de pasos de entorno y emplea una curriculum learning que pondera los niveles segun su tasa de finalizacion reciente. Es relevante como ejemplo practico de RL aplicado a un videojuego comercial mediante instrumentacion externa, sin acceso al codigo fuente del juego.

El repositorio ocupa 11,4 GB e incluye el modelo final, checkpoints intermedios, videos de episodios y registros de entrenamiento. La model card esta parcialmente en chino e ingles. No se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes MLP separadas para actor y critico (2 x 256 unidades tanh cada una), entrenadas con PPO |
| Parametros totales | no disponible (no se declara el recuento; estimable en el orden de 10^5 a partir de la arquitectura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de 626 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (pesos en formato .zip de Stable-Baselines3, no cuantizable como un LLM) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | .zip de Stable-Baselines3 (archivo `final/ppo_200050000_steps.zip`) |

## Arquitectura y entrenamiento

El agente es un PPO clasico de Stable-Baselines3 con actor y critico separados, cada uno con dos capas ocultas de 256 unidades y activacion tanh. La observacion de 626 dimensiones codifica altura, velocidad y estado de salto del carrito, vidas, monedas, un one-hot del nivel, 25 columnas de pista alrededor del carrito (dos ranuras por columna), los 8 obstaculos o enemigos mas cercanos, las 6 monedas o frutas mas cercanas y el estado oculto del salto (tiempo mantenido, gravedad actual y ultima accion). La accion es discreta de tamano 2 (soltar o mantener salto) con una decision cada 3 fotogramas.

Los hiperparametros son 16 entornos paralelos x 512 pasos (8192 pasos por actualizacion), minibatch de 512, 10 epocas, tasa de aprendizaje 1e-4 (3e-4 durante los primeros 5,85 millones de pasos), gamma 0,995, GAE lambda 0,95, clip 0,2 y coeficiente de entropia 0,01. La recompensa otorga +0,1 por casilla nueva, +0,1 por moneda (una fruta cuenta como 10 monedas), -5 por vida perdida, -20 adicional al game over y +10 al terminar. La curriculum mezcla todos los niveles y selecciona cada uno con peso max(0,05, (1 - tasa de finalizacion)^2) sobre sus ultimos 50 episodios. A partir de los 56,25 millones de pasos se introduce el "continue from checkpoint": tras un game over el siguiente episodio arranca en el punto de muerte con 3 vidas nuevas, de modo que las fases finales de los niveles dificiles se practican sin alterar la distribucion de los episodios que empiezan desde el principio.

## Capacidades

- Control de un unico videojuego: Junimo Kart de Stardew Valley, decision binaria de salto cada 3 fotogramas.
- Juego en los niveles brown, frost, water, dark, lava, heavenly, sunset, bonus y mushroom.
- Generalizacion parcial entre niveles gracias a la curriculum ponderada por dificultad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision ni audio.
- Requiere el mod de SMAPI y el puente TCP/JSON del repositorio de codigo para funcionar.

## Casos de uso

- Investigacion en RL aplicado a videojuegos: sirve como banco de pruebas reproducible de PPO con curriculum learning sobre un juego comercial instrumentado externamente, util para comparar variantes de recompensa o de codificacion de observaciones.
- Generacion de agentes para speedrunning asistido: el agente puede jugar niveles completos con tasas de finalizacion del 76-88 % en varios niveles, lo que permite estudiar rutas optimas y puntos de muerte frecuentes.
- Analisis de dificultad de niveles: los datos de tasa de muerte (lambda) y los videos por nivel permiten identificar secciones problematicas del minijuego para diseno o balanceo.
- Docencia de aprendizaje por refuerzo: el par observacion-accion es simple (626 dimensiones, 2 acciones), lo que lo hace adecuado para explicar PPO, GAE y curriculum learning con un caso tangible.
- Benchmark de infraestructura de entrenamiento: con 200 millones de pasos y 16 entornos paralelos, el artefacto sirve para medir throughput de CPUs y de pipelines de recoleccion de experiencias.
- Base para transferencia a otros minijuegos: la arquitectura y el esquema de recompensa pueden adaptarse a otros juegos con acciones discretas y observaciones vectoriales, reutilizando el puente TCP/JSON como plantilla.

## Benchmarks y rendimiento

Tasas de finalizacion bajo las reglas reales (3 vidas, inicio desde el principio del nivel), promediadas sobre los ultimos 6 millones de pasos de entrenamiento:

| Nivel (tema) | 56,25M pasos | ~200M pasos |
|---|---|---|
| 0 brown (cantera) | 68 % | 76 % |
| 1 frost (hielo) | 70 % | 79 % |
| 2 water (mar) | 44 % | 53 % |
| 3 dark (fantasmas) | 7 % | 29 % |
| 4 lava | 47 % | 76 % |
| 5 heavenly (slimes) | 45 % | 74 % |
| 6 sunset | 2 % | 31 % |
| 8 bonus (bonificacion) | 85 % | 88 % |
| 9 mushroom | 19 % | 48 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU con Stable-Baselines3 (`PPO.load(..., device="cpu")`).
- GPU recomendadas: no se requiere GPU para inferencia; para reentrenar, cualquier GPU con suficiente memoria para los MLP (muy baja exigencia), aunque el cuello de botella es la recoleccion de experiencias en 16 entornos paralelos.
- Cabe en cualquier equipo consumer: el modelo final pesa unos pocos MB dentro del repositorio de 11,4 GB, que incluye checkpoints y videos.
- Despliegue: Stable-Baselines3 en Python; requiere una copia legitima de Stardew Valley, SMAPI y el mod del repositorio de codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decision se toma cada 3 fotogramas del juego, por lo que el requisito temporal depende de la tasa de refresco del minijuego.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Junimo Kart PPO | PPO sobre MLP, RL de videojuego | no disponible | no aplica | Tasas de finalizacion 29-88 % por nivel | no disponible |
| Alternativas de RL para videojuegos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Especializado en un unico minijuego: no generaliza a otros juegos ni a tareas fuera de Junimo Kart.
- Dependencia externa: necesita Stardew Valley, SMAPI y el mod del repositorio; el juego no se distribuye con el modelo.
- Rendimiento desigual: niveles como dark (29 %) y sunset (31 %) siguen muy por debajo de los niveles faciles, lo que limita su uso como agente "completo".
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion; conviene contactar con el autor antes de reutilizarlo.
- Sin idiomas ni capacidades de lenguaje: no es adecuado para tareas de NLP, codigo, vision ni atencion al cliente.
- Riesgo de sobreajuste a la version del juego y del mod: cambios en el minijuego o en el puente TCP/JSON pueden invalidar el agente.
- Entrenamiento con recompensa disenada manualmente: sesgos hacia comportamientos que maximizan la recompensa (por ejemplo, recoger monedas) en detrimento de terminar el nivel.
- No se declaran sesgos eticos ni de datos, pero al ser un agente de juego el riesgo de alucinacion no aplica; el riesgo principal es el fallo silencioso en niveles no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/wwqcleverghost/junimo-kart-ppo
- Codigo (mod y entrenamiento): https://github.com/wwqcleverghost/junimo-kart-ppo
- Curvas de entrenamiento (wandb): https://forge.coreweave.com/wandb/wwqcleverghost/junimo-kart-ppo
