# Sherhom/evo-decision-vision-27b-v1

## Resumen

evo-decision-vision-27b-v1 es un adaptador LoRA de rango 32, desarrollado por Sherhom, que se aplica sobre el modelo base Qwen3.8-27B para convertir la generacion de texto libre en un clasificador visual de decisiones tipadas. En lugar de generar una respuesta token a token, el modelo lee los logits de las letras de las opciones (A, B, C...) en una unica pasada forward, devolviendo una opcion seleccionada y una probabilidad para cada alternativa. El adaptador se publica como un unico fichero PEFT `adapter_model.safetensors` en fp32 de 870 MB, sin cadena de fusiones, y mantiene congelados los pesos del modelo base, la torre de vision y el `lm_head`.

El modelo resuelve el problema de la evaluacion determinista en tareas de vision-lenguaje: dado un conjunto de una a cuatro imagenes, una pregunta y un conjunto explicito de opciones con letra, produce una decision con probabilidades calibradas sin muestreo ni calibracion de temperatura. Esta orientado a pipelines de evaluacion y a sistemas que necesitan decisiones auditables en lugar de texto generado.

Su relevancia actual radica en que propone un formato de inferencia cerrado (contrato `decision_config.json`) con un indice publico de decision (Public Decision Index 0.3 - vision) de 78,14 sobre 11 benchmarks y 12.210 filas, con todas las filas respondidas. Es un artefacto de investigacion, no un modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B con torre de vision y capas Gated DeltaNet |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base Qwen3.8-27B no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en fp32; pesos base cargados en bf16, ~54 GB) |
| Idiomas soportados | no disponible (prompt con cabecera de imagen en chino y formato `jev`) |
| Licencia | Apache-2.0 (adaptador y codigo); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`, fp32, 870 MB); repo de 0,9 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 continuado, sin cadena de fusiones, aplicado sobre Qwen3.8-27B. El modelo base combina atencion completa con capas Gated DeltaNet (recursion causal) y una torre de vision que procesa imagenes a resolucion nativa con un tope propio de 16,7 MP. En este adaptador, la torre de vision y el `lm_head` permanecen congelados; solo se entrena el adaptador. La inferencia usa una mascara de atencion por bloques (`attn_mask=block`): el bloque State es bidireccional internamente pero no ve el bloque Question, mientras que Question lee todo el State. Solo las capas de atencion completa se ven afectadas; las capas Gated DeltaNet conservan su recursion causal.

El entrenamiento emplea el formato de prompt `jev`: el State incluye las imagenes mas una cabecera de imagen en chino, y la Question incluye `问题：`, `选项：`, las opciones con letra y `答案字母：`, terminando en el inicio del asistente en modo no-thinking. La resolucion de imagen se limita a 1.638.400 pixeles (1,6 MP) por imagen, con reescalado LANCZOS si excede y paso de bytes originales si es menor. El readout se realiza en una unica pasada forward: el ultimo estado oculto en la posicion de decision se multiplica por las filas del `lm_head` correspondientes a las letras de opcion, se calcula en float32, se aplica softmax y argmax. No hay muestreo, promediado de dos ordenes ni calibracion de temperatura. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card indica que se usaron datasets publicos, varios de ellos solo para investigacion.

## Capacidades

- Clasificacion visual de opciones multiples: dada una a cuatro imagenes, una pregunta y hasta 12 opciones con letra, devuelve una opcion y una probabilidad por opcion en una sola pasada forward.
- Decision tipada determinista: sin generacion de texto, sin muestreo y sin calibracion de temperatura; el resultado es reproducible dado el mismo input.
- Procesamiento de imagenes a resolucion nativa con tope de 1,6 MP por imagen y soporte de una a cuatro imagenes por peticion.
- Soporte de opciones dentro de la imagen (`options_in_image`, por ejemplo en MMMU-Pro vision), donde el texto no lista las opciones.
- Evaluacion en benchmarks de vision-lenguaje: CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE (CORD+FUNSD), moderacion (Hateful Memes), R-Bench-M y MMMU-Pro vision.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (el modelo no genera texto).
- No soporta video.
- Capacidades multilingues: no documentadas; el prompt usa cabecera en chino y formato `jev`.

## Casos de uso

- Evaluacion automatizada de modelos de vision-lenguaje: el adaptador actua como motor de decision determinista en la suite Decision Index, respondiendo cada fila con una opcion y probabilidades, lo que permite comparar modelos con una metrica unica y reproducible.
- Moderacion de contenido visual: con el benchmark Hateful Memes como referencia (77,74% de acierto, skill 0,5548), puede clasificar memes e imagenes en categorias de moderacion con probabilidades por clase, integrable en pipelines de revision.
- Extraccion de informacion de documentos (KIE): sobre CORD y FUNSD alcanza 96,96% de acierto (skill 0,9499), por lo que es adecuado para tareas de lectura de recibos y formularios con opciones predefinidas.
- Analisis de graficos y documentos cientificos: CharXiv (84,21%) e InfographicVQA (98,36%) lo hacen util para responder preguntas de opcion multiple sobre figuras y infografias en contextos de investigacion.
- Automatizacion de tareas web y agentes visuales: Mind2Web (94,35%) permite decidir la siguiente accion entre opciones predefinidas en entornos web, como paso de decision dentro de un agente mayor.
- Razonamiento espacial y conteo visual: CV-Bench (91,07%) y RealWorldQA (81,66%) lo hacen adecuado para preguntas de conteo, posicion y relaciones espaciales en imagenes de escenas reales.
- Verificacion de correspondencia imagen-texto: Winoground (91,50%) permite decidir que texto describe mejor una imagen entre opciones, util en tareas de alineacion y filtrado de datos.

## Benchmarks y rendimiento

Public Decision Index 0.3 - vision: 78,14 (11 benchmarks, 12.210 filas, `complete: true`, `missing_rows: 0`).

| Benchmark | Filas | Precision | Azar | Skill | Peso |
|---|---:|---:|---:|---:|---:|
| CV-Bench | 2.038 | 0,9107 | 0,3938 | 0,8527 | 1,0 |
| BLINK | 961 | 0,8647 | 0,3541 | 0,7906 | 1,0 |
| RealWorldQA | 589 | 0,8166 | 0,3881 | 0,7003 | 1,0 |
| CharXiv | 532 | 0,8421 | 0,2500 | 0,7895 | 1,0 |
| InfographicVQA | 244 | 0,9836 | 0,2500 | 0,9781 | 1,0 |
| Mind2Web | 973 | 0,9435 | 0,2500 | 0,9246 | 1,0 |
| Winoground | 800 | 0,9150 | 0,5000 | 0,8300 | 1,0 |
| KIE (CORD+FUNSD) | 2.465 | 0,9696 | 0,3926 | 0,9499 | 1,0 |
| Moderacion (Hateful Memes) | 1.213 | 0,7774 | 0,5000 | 0,5548 | 1,0 |
| R-Bench-M | 665 | 0,4105 | 0,1668 | 0,2925 | 0,5 |
| MMMU-Pro vision | 1.730 | 0,4832 | 0,1281 | 0,4073 | 0,25 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos base en bf16 ocupan ~54 GB; el adaptador anade 870 MB en fp32. Una tarjeta de 24 GB no puede alojar los pesos base.
- GPU recomendadas: una GPU de 60 GB o mas (por ejemplo A100 80 GB, H100 80 GB) o varias GPU repartidas con `device_map="auto"`.
- Configuracion de referencia: cuatro A10 para la ejecucion publicada, con un proceso y una fila a la vez.
- Cabe en consumer GPU: no, salvo configuraciones multi-GPU o cuantizacion no documentada.
- Opciones de despliegue: el motor propio `inference/DecisionEngine27` con `device_map="auto"` y `max_memory_gb` para limitar el presupuesto por GPU; tambien `python -m inference --request request.json`. Requiere backend de atencion `sdpa` o `eager`; los kernels flash no son compatibles porque calculan con `causal=True` y descartan la mascara 4D.
- Latencia de la ejecucion publicada (cuatro A10, un proceso, una fila a la vez): mediana 1.725 ms, media 1.839 ms, p80 2.669 ms, p95 3.329 ms. Las filas mas lentas son MMMU-Pro vision, Winoground, Mind2Web y las filas multi-imagen de BLINK. El tablero mide la latencia por su cuenta en una RTX PRO 6000, por lo que esas cifras no son las de esta ejecucion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evo-decision-vision-27b-v1 | LoRA rango 32 sobre Qwen3.8-27B | no disponible | Decision tipada visual, una pasada forward | Apache-2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo imagenes: no soporta video. La suite de Decision Index de texto no se ha ejecutado sobre este modelo.
- Una unica pregunta de eleccion por peticion, con criterios etiquetados `A`, `B`, `C`, ...; otras formas lanzan `Unsupported`.
- Maximo de 12 opciones por pregunta, porque cada letra de opcion debe ser un unico token.
- Solo admite el formato de prompt `jev`; el formato `board` de otras entradas no se incluye.
- La mascara de atencion por bloques exige backend `sdpa` o `eager`; los kernels flash producen resultados incorrectos de forma silenciosa.
- Artefacto de investigacion: el entrenamiento uso datasets publicos, varios solo para investigacion o con terminos propios; hay que comprobar las condiciones aplicables antes de cualquier otro uso.
- La licencia Apache-2.0 cubre el codigo y los pesos del adaptador, pero no necesariamente los terminos de los datos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, ya que el modelo no genera texto; el riesgo se traslada a la calibracion de las probabilidades y a la seleccion de opcion.
- Sesgos conocidos: no documentados; la precision mas baja se da en moderacion (Hateful Memes, 77,74%) y R-Bench-M (41,05%), lo que sugiere menor fiabilidad en esas tareas.
- Rendimiento limitado en MMMU-Pro vision (48,32% de precision, skill 0,4073) y R-Bench-M (skill 0,2925), por debajo de la media del resto de benchmarks.
- No hay datos publicados sobre sesgos de idioma, contexto maximo ni comportamiento fuera del formato `jev`.

## Enlaces

- Hugging Face: https://huggingface.co/Sherhom/evo-decision-vision-27b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Documentacion de inferencia: `inference/README.md` dentro del repositorio del modelo
- Ficheros del repositorio: `adapter_config.json`, `adapter_model.safetensors`, `decision_config.json`, `manifest.json`, `inference/`
