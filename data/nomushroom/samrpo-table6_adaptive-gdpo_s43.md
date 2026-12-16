# noMushroom/samrpo-table6_adaptive-gdpo_s43

## Resumen

samrpo-table6_adaptive-gdpo_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas orientado a razonamiento matematico). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) basado en la arquitectura Qwen2, y se ha afinado mediante GDPO con una semilla concreta (43) bajo un esquema de razonamiento adaptativo que combina una recompensa de correccion con una recompensa cuadratica de longitud, con umbrales (L_min, L_max) = (1024, 2048) tokens.

El entrenamiento consistio en una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de 4096 tokens por respuesta. El interes practico del checkpoint no es su rendimiento bruto, sino su valor como artefacto reproducible: forma parte de la tabla 6 y las figuras 2-3 de un estudio sobre politicas de razonamiento adaptativo, y permite reproducir exactamente la evaluacion con el codigo publicado por el autor.

El modelo se distribuye en float32 (safetensors) con licencia MIT, heredada del modelo base, y esta orientado a generacion de texto con enfasis en matematicas y razonamiento de multiples pasos. Su relevancia actual es la de un punto de referencia controlado para comparar metodos de RL multi-recompensa, no la de un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 (base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), libreria transformers |
| Tamano del repositorio | 30,5 GB |
| Metodo de entrenamiento | RL con GDPO, semilla 43, recompensa adaptativa (correccion + longitud cuadratica) |
| Dataset de entrenamiento | DeepScaleR-Preview (1 epoca, 149 pasos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B: un transformer denso de tipo decoder-only con atencion causal estandar de la familia Qwen2, de 7,6 mil millones de parametros. No hay mezcla de expertos, ni atencion lineal, ni componentes de estado recurrente; el checkpoint conserva integramente la topologia del modelo base y solo modifica los pesos mediante ajuste por refuerzo.

El ajuste se realizo con GDPO (una variante de optimizacion de politica con multiples recompensas) sobre DeepScaleR-Preview, un conjunto de problemas matematicos de competicion. La particularidad del experimento es la funcion de recompensa adaptativa: se premia la correccion de la respuesta y se aplica una penalizacion cuadratica sobre la longitud, con una ventana de longitud objetivo entre 1024 y 2048 tokens. El objetivo es que el modelo aprenda a razonar de forma mas extensa cuando el problema lo exige y mas breve cuando no, en lugar de fijar una longitud uniforme. El entrenamiento fue corto (149 pasos, una epoca, lr 1e-6, 4 respuestas por prompt, 256 prompts por paso) y con un limite de respuesta de 4096 tokens. No se documentan fases de SFT previas, RLHF con preferencias humanas ni DPO en este checkpoint; el ajuste es exclusivamente de RL sobre el modelo destilado.

## Capacidades

- Generacion de texto autoregresiva con razonamiento de multiples pasos, orientada a problemas matematicos.
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva) con cadenas de razonamiento de longitud variable.
- Razonamiento adaptativo por longitud: el entrenamiento con recompensa cuadratica de longitud induce respuestas mas cortas en problemas faciles y mas largas en los dificiles.
- Generacion con decodificacion greedy documentada para evaluacion (limite de 4096 tokens).
- Compatibilidad con el pipeline de text-generation de transformers y con text-generation-inference / endpoints compatibles segun los tags del Hub.
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Vision, audio u otras modalidades: no disponibles; es un modelo exclusivamente de texto.
- Modo de razonamiento extendido: el modelo base es un destilado de R1 y la model card no detalla el manejo de etiquetas think en este checkpoint.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint esta pensado para reevaluarse con el codigo del autor (`scripts/eval_math.py`) y comparar su curva de precision frente a otros checkpoints de la tabla 6, lo que permite validar implementaciones de GDPO y de recompensas adaptativas.
- Investigacion sobre control de longitud en razonamiento: sirve para estudiar como una recompensa cuadratica sobre la longitud afecta el equilibrio entre precision y coste computacional, midiendo tokens medios por respuesta frente a accuracy.
- Generacion de soluciones matematicas paso a paso en entornos educativos o de evaluacion interna: el modelo produce cadenas de razonamiento completas y su rendimiento en MATH500 (72,20 %) lo hace util como generador de soluciones de referencia en un banco de problemas de nivel escolar y preuniversitario.
- Baseline para comparativas de metodos de RL: al estar fijados semilla, dataset, hiperparametros y limite de tokens, es un punto de control reproducible para medir el efecto de cambios en la funcion de recompensa.
- Filtrado y aumentacion de datos sinteticos de matematicas: puede generar soluciones candidatas que luego se verifican con un comprobador simbolico, usando la recompensa de correccion como criterio de seleccion.
- Estudio de eficiencia en inferencia: con una media de 484 tokens por respuesta en la evaluacion externa, es adecuado para analizar el coste de latencia de politicas de razonamiento adaptativo frente a politicas de longitud fija.
- Prototipado de asistentes de resolucion de problemas en un entorno de investigacion con GPU unica, dado que el modelo cabe en una GPU de 24 GB en cuantizacion de 8 bits o inferior.

## Benchmarks y rendimiento

Evaluacion externa publicada en la model card, con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios por respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 570 |
| AMC23 | 83 | 53,01 | 547 |
| MATH500 | 500 | 72,20 | 416 |
| Minerva | 272 | 25,00 | 403 |
| Media | - | 41,72 | 484 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints de la misma familia ni frente al modelo base sin ajustar.

## Requisitos de hardware

- VRAM para inferencia en float32 (formato publicado): aproximadamente 30,5 GB solo de pesos, mas overhead de activaciones y cache KV; requiere al menos una GPU de 40 GB (A100 40GB) o repartir entre varias GPU.
- En bfloat16/float16: unos 15,2 GB de pesos, cabe en una A100 40GB, H100 o en una RTX 4090 de 24 GB con margen limitado para el contexto.
- En cuantizacion de 8 bits: unos 7,6 GB de pesos; cabe en RTX 4090, RTX 3090 y GPUs de 12-16 GB.
- En cuantizacion de 4 bits: unos 3,8-4,5 GB; cabe en GPUs consumer de 8 GB (RTX 3070, RTX 4060) con contexto moderado.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference y endpoints compatibles segun los tags del Hub; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible, aunque al ser un Qwen2 estandar son compatibles en principio.
- El script de evaluacion del autor usa por defecto 4 GPU (`--tp 4`).
- Latencia y throughput: no disponibles. Como referencia indirecta, la evaluacion externa reporta una media de 484 tokens generados por respuesta con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s43 | 7,6 B | no disponible (respuesta limitada a 4096 tokens en entrenamiento) | Media 41,72 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face, 27 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 B | no disponible en esta ficha | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor (tabla 6) | 7,6 B | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa cuantitativa frente al modelo base y frente a los demas checkpoints del estudio no esta disponible en la informacion proporcionada; la model card remite a las tablas 4 y 6 del articulo para esas comparaciones.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 27 descargas y 0 likes; no hay evidencia de validacion fuera del conjunto de evaluacion del autor.
- El ajuste fue muy corto (149 pasos, una epoca) y sobre un unico dataset matematico (DeepScaleR-Preview); es previsible un deterioro de capacidades generales fuera del dominio matematico, aunque no se documenta medicion alguna.
- Riesgo de alucinacion en razonamiento: como todo modelo de la familia R1 destilada, puede producir cadenas de razonamiento plausibles con conclusiones incorrectas; la precision media del 41,72 % implica que mas de la mitad de las respuestas evaluadas son erroneas.
- Precision baja en AIME24 (16,67 %) y Minerva (25,00 %), lo que desaconseja su uso en problemas de alta dificultad sin verificacion externa.
- Idiomas soportados no documentados; no hay garantia de comportamiento en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no documentada en la model card; el entrenamiento limita las respuestas a 4096 tokens, por lo que no hay evidencia de buen comportamiento mas alla de ese limite.
- Los pesos se publican en float32 (30,5 GB de repositorio), lo que encarece el almacenamiento y la descarga; no se ofrecen versiones cuantizadas oficiales.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el modelo no ha sido evaluado para produccion y no incluye garantias ni filtros de seguridad.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito con etiquetas think; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo del autor, no enlazado en la informacion disponible)
- Articulo, blog o demo del metodo SA-MRPO: no disponibles en la informacion proporcionada
