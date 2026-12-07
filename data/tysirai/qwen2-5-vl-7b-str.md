# tysirai/Qwen2.5-VL-7B-STR

## Resumen

Qwen2.5-VL-7B-STR es un ajuste fino del modelo vision-lenguaje Qwen2.5-VL-7B, publicado por el usuario tysirai en Hugging Face, especializado en reconocimiento de texto en escena (scene text recognition, STR). El modelo base Qwen2.5-VL-7B fue desarrollado por el equipo Qwen de Alibaba, y esta variante concreta adapta sus capacidades de percepcion visual para la transcripcion de texto presente en imagenes naturales, una tarea con aplicaciones directas en digitalizacion documental, lectura de matriculas, carteles y senaletica.

La ficha del autor indica que se trata de un modelo alojado (kind: hosted) con version v2, licencia Apache-2.0 tanto para codigo como para pesos, aunque los datos de entrenamiento se declaran como no divulgados (undisclosed). El repositorio es de tamano practicamente nulo (0.0 GB), lo que sugiere que los pesos podrian no estar alojados directamente en el repositorio o que se distribuyen mediante un mecanismo externo gestionado por la libreria propia del autor (tysirai). El modelo se publico a finales de 2026 y cuenta con un numero muy reducido de descargas (67) y ningun like.

La relevancia de esta ficha radica en que documenta un modelo de nicho orientado a una tarea concreta (STR) sobre una arquitectura conocida, con un conjunto amplio de resultados declarados sobre los benchmarks clasicos de reconocimiento de texto en escena (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L). Estos resultados, no obstante, estan declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (basada en Qwen2.5-VL-7B); detalles especificos del ajuste no disponibles |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B); confirmacion del ajuste no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | Safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino de Qwen2.5-VL-7B, un modelo vision-lenguaje de la familia Qwen2.5 que combina un codificador visual con un decodificador de lenguaje basado en transformer. La model card no detalla la arquitectura interna del ajuste ni si se han modificado componentes del modelo base; tampoco especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico. El unico dato relevante sobre el entrenamiento es que la naturaleza de los datos se declara como no divulgada.

La innovacion principal declarada es la especializacion en reconocimiento de texto en escena, evaluada sobre un conjunto amplio de benchmarks estandar de la tarea. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El identificador arxiv:2502.13923 asociado al repositorio apunta al articulo tecnico de Qwen2.5-VL, que describe el modelo base, no necesariamente el proceso de ajuste de esta variante.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de palabras y lineas de texto presentes en imagenes naturales, incluyendo escenas callejeras, carteles y documentos fotografiados.
- Generacion de texto a partir de imagen (image-to-text): tarea principal declarada en el model-index.
- Procesamiento de texto curvo, multi-orientado y artistico, segun los subconjuntos de Union14M-L evaluados.
- Manejo de texto en condiciones de baja resolucion o zoom (evaluado en TextZoom).
- Reconocimiento de digitos y texto numerico en escenas (evaluado en SVHN).
- Capacidades generales del modelo base Qwen2.5-VL-7B (razonamiento visual, descripcion de imagenes, comprension de documentos) presumiblemente conservadas, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Digitalizacion de documentos fotografiados: el modelo puede transcribir texto impreso capturado con camara movil en condiciones no ideales, apoyandose en los resultados declarados sobre TextZoom (87,33 % de word accuracy) para escenarios de distinta resolucion.
- Lectura de senaletica y carteles urbanos: adecuado para extraer texto de imagenes de calle, como indican los resultados en SVT (93,51 %) e IC03 (93,33 %), util en sistemas de navegacion asistida o inventariado de mobiliario urbano.
- Reconocimiento de matriculas y texto numerico en escenas: aunque el rendimiento en SVHN es bajo (43,4 %), puede emplearse como componente de un pipeline mas amplio con post-procesado especifico para dominios numericos.
- Accesibilidad: transcripcion de texto presente en el entorno para personas con discapacidad visual, convirtiendo carteles, menus o etiquetas en texto legible por sintesis de voz.
- Automatizacion de inventario retail: lectura de etiquetas de precios y productos en estanterias a partir de fotografias, aprovechando la robustez declarada en texto multi-orientado (81,23 % en el subconjunto multi-oriented de Union14M-L).
- Procesamiento de documentos historicos o artisticos: el rendimiento en el subconjunto artistic de Union14M-L (73,44 %) permite abordar tipografias decorativas o manuscritas estilizadas con supervision adicional.
- Extraccion de texto en imagenes de redes sociales o contenido generado por usuarios: el resultado en COCO-Text-V2 (64,48 %) sugiere un uso viable en entornos controlados con verificacion posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Las metricas son word accuracy y 1 - NED (normalized edit distance invertida).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 95,30 | 97,77 |
| SVT | test | 93,51 | 97,92 |
| IC03 | test | 93,33 | 94,94 |
| IC13 | test | 92,97 | 95,47 |
| IC15 | test | 85,70 | 94,18 |
| SVTP | test | 91,94 | 96,40 |
| CUTE80 | test | 94,44 | 97,01 |
| SVHN | test | 43,40 | 45,47 |
| COCO-Text-V2 | valid | 64,48 | 77,48 |
| TextZoom | test | 87,33 | 91,82 |
| Union14M-L (curve) | benchmark_curve | 85,90 | 95,27 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 81,23 | 91,69 |
| Union14M-L (artistic) | benchmark_artistic | 73,44 | 90,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 7B en precision completa (fp16) se requieren aproximadamente 14-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 4-6 GB, aunque estos valores no estan confirmados para este ajuste concreto.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar compatibilidad con GPUs de 24 GB o mas (RTX 3090, RTX 4090, A10G, L4) en fp16, y con GPUs de 8-12 GB en cuantizacion, pero no se ha verificado.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no disponible. El repositorio declara una libreria propia (tysirai) y la naturaleza de modelo alojado (hosted), por lo que el mecanismo de inferencia podria diferir del de un repositorio convencional de transformers. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos verificados en la informacion proporcionada. Como referencia contextual, el modelo base Qwen2.5-VL-7B es un VLM de 7B parametros con licencia Apache-2.0, comparable en categoria a otros VLM abiertos de tamano similar (por ejemplo, variantes de la familia LLaVA o InternVL), pero no se han aportado resultados de estos modelos sobre los benchmarks STR listados, por lo que no es posible establecer una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-VL-7B-STR | 7B | No disponible | Apache-2.0 | Hugging Face (hosted) |
| Qwen2.5-VL-7B (base) | 7B | No disponible | Apache-2.0 | Hugging Face |
| Alternativas STR especializadas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Resultados no verificados: todas las metricas del model-index estan marcadas como verified: false y proceden del propio autor; no han pasado una evaluacion independiente.
- Repositorio practicamente vacio: el tamano del repo es de 0.0 GB, por lo que no esta claro que los pesos esten disponibles para descarga directa; el modelo se declara como hosted y depende de la libreria tysirai.
- Datos de entrenamiento no divulgados: impide evaluar sesgos, calidad del corpus y posibles problemas de licencia en los datos de origen.
- Rendimiento bajo en SVHN (43,4 % word accuracy): el modelo no es fiable para reconocimiento de digitos en escenas naturales sin post-procesado o ajuste adicional.
- Rendimiento moderado en COCO-Text-V2 (64,48 %): el texto en imagenes no controladas y de baja calidad sigue siendo un punto debil.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingueismo del modelo base o si esta sesgado hacia el ingles, dado que los benchmarks empleados son mayoritariamente en ingles.
- Riesgo de alucinacion: como todo VLM generativo, puede producir transcripciones plausibles pero incorrectas en imagenes borrosas o con texto parcialmente ocluido.
- Licencia Apache-2.0 permisiva para uso comercial, pero la procedencia de los datos de entrenamiento no divulgada introduce incertidumbre legal en despliegues productivos.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido; no debe asumirse que conserva todas las capacidades del modelo base.
- Fecha de publicacion y ecosistema: el modelo tiene muy poca traccion (67 descargas, 0 likes) y no hay comunidad ni soporte documentado, lo que aumenta el riesgo en produccion.
- No se debe escribir literalmente etiquetas de razonamiento en prompts si el modelo base las emplea; la model card no las menciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-STR
- Resultados del leaderboard STR (dataset): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia del modelo base (Qwen2.5-VL): https://arxiv.org/abs/2502.13923
- Repositorio del modelo base Qwen2.5-VL: no disponible en la informacion proporcionada
- Demo o espacio de inferencia: no disponible en la informacion proporcionada
