# sKT-Ai-Labs/Speed-X-2.1

## Resumen

Speed X 2.1 es un modelo de lenguaje de tipo MoE (mezcla de expertos) desarrollado por sKT-Ai-Labs y entrenado desde cero para la toma de decisiones tipadas: dado un estado actual y un conjunto de opciones etiquetadas, selecciona la elección óptima y devuelve probabilidades calibradas sobre cada alternativa. A diferencia de un modelo generativo convencional, su interfaz de uso gira alrededor de prompts con un bloque `Options:` y de una función auxiliar que normaliza las probabilidades de las opciones candidatas.

El modelo tiene 880.507.392 parámetros en total según los metadatos del Hub, un tamaño de repositorio de 1,8 GB y se distribuye en formato safetensors con licencia Apache 2.0. Emplea una arquitectura propia (`custom-architecture`, etiqueta `speed2`) que requiere `trust_remote_code=True` para cargarse en `transformers`, y está orientado a la generación de texto con un pipeline de `text-generation`.

Su relevancia ahora es acotada pero específica: cubre el nicho de modelos pequeños de decisión con salida probabilística, útil cuando se necesita clasificar o elegir entre opciones discretas dentro de flujos conversacionales o de enrutamiento, en lugar de generar texto libre. El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que se trata de un lanzamiento reciente y de adopción todavía muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura propia (`custom-architecture`, etiqueta `speed2`) |
| Parametros totales | 880.507.392 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

La model card indica que Speed X 2.1 es un modelo MoE entrenado desde cero para decisiones tipadas. La arquitectura se distribuye como código propio del autor, de ahí que la carga en `transformers` exija `trust_remote_code=True`. El modelo expone una interfaz de generación estándar (`model.generate`) y, además, permite calcular las probabilidades normalizadas de cada opción candidata mediante un bucle sobre los identificadores de token de las etiquetas de opción, aplicando `log_softmax` sobre los logits y `softmax` sobre las puntuaciones agregadas.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF o DPO, el número de expertos ni los parámetros activos por token. Tampoco se documentan innovaciones de decodificación especulativa ni de atención lineal.

## Capacidades

- Selección de una opción óptima entre un conjunto de alternativas etiquetadas, a partir de un estado y unas instrucciones.
- Salida de probabilidades calibradas y normalizadas sobre todas las opciones candidatas, con la mejor elección como resultado.
- Generación de texto mediante la interfaz estándar de `transformers` (`model.generate`) con prompts formateados.
- Conversación estructurada con turnos `### User:` y `### Assistant:`.
- Integración con tokens o etiquetas de opción que se evalúan de forma individual, lo que permite construir un clasificador multiclase sobre el propio modelo.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito "thinking": no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje de un cliente y un conjunto de equipos candidatos (`billing`, `shipping`, `technical`), el modelo devuelve la asignación recomendada con las probabilidades normalizadas, tal como muestra el ejemplo de la model card. Es adecuado porque reduce el enrutamiento a una elección discreta con scores comparables.
- Clasificación binaria de políticas con probabilidad calibrada: el ejemplo oficial `Should we refund?` con opciones `true`/`false` sirve para decisiones de aprobación o rechazo en procesos de negocio, aprovechando la salida probabilística como umbral configurable.
- Guardrails y filtrado de contenidos: usar una decisión tipada para etiquetar si una petición debe aceptarse, revisarse o bloquearse, con la probabilidad de cada clase como señal de confianza en el pipeline.
- Enrutamiento dentro de un pipeline multi-modelo: decidir a qué modelo o herramienta derivar una consulta (por ejemplo, entre un modelo de búsqueda, uno de código o uno conversacional) antes de invocar el modelo final.
- Selección de acciones en automatización de operaciones: elegir entre acciones discretas (escalado automático, reintento, escalado a humano) a partir de una descripción de estado, usando las probabilidades para aceptar automáticamente solo las decisiones con confianza alta.
- Muestreo de evaluaciones con incertidumbre: en experimentos de clasificación o anotación asistida, utilizar las probabilidades calibradas para marcar los ejemplos de baja confianza y enviarlos a revisión humana.
- Prototipado ligero de agentes conversacionales: el modelo es pequeño (880 M parámetros, 1,8 GB) y sirve para clasificar el siguiente paso de una conversación antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los metadatos del Hub incluyen la etiqueta `eval-results`, pero la model card no presenta tablas de MMLU, HumanEval, GSM8K ni ninguna otra métrica numérica.

## Requisitos de hardware

- El repositorio ocupa 1,8 GB en safetensors, lo que corresponde aproximadamente a un modelo de 880 millones de parámetros en bfloat16.
- La model card emplea `torch_dtype="bfloat16"` y `device_map="cuda"`, por lo que está pensado para GPU.
- Con bfloat16, la inferencia necesita alrededor de 1,8 GB solo para los pesos, más memoria para activaciones y caché de contexto. Cabe con holgura en tarjetas de consumo con 8 GB o más, como RTX 3060, RTX 3070, RTX 4060 Ti, RTX 4080 o RTX 4090.
- En GPUs de datacenter, cabe en cualquier A100, H100 o similares con mucha capacidad sobrante; el modelo no requiere GPUs de gama alta.
- No se documentan formatos de cuantización ni pesos GGUF, por lo que no hay instrucciones oficiales para ejecución en CPU o en formatos de 4 bits.
- Opciones de despliegue: la única vía documentada es `transformers` con `trust_remote_code=True`. La compatibilidad con vLLM, TGI, Ollama o llama.cpp no está confirmada en la información disponible y, en el caso de los servidores de inferencia, la arquitectura personalizada es un obstáculo probable.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada: no hay benchmarks publicados ni modelos de referencia mencionados por el autor. La comparativa se limita a los datos estructurales disponibles frente a un modelo de tamaño similar; para el resto, aplicar "no disponible".

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Speed X 2.1 | 880.507.392 | no disponible | Apache 2.0 | MoE propio para decisiones tipadas, requiere `trust_remote_code` |
| Modelo comparable de 880 M | no disponible | no disponible | no disponible | no disponible |
| Modelo comparable de 1 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para decisiones tipadas; no se documenta su calidad como generador de texto libre y no se recomienda usarlo como modelo conversacional general.
- La model card no declara idiomas soportados ni evaluación multilingüe; el rendimiento en castellano o en idiomas distintos del inglés es incierto.
- No hay lista de sesgos conocidos ni evaluación de robustez publicada.
- Existe riesgo de alucinación y de sobreconfianza en las probabilidades, ya que no se ha publicado ninguna métrica de calibración objetiva (Brier, ECE, etc.), aunque el autor se refiera a las puntuaciones como "calibrated".
- La función `decide` propuesta en la model card calcula las probabilidades con relleno a la longitud máxima de etiqueta usando `torch.zeros` y no oculta el padding con una máscara explícita; conviene revisar el cálculo antes de confiar en las probabilidades en producción, en particular cuando el identificador de padding no sea 0.
- La carga exige `trust_remote_code=True`, lo que implica ejecutar código arbitrario del autor del modelo; es recomendable auditar el código antes de su despliegue.
- El modelo debe cargarse en bfloat16; no hay pesos cuantizados oficiales.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso.
- Dado que el repositorio registra 0 descargas y 1 like, se trata de un modelo reciente sin validación externa de la comunidad.
- No se documentan puertos a librerías de despliegue; la compatibilidad con servidores de inferencia estándar no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-X-2.1
- Web del autor: https://sktailabs.in
- Speed Chat: https://chat.sktailabs.in
- Documentación de Speed Decider: https://docs.sktailabs.in/docs?doc=Speed+Decider
- Colección Speed 2 Decider: https://hf.co/collections/sKT-Ai-Labs/speed-2-decider
- Licencia: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Ensemble/blob/main/LICENSE
