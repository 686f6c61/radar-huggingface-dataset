# Zakee47/rc-devin-visionik-policy

## Resumen

`rc-devin-visionik-policy` es un repositorio de pesos publicado por el usuario Zakee47 en Hugging Face que contiene una copia sin modificar de Qwen3-VL-8B-Instruct, el modelo vision-lenguaje de 8 mil millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud. No se trata de un modelo entrenado ni ajustado: el autor lo redistribuye tal cual (cuatro shards safetensors en bf16, configuracion, tokenizer y processor) para que sirva como planificador dentro de una politica robotica denominada "Reality Check".

La politica completa, cuyo codigo vive en un repositorio de GitHub separado, combina tres componentes: el planificador neuronal (este Qwen3-VL-8B-Instruct, invocado una vez por episodio con decodificacion greedy para convertir la instruccion y las imagenes de camara en una lista ordenada de objetivos), un modulo de percepcion basado en vision clasica (segmentacion por color y forma, triangulacion multivista, estimacion de pose) y un controlador de lazo cerrado sobre un modelo cinematico UR12e con IK amortiguada de minimos cuadrados acotada. La relevancia del artefacto es doble: por un lado demuestra un patron de uso de un VLM como planificador de alto nivel en robotica de manipulacion sin entrenamiento adicional; por otro, documenta resultados juzgados en el runner de Reality Check (16 de 24 episodios resueltos, puntuacion total 0,672 en engine-v1) sobre una sola H100.

El modelo base emplea la arquitectura Qwen3-VL con contexto largo y capacidades de razonamiento visual, si bien la model card no detalla la composicion del entrenamiento original ni los idiomas soportados. La licencia es Apache 2.0 tanto para los pesos como para el codigo de la politica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-lenguaje (Qwen3-VL); no disponible el detalle interno de capas y atencion en la informacion proporcionada |
| Parametros totales | 8 mil millones (segun el nombre del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos distribuidos en bf16; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y codigo de la politica) |
| Formato de pesos | safetensors (4 shards), mas config, tokenizer y processor |
| Tamano del repositorio | 17,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (redistribuido sin modificar) |

## Arquitectura y entrenamiento

El unico componente neuronal es Qwen3-VL-8B-Instruct, utilizado en bf16 con decodificacion greedy y sin ningun ajuste: el autor afirma explicitamente que "nothing is trained". El modelo recibe la instruccion en lenguaje natural junto con la imagen de objetivo y las imagenes de camara, y devuelve una lista ordenada de metas (que pieza va a que asiento). Si la llamada falla o no produce una salida ejecutable, se recurre a un parser de instrucciones codificado a mano, lo que actua como red de seguridad determinista.

El resto de la politica es codigo Python puro sin controlador aprendido: percepcion clasica sobre camaras RGB (segmentacion por color y forma, triangulacion multivista, estimacion de pose de piezas y asientos, filtrado temporal), un controlador de maquina de estados sobre el modelo cinematico UR12e con IK amortiguada de minimos cuadrados acotada, verificacion de agarre por propiocepcion, recuperacion por empujones y habilidades especificas por meta (bandeja, tornillo a agujero, tuerca a bolsillo hexagonal). Se anade un finalizador "placement-v2" con insercion sensible al tamano, descenso guiado por contacto, compuerta de liberacion y verificacion posterior; la ruta v2 especifica para tornillo esta desactivada segun el juicio del autor. Cada llamada a `/act` tras el plan es un calculo clasico de milisegundos.

## Capacidades

- Planificacion visual de alto nivel: interpreta instrucciones y pares de imagenes (objetivo y camaras) para producir una secuencia ordenada de metas de manipulacion.
- Razonamiento imagen-texto: pipeline `image-text-to-text` del modelo base Qwen3-VL-8B-Instruct.
- Generacion de texto y respuesta a instrucciones en lenguaje natural (heredadas del modelo base, no evaluadas en la model card).
- Integracion como planificador en un bucle robotico: invocacion unica por episodio con latencia de 3,3 a 4,8 s.
- Tolerancia a fallos del planificador mediante parser de respaldo determinista.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes multi-paso, audio ni thinking mode especificas de esta politica.

## Casos de uso

- Planificacion de ensamblaje robotico por instruccion: el modelo traduce una orden como "monta el tornillo en el soporte" en una lista de metas que el controlador IK ejecuta; encaja porque el VLM solo se invoca una vez por episodio y el coste computacional queda acotado.
- Benchmarking de politicas en Reality Check: sirve como referencia reproducible (semillas deterministas, commit 8651b1b, imagen `rc-engine`) para comparar planificadores neuronales frente a heuristicas.
- Investigacion en neurosimbolico: demuestra el patron de usar un VLM como capa de decision y vision clasica como capa de control, util para estudiar donde aporta valor el aprendizaje y donde no.
- Pick-and-place con verificacion de contacto: el finalizador placement-v2 con descenso guiado por contacto y verificacion posterior es adecuado para tareas de insercion de precision (tornillo-agujero, tuerca-bolsillo).
- Recuperacion de errores en manipulacion: la maquina de estados con verificacion de agarre por propiocepcion y recuperacion por empujones sirve para entornos donde los agarres fallan de forma intermitente.
- Prototipado rapido de celdas UR12e: al estar el controlador basado en un modelo cinematico explicito, se puede adaptar a otras configuraciones de brazo con cambios acotados en el codigo.
- Docencia y reproduccion de pipelines VLM+robotica: el repositorio separa pesos y codigo de forma limpia (`/weights` y `/submission`), lo que facilita montar el entorno en contenedor.

## Benchmarks y rendimiento

Resultados juzgados en el runner real de Reality Check (commit 8651b1b, engine `rc-engine:8651b1b4`, offline, 2 tareas publicas + 4 ocultas, 4 repeticiones por tarea = 24 episodios, presupuesto acumulado de 60 s de `/act`, una H100):

| Metrica | Valor |
|---|---|
| Episodios resueltos | 16 / 24 |
| Puntuacion total runner (engine-v1) | 0,672 |
| Puntos engine-v2 (rango Q=0..Q=1) | 46,4 .. 66,5 |
| Repeticion con las mismas semillas | 0,660 (v1); 46,2 .. 66,2 (v2) |
| Pico de memoria de la politica | 19,6 GiB |
| Carga del modelo | 17-19 s con page cache caliente |
| Latencia del planificador | 3,3-4,8 s por llamada |
| Latencia por paso (`/act`) | p50 aproximada de 2,5 ms; maximo de un `/act` aproximado de 6,7 s |
| Presupuesto acumulado por episodio | maximo aproximado de 30 s |

Desglose por tarea:

| Tarea | Exito | v1 media | v2 (Q=0..Q=1) | Pasos medios | Motivos de fin |
|---|---|---|---|---|---|
| bolt_and_nut_to_fixture | 3/4 | 0,762 | 54,8 .. 68,2 | 682 | done 3, step_limit 1 |
| bolt_to_tray | 4/4 | 0,972 | 70,0 .. 110,3 | 113 | done 4 |
| hidden_1 | 4/4 | 0,892 | 70,0 .. 89,8 | 431 | done 4 |
| hidden_2 | 2/4 | 0,574 | 36,8 .. 59,3 | 637 | done 2, step_limit 2 |
| hidden_3 | 3/4 | 0,762 | 53,3 .. 82,2 | 396 | done 3, step_limit 1 |
| hidden_4 | 0/4 | 0,199 | 4,3 | 1200 | step_limit 4 |
| Total | 16/24 | 0,672 | 46,4 .. 66,5 | | |

El autor advierte que, con 4 episodios por tarea y semillas deterministas, el ruido honesto del total es de aproximadamente +-0,05 y que la repeticion reutiliza las mismas semillas, por lo que no constituye evidencia independiente. No hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 16 GB; el pico de memoria medido de la politica completa es de 19,6 GiB.
- GPU recomendadas: el autor reporta ejecucion en una H100; por tamano, una A100 de 40 GB o 80 GB es suficiente.
- GPU de consumo: 16 GB en bf16 no caben en una RTX 4090 (24 GB) solo si se reserva margen para el resto de la politica; con cuantizacion a 8 bits o 4 bits seria viable, aunque no se documentan dichas cuantizaciones en el repo.
- Despliegue: el modelo se carga por ruta (`RC_WEIGHTS_DIR/qwen3_vl_8b`) mediante transformers en modo offline; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: planificador a 3,3-4,8 s por llamada, carga de 17-19 s con page cache caliente, `/act` con p50 de aproximadamente 2,5 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-devin-visionik-policy (esta ficha) | 8 mil millones | No disponible | VLM como planificador + control clasico | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen3-VL-8B-Instruct | 8 mil millones | No disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Politicas de robotica aprendidas de extremo a extremo (p. ej. VLA tipo diffusion policy) | Variable | No disponible | Control aprendido de extremo a extremo | Variable | Variable |

La comparacion con alternativas VLA de extremo a extremo no puede concretarse con cifras porque la informacion proporcionada no incluye resultados de dichos modelos en el mismo runner. El propio autor senala que la politica no entrena ningun controlador, lo que la diferencia cualitativamente de las aproximaciones puramente aprendidas.

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: es una redistribucion literal de Qwen3-VL-8B-Instruct; cualquier limitacion del modelo base aplica sin cambios.
- Dependencia fuerte del codigo externo: los pesos por si solos no ejecutan ninguna politica; requieren el repositorio de GitHub y la imagen de Reality Check.
- Rendimiento limitado y variable: 8 de 24 episodios fallaron, todos por agotar el limite de 1200 pasos; la tarea hidden_4 no se resolvio en ninguna repeticion (0/4).
- Evidencia estadistica debil: 4 episodios por tarea, ruido de +-0,05 y repeticion con las mismas semillas, sin validacion independiente.
- Especifico de un entorno: el controlador esta ligado al modelo cinematico UR12e y a las habilidades definidas (bandeja, tornillo, tuerca); trasladarlo a otro robot exige adaptar el codigo.
- El planificador puede fallar o devolver salidas no ejecutables; en ese caso se usa un parser heuristico, lo que reduce el valor anadido del VLM en esos episodios.
- Riesgo de alusiones incorrectas en la planificacion visual: no se documentan evaluaciones de robustez ante cambios de iluminacion, oclusiones o piezas desconocidas.
- Sin datos publicados sobre sesgos, idiomas o comportamiento fuera del dominio de manipulacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Zakee47/rc-devin-visionik-policy
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Codigo de la politica (GitHub): https://github.com/w3joe/rc-qwen-visionik-policy
