# yzzhao/latentRSI-alfworld-v5-checkpoints

## Resumen

latentRSI (también denominado LaMemRSI) es un artefacto de investigación publicado por el usuario yzzhao que contiene los pesos entrenados del estudio de "command-boundary v5" sobre el entorno ALFWorld. No se trata de un modelo de lenguaje autónomo, sino de un conjunto de interfaces entrenables (writer, merger y reader links, con 12,7 millones de parámetros) que se acoplan a un host congelado Qwen/Qwen3-8B en revisión `b968826d9c46dd6066d109eabc6255188de91218`, en BF16 y con plantilla de chat sin modo de razonamiento. El repositorio, de 1,2 GB, agrupa varios checkpoints correspondientes a distintos arneses (Minimal Act, Act y ReAct) y a distintas políticas de reinicio del banco de memoria latente.

El problema que aborda es la memoria de largo plazo en agentes LLM que operan sobre tareas secuenciales de manipulación de objetos y navegación (ALFWorld). En lugar de inyectar el historial completo en el contexto, el sistema mantiene un banco latente de bloques recientes y archivados que se fusionan y se leen mediante enlaces entrenados, y el host Qwen3-8B permanece congelado durante todo el entrenamiento. La relevancia actual reside en que el informe asociado reporta una mejora sustancial de la tasa de éxito frente a no usar memoria y frente a un prefijo estático entrenado, con un coste de entrenamiento acotado (una H100 por ejecución, entre 5 y 14 horas).

La licencia es MIT y el material está pensado para reproducir los resultados del informe, no para uso directo como modelo conversacional. Cualquier evaluación práctica requiere el código del repositorio latent-RSI y los manifiestos de tareas y datos alojados en el dataset complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Host transformer congelado (Qwen3-8B) más interfaz latente entrenable de enlaces writer/merger/reader; banco de memoria de 8 bloques recientes y 24 archivados con fusión |
| Parametros totales | 12,7 M en la interfaz entrenable; el host Qwen3-8B no se entrena ni se redistribuye aquí |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el prefijo latente ocupa 16 posiciones; la ventana del host no se especifica en la información) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en BF16 para el host y en `state.pt`/`prefix.pt` para la interfaz) |
| Idiomas soportados | No disponible (el entorno ALFWorld es en inglés; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | `state.pt` y `prefix.pt` (PyTorch), más JSON de configuración, selección y resultados; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina un host Qwen3-8B completamente congelado con una interfaz latente de 12,7 M de parámetros compuesta por enlaces writer, merger y reader. La memoria se organiza en un banco con 8 bloques recientes y 24 archivados, con anchura de memoria 512, 16 slots y un prefijo de 16 posiciones con escala 0,1. Los gradientes fluyen a través del host congelado hasta las entradas latentes, de modo que la interfaz aprende a escribir y leer representaciones que el host interpreta como contexto, sin modificar los pesos del modelo base.

El entrenamiento es clonación de comportamiento sobre 3.172 trayectorias expertas exitosas del split oficial `train` de ALFWorld, cubriendo las seis familias de tareas, con una partición de desarrollo a nivel de grupo del 10 % (367 trayectorias) reservada para validación. El objetivo es entropía cruzada media por token sobre los tokens de comando y de fin de secuencia (EOS). Se usa AdamW con tasa de aprendizaje 1e-4, weight decay 0, recorte de gradiente 1,0, 32 episodios por lote de optimizador y 3 épocas, seleccionando el paso 299 (último lote completo) sin utilizar métricas de desarrollo. Cada ejecución usó una GPU H100 de 80 GB y semilla 0. Los tiempos de pared por variante van de 5,20 h (prefijo estático Minimal Act) a 14,43 h (ReAct con reinicio cada episodio).

## Capacidades

- Control de agente sobre ALFWorld: genera comandos de acción para tareas de manipulación de objetos, navegación entre habitaciones y localización de recipientes, en las seis familias de tareas del entorno.
- Memoria latente de episodios: mantiene y fusiona bloques de memoria recientes y archivados, lo que permite reutilizar información entre episodios de un mismo flujo ordenado.
- Adaptación por arnés: se distribuyen variantes para tres arneses de agente (Minimal Act, Act y ReAct) y para distintas frecuencias de reinicio del banco (1, 4 y 16 episodios).
- Prefijo estático entrenado: variantes sin banco de memoria que inyectan un prefijo aprendido de 16 posiciones como línea base.
- No soporta tool calling, function calling, visión, audio ni modo de razonamiento explícito; el host se usa con plantilla de chat sin modo thinking.
- Capacidades multilingües: no declaradas; el entrenamiento y la evaluación son en inglés dentro de ALFWorld.

## Casos de uso

- Reproducción de resultados de investigación: cargar los checkpoints con el código de latent-RSI y ejecutar las órdenes documentadas en `doc/course_reproduction.md` para verificar las tasas de éxito del informe sobre `valid_seen` y `valid_unseen`.
- Estudio de memoria en agentes: comparar las variantes `legacy-r16`, `react-r4`, `legacy-r1`, `legacy-r4`, `act-r1`, `act-r4`, `act-r16` y `react-r1` para analizar el efecto del horizonte de reinicio del banco sobre el rendimiento.
- Análisis de transferencia entre arneses: usar los pares Minimal Act / Act / ReAct para medir cuánto del beneficio de la memoria latente se conserva al cambiar el bucle de control del agente.
- Línea base de prefijo estático: emplear `static-prefix/legacy` y `static-prefix/react` como referencia entrenada frente a la cual aislar la contribución del banco latente.
- Ablación de contenido de memoria: el informe menciona una ablación de contenido nulo; los checkpoints permiten replicar ese experimento para comprobar si la ganancia depende del contenido almacenado.
- Docencia y cursos sobre agentes LLM: el material incluye manifiestos, recibos de ejecución y configuraciones efectivas, lo que facilita montar prácticas guiadas sobre entrenamiento de interfaces con host congelado.
- Investigación sobre eficiencia de entrenamiento: los tiempos de pared por variante y la configuración (una H100, 3 épocas, paso 299) sirven para estudiar el coste de distintas políticas de memoria.

## Benchmarks y rendimiento

Tasas de éxito en porcentaje, media ± desviación típica muestral sobre tres semillas de evaluación, con pesos y orden de tareas fijos. Conjuntos: `valid_seen` (140 tareas) y `valid_unseen` (134 tareas), cada uno como flujo ordenado que parte de memoria vacía.

| Condición | Arnés | Seen | Unseen | Pooled |
|---|---|---|---|---|
| Sin memoria | ReAct | 43,8 ± 3,7 | 55,0 ± 2,8 | 49,3 ± 1,9 |
| Prefijo estático (`static-prefix/legacy`) | Minimal Act | 63,3 ± 1,5 | 58,5 ± 2,2 | 60,9 ± 1,5 |
| Prefijo estático (`static-prefix/react`) | ReAct | 61,9 ± 1,1 | 67,4 ± 1,1 | 64,6 ± 0,7 |
| Biblioteca latente (`interface/legacy-r16`) | Minimal Act | 74,8 ± 3,2 | 75,6 ± 1,9 | 75,2 ± 1,6 |
| Biblioteca latente (`interface/react-r4`) | ReAct | 65,2 ± 2,5 | 66,2 ± 2,2 | 65,7 ± 1,6 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para el host: Qwen3-8B en BF16 requiere aproximadamente 16 GB solo para pesos, más memoria para el contexto y el estado del agente; en la información no se detalla el consumo medido.
- VRAM para la interfaz: los 12,7 M de parámetros de la interfaz son despreciables frente al host (decenas de MB en FP32).
- GPU de entrenamiento documentadas: una H100 de 80 GB por ejecución, con tiempos de pared de 5,20 a 14,43 horas según variante.
- GPU de inferencia recomendadas: no especificadas en la información; por tamaño del host, una GPU de 24 GB o más (RTX 4090, L40S, A100) sería el mínimo razonable en BF16, y menos si se cuantiza el host, aunque la cuantización no está documentada para este material.
- Despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; el material está pensado para cargarse con el código de latent-RSI sobre el host Qwen3-8B en la revisión indicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentRSI ALFWorld v5 (este) | 12,7 M de interfaz sobre host Qwen3-8B congelado | No disponible (prefijo de 16 posiciones) | Memoria latente para agentes sobre ALFWorld | MIT | Pesos de interfaz en Hugging Face; requiere código externo |
| Prefijo estático entrenado (incluido en este repo) | 12,7 M de interfaz sobre el mismo host | No disponible | Prefijo aprendido sin banco de memoria | MIT | Incluido en el mismo repositorio |
| Agente ReAct sin memoria (línea base del informe) | Depende del host elegido | No disponible | Bucle ReAct con historial en contexto | No aplica | No es un artefacto distribuido aquí |

No se dispone de datos de otros proyectos comparables de memoria latente para agentes en la información proporcionada; la comparativa se limita a las líneas base del propio informe.

## Limitaciones y advertencias

- No es un modelo independiente: sin el código de latent-RSI y el host Qwen3-8B en la revisión exacta, los checkpoints no son utilizables.
- Un solo seed de entrenamiento y un solo orden de tareas, lo que limita la generalización estadística de las conclusiones.
- Las filas de biblioteca latente se eligieron después de observar los resultados de desarrollo, lo que introduce riesgo de sesgo de selección.
- La ablación de contenido nulo sugiere que la ganancia sobre el prefijo estático no depende del contenido almacenado en memoria, lo que cuestiona la interpretación del mecanismo.
- El split `valid_unseen` varía habitaciones y colocaciones de objetos dentro de ALFWorld, pero no es una prueba entre dominios distintos.
- Riesgo de alucinación y sesgos: no evaluados en la información; el modelo está entrenado para emitir comandos en un entorno cerrado, no para diálogo abierto.
- Idiomas: no se declaran capacidades multilingües; el uso está restringido al inglés de ALFWorld.
- Licencia MIT permite uso comercial del artefacto, pero el host Qwen3-8B tiene su propia licencia, que debe verificarse por separado antes de cualquier despliegue en producción.
- Los pesos se distribuyen como `state.pt` y `prefix.pt`, no como safetensors ni GGUF, lo que impide su carga directa en herramientas de inferencia estándar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yzzhao/latentRSI-alfworld-v5-checkpoints
- Dataset complementario con manifiestos, datos expertos y recibos: https://huggingface.co/datasets/yzzhao/latentRSI-alfworld-v5-data
- Código y reproducción: https://github.com/zhyzmath/latent-RSI
- Documento de reproducción del curso: `doc/course_reproduction.md` dentro del repositorio anterior
