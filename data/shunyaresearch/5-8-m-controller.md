# shunyaresearch/5.8-M-controller

## Resumen

El 5.8-M-controller es el componente entrenado de un agente robotico de manipulacion presentado en el articulo *Frozen Eyes, Cheap Hands: A Small Controller on Frozen Video and Language Models* (Ramesha Gowda, 2026). El agente combina tres piezas: un codificador visual congelado (V-JEPA 2 ViT-L), un modelo de lenguaje congelado (Qwen3-8B) que procesa la instruccion una sola vez, y un controlador pequeno y entrenable de 5.779.975 parametros que traduce representaciones visuales y linguisticas en acciones de efector final. Solo este ultimo componente se distribuye en el repositorio; los dos modelos congelados deben descargarse por separado.

La propuesta es deliberadamente economica: en lugar de entrenar un modelo vision-lenguaje-accion de gran escala, el trabajo congela los modelos preentrenados y entrena unicamente un transformador con modulacion FiLM que mapea los tokens de escena y un codigo linguistico de 64 numeros a secuencias de 10 acciones de 7 dimensiones (6 deltas del efector final mas la pinza). El modelo se evalua en las suites LIBERO-Goal y LIBERO-10 (Long) y en LIBERO-Plus, con enfasis en robustez ante cambios de apariencia.

Es relevante para quien investiga en robotica de bajo coste computacional y reutilizacion de modelos fundacionales congelados, porque demuestra que un controlador de menos de 6 millones de parametros puede alcanzar resultados competitivos en benchmarks de manipulacion cuando se apoya en representaciones visuales y linguisticas de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulacion FiLM sobre tokens visuales y codigo linguistico |
| Parametros totales | 5.779.975 (solo el controlador C) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: 128 tokens de escena y un codigo de 64 numeros) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa instrucciones via Qwen3-8B, sin lista publicada) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`) y arrays NumPy (`.npz`) para preprocesado |

## Arquitectura y entrenamiento

El agente se descompone en V (V-JEPA 2 ViT-L, `facebook/vjepa2-vitl-fpc64-256`, congelado), T (Qwen3-8B, congelado, que lee la instruccion una sola vez) y C (el controlador entrenable). V recibe dos imagenes de 256x256 por camara (el fotograma de dos pasos atras y el actual) desde las dos camaras de LIBERO, y sus tokens se promedian a una rejilla de 8x8 por camara, resultando en 128 tokens de 1024 dimensiones que se reducen a 256 numeros por token mediante PCA. T recibe el prompt `Robot task: <instruction>. The robot should` y el codigo linguistico es el estado oculto del ultimo token tras la capa L-3, proyectado de 4096 a 64 numeros mediante otra PCA. C es un transformador FiLM que mapea esos tokens y el codigo a 10 acciones de 7 dimensiones.

El entrenamiento se realiza conjuntamente sobre LIBERO-Goal y LIBERO-10 (Long), 20 tareas en total, con tres semillas por configuracion. El checkpoint final incorpora aumento de imagen, re-renderizado y parafrasis de instrucciones; existe tambien una variante base entrenada solo con las demostraciones originales y una variante que sustituye el codigo de Qwen por una etiqueta one-hot de tarea rellenada con ceros hasta 64. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica: produce secuencias de 10 acciones de 7 dimensiones (6 deltas del efector final mas la pinza) a partir de observaciones visuales e instruccion textual.
- Percepcion visual basada en V-JEPA 2: utiliza dos fotogramas por camara y dos camaras para capturar informacion temporal y espacial.
- Comprension de instrucciones en lenguaje natural mediante Qwen3-8B, codificadas en un vector de 64 numeros.
- Robustez ante cambios de apariencia (iluminacion, texturas, re-renderizado) gracias al aumento de datos y las parafrasis.
- No soporta tool calling ni function calling.
- No es un modelo de agentes multi-paso en el sentido de planificacion simbolica; ejecuta tareas de manipulacion de horizonte corto.
- Capacidades multilingues: no disponibles como tales; dependen del modelo Qwen3-8B subyacente y de las instrucciones de entrenamiento (20 tareas en LIBERO).
- No dispone de modo de razonamiento explicito (thinking mode), vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el controlador permite reproducir los experimentos de LIBERO-Goal y LIBERO-10 con un coste de entrenamiento minimo, ya que solo se entrena C y los modelos V y T se congelan.
- Evaluacion de robustez ante cambios visuales: util para estudiar como un controlador pequeno generaliza ante variaciones de apariencia (iluminacion, texturas) manteniendo fijos los codificadores.
- Prototipado rapido de politicas vision-lenguaje-accion: al requerir solo 5,8 M de parametros entrenables, sirve como banco de pruebas para tecnicas de aumento de datos, parafrasis y proyeccion de representaciones.
- Benchmarking de representaciones congeladas: permite comparar el uso de V-JEPA 2 y Qwen3-8B frente a otras representaciones visuales o linguisticas en tareas de manipulacion.
- Estudio de alternativas de codificacion linguistica: la variante con etiqueta one-hot frente al codigo de Qwen permite analizar el valor anadido del modelo de lenguaje en el bucle.
- Docencia y divulgacion: por su tamano reducido y su licencia MIT, es adecuado para cursos y talleres sobre robotica basada en modelos fundacionales congelados.
- Despliegue en simulacion para validacion de pipelines: el bucle completo del simulador esta disponible en `agent/sim.py` del repositorio GitHub, lo que facilita integrarlo en entornos de prueba.

## Benchmarks y rendimiento

| Suite / configuracion | Goal | Long (LIBERO-10) |
|---|---|---|
| LIBERO estandar, agente final | 97,4 % | 88,6 % |
| LIBERO-Plus locked test, agente final (`pi_rb`) | 79,2 | 64,2 |
| LIBERO-Plus locked test, agente base (`pi_long_last`) | 37,6 | 23,6 |
| LIBERO-Plus locked test, variante con etiqueta one-hot (`pi_label`) | 79,7 | 60,8 |

Las cifras de LIBERO-Plus corresponden a 100 variantes muestreadas por suite y tipo de cambio, no al benchmark completo; el articulo original recoge intervalos y advertencias. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- El controlador C es de 5,8 M de parametros: en float32 ocupa aproximadamente 23 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- El coste real de inferencia proviene de los modelos congelados: V-JEPA 2 ViT-L y Qwen3-8B. Qwen3-8B en float16 requiere del orden de 16 GB de VRAM, por lo que se recomienda una GPU con al menos 24 GB (RTX 4090, A100, H100) para ejecutar ambos codificadores en memoria.
- En GPUs consumer de 8-16 GB puede ejecutarse Qwen3-8B cuantizado, aunque no se documentan cuantizaciones especificas en la informacion disponible.
- Opciones de despliegue: el repositorio proporciona `code/modeling.py` para cargar el controlador y `agent/sim.py` para el bucle de simulacion. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 5.8-M-controller (este) | 5,8 M | 128 tokens de escena + codigo de 64 | LIBERO 97,4 % (Goal) / 88,6 % (Long) | MIT | Hugging Face |
| Politicas VLA de gran escala (p. ej. familias tipo OpenVLA) | cientos de millones a miles de millones | tokens visuales y de lenguaje | no disponible en la informacion proporcionada | no disponible | no disponible |
| Controladores especificos de LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Solo simulacion: el agente no ha sido validado en un robot fisico.
- Cubre cambios de apariencia mucho mejor que cambios de geometria (disposicion de objetos, posicion inicial del robot).
- No compone pares objeto-objetivo no vistos durante el entrenamiento.
- Ante una peticion desconocida, ejecuta la tarea conocida mas cercana en lugar de rechazarla, lo que puede producir comportamientos incorrectos silenciosos.
- Los resultados de LIBERO-Plus se basan en 100 variantes muestreadas por suite y tipo de cambio, no en el benchmark completo.
- El repositorio solo contiene el controlador C; los modelos V-JEPA 2 y Qwen3-8B deben obtenerse por separado y estan sujetos a sus propias licencias.
- Licencia MIT para el controlador, lo que permite uso comercial, pero las licencias de los modelos congelados pueden imponer restricciones adicionales.
- Riesgo de alucinacion en el sentido de ejecutar acciones no solicitadas ante instrucciones fuera de distribucion.
- Idiomas soportados no documentados; las instrucciones de entrenamiento son las 20 tareas de LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/shunyaresearch/5.8-M-controller
- V-JEPA 2 ViT-L: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio GitHub con `agent/sim.py`: no disponible en la informacion proporcionada
- Articulo *Frozen Eyes, Cheap Hands: A Small Controller on Frozen Video and Language Models*: no disponible enlace directo en la informacion proporcionada
