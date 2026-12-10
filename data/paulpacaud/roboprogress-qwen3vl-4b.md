# paulpacaud/RoboProgress-Qwen3VL-4B

## Resumen

RoboProgress-Qwen3VL-4B es un modelo de recompensa basado en la estimacion densa del progreso de tareas de manipulacion robotica. Lo desarrolla Paul Pacaud y colaboradores (equipo WILLOW, Inria/ENS) y se presenta en el articulo "RoboProgress: Dense Reward Prediction with Spatio-Temporal Reasoning". Se trata de un fine-tune completo en bf16 sobre Qwen3-VL-4B-Instruct, con 4.451 millones de parametros y cabezas de salida personalizadas para predecir progreso, exito, subtarea y caja del objeto manipulado.

El modelo resuelve un problema clasico en aprendizaje por refuerzo robotico: la escasez de senales de recompensa densas. Dada una instruccion de tarea y una secuencia de hasta 8 fotogramas RGB de un episodio, devuelve para cada fotograma una distribucion de progreso en 10 bins sobre [0,1], una probabilidad de exito, la primitiva de manipulacion actual y la caja del objeto. El progreso puede subir y bajar dentro de un mismo episodio, lo que permite usarlo como recompensa densa, para ordenar rollouts de politicas y para detectar fallos.

Es relevante ahora porque combina un backbone vision-language moderno (Qwen3-VL) con razonamiento espacio-temporal aplicado a robotica, y porque reporta resultados out-of-domain solidos tanto en estimacion de progreso (τa de 0,75-0,83) como en deteccion zero-shot de fallos (balanced accuracy de 0,89-0,95). Su licencia Apache 2.0 y su base igualmente permisiva facilitan su adopcion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL) con cabezas de salida personalizadas (progreso, exito, subtarea, caja de objeto) y tokens especiales anadidos |
| Parametros totales | 4.451.450.767 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada se limita a 8 fotogramas RGB) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye y entrena en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-language, y se somete a un fine-tune completo en bf16. Sobre esa arquitectura se anaden cabezas de salida especificas y tokens especiales, de modo que el modelo no puede cargarse solo con `transformers`; requiere el codigo del repositorio oficial (`roboprogress`). La inferencia se realiza en un unico forward pass sobre hasta 8 fotogramas espaciados uniformemente por el episodio, de unos 240 px de alto, junto con la instruccion de la tarea.

Los datos de entrenamiento combinan episodios reales de robot (exitosos, suboptimos y fallidos) con episodios simulados con fallos inyectados generados en 14 simuladores roboticos. Las etiquetas incluyen curvas de progreso, etiquetas de exito, primitivas de subtarea y cajas de objeto. Una innovacion destacable es el uso de la caja del objeto para releer una vista ampliada de ese objeto antes de predecir el progreso, lo que aporta razonamiento espacial de grano fino. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Estimacion densa de progreso de tarea: distribucion sobre 10 bins en [0,1] para cada fotograma leido.
- Prediccion de probabilidad de exito por fotograma.
- Clasificacion de la primitiva de manipulacion actual (grasp, place, etc.).
- Localizacion del objeto manipulado mediante caja delimitadora, usada internamente para releer una vista ampliada.
- Razonamiento espacio-temporal sobre secuencias de video corto (hasta 8 fotogramas).
- Deteccion de fallos zero-shot a partir de caidas de progreso o ausencia de exito al final del episodio.
- Uso como recompensa densa para aprendizaje por refuerzo y para ordenar rollouts de politicas.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible (no es una capacidad documentada del modelo).
- Modo thinking: no disponible.

## Casos de uso

- Recompensa densa en RL robotico: el modelo proporciona una senal de progreso por fotograma que puede alimentar algoritmos de aprendizaje por refuerzo, sustituyendo recompensas manuales escasas por una estimacion continua y automatica.
- Ordenacion de rollouts de politicas: dado un conjunto de ejecuciones de una politica, el progreso predicho en el ultimo fotograma permite clasificarlas de mejor a peor (exitosas > suboptimas > fallidas) para seleccion o filtrado.
- Deteccion automatica de fallos en produccion: con balanced accuracy de 0,89 en RoboFAC (split real) y 0,95 en ViFailBack, el modelo puede monitorizar ejecuciones reales y disparar alertas o reintentos cuando el progreso cae o no se alcanza el exito.
- Evaluacion de politicas en simulacion: al funcionar out-of-domain (τa de 0,83 en RoboProgBench-OOD), permite puntuar episodios generados en simuladores distintos de los de entrenamiento sin anotaciones manuales.
- Anotacion semiautomatica de datos roboticos: las predicciones de progreso, subtarea y caja de objeto pueden usarse como preetiquetas para curar datasets de manipulacion, reduciendo el coste de anotacion humana.
- Supervision de tareas de manipulacion en tiempo real: con un unico forward pass sobre 8 fotogramas, puede integrarse en un bucle de control para verificar si el robot avanza hacia el objetivo o se ha atascado.
- Investigacion en razonamiento espacio-temporal: sirve como banco de pruebas para estudiar como un VLM razona sobre progreso y fallos en video, gracias a sus cabezas interpretables.

## Benchmarks y rendimiento

Estimacion de progreso out-of-domain:

| Benchmark | #trajs | τa ↑ | VOC ↑ | VOC* ↑ | PTA ↑ |
|---|---|---|---|---|---|
| RBM-EVAL-OOD | 571 | 0,75 | 0,96 | – | – |
| ManiRewardBench | 653 | 0,78 | 0,96 | – | – |
| RoboProgBench-OOD | 1.094 | 0,83 | – | 0,58 | 0,79 |

Deteccion de fallos zero-shot:

| Benchmark | #trajs | Balanced accuracy ↑ | F1 ↑ |
|---|---|---|---|
| RoboFAC (real-world split) | 1.204 | 0,89 | 0,90 |
| ViFailBack | 5.202 | 0,95 | 0,95 |

Metricas: τa es la correlacion de rango de Kendall entre el progreso predicho en el ultimo fotograma y la calidad de la trayectoria; VOC es la correlacion de Pearson entre progreso predicho y tiempo; VOC* se calcula por separado en segmentos de aumento y disminucion de progreso; PTA es la precision de transicion de progreso (signo correcto del cambio entre fotogramas consecutivos). Los resultados de esta ficha corresponden a una de las tres semillas de entrenamiento del articulo y pueden diferir ligeramente de las cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4.451 millones de parametros ocupan aproximadamente 8,9 GB de pesos, por lo que se necesitan en torno a 12-16 GB de VRAM considerando activaciones y el procesamiento de 8 fotogramas.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16.
- GPU de consumo: cabe en tarjetas con 16 GB o mas (RTX 4080, RTX 4070 Ti Super, RTX 4090). En GPUs de 12 GB podria requerir cuantizacion, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: el modelo no puede cargarse solo con `transformers`; requiere el paquete `roboprogress` del repositorio oficial. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboProgress-Qwen3VL-4B | 4.451 M | 8 fotogramas | Recompensa de progreso robotico | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4.000 M | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Otros reward models de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (reward models de progreso robotico) con especificaciones detalladas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo tiene cabezas de salida y tokens especiales anadidos, por lo que no es compatible con `transformers` estandar; es imprescindible usar el codigo del repositorio oficial.
- La entrada se limita a 8 fotogramas RGB de aproximadamente 240 px de alto; resoluciones o secuencias distintas pueden degradar el rendimiento.
- No se documentan los idiomas soportados; la instruccion de tarea se procesa en el idioma del backbone, pero el rendimiento multilingue no esta validado.
- Riesgo de alucinacion en la estimacion de progreso, especialmente en tareas o dominios alejados de los datos de entrenamiento (episodios reales y 14 simuladores).
- Los resultados de esta ficha corresponden a una sola semilla; el articulo reporta media ± desviacion estandar sobre 3 semillas, con variaciones ligeras.
- VOC* en RoboProgBench-OOD es solo 0,58, lo que indica margen de mejora en el seguimiento de la direccion del progreso, especialmente en segmentos de perdida de progreso durante fallos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tambien es Apache 2.0; conviene revisar los terminos del backbone.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia de alto rendimiento, lo que limita el despliegue a gran escala.
- Uso previsto como modelo de recompensa y evaluacion; no es un modelo de proposito general ni un sustituto de un VLM conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulpacaud/RoboProgress-Qwen3VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Articulo (paper): https://huggingface.co/papers/2612.10013
- Pagina del proyecto: https://www.di.ens.fr/willow/research/roboprogress/
- Codigo: https://github.com/paulpacaud/roboprogress
