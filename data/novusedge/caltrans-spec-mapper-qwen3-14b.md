# NovusEdge/caltrans-spec-mapper-qwen3-14b

## Resumen

caltrans-spec-mapper-qwen3-14b es un adaptador LoRA de tipo SFT (supervised fine-tuning) desarrollado por NovusEdge sobre el modelo base Qwen/Qwen3-14B. Su tarea es la extraccion de requisitos medibles a partir de secciones de las Caltrans Standard Specifications (las especificaciones estandar del Departamento de Transporte de California): recibe una seccion de texto y devuelve una lista JSON de requisitos con cita literal, propiedad medida, comparador, valor, unidad, condicion y metodo de ensayo.

El adaptador esta pensado para un dominio muy concreto, la ingenieria civil y la construccion de carreteras, y resuelve el problema de convertir prosa normativa densa y tablas de gradacion en datos estructurados y verificables. Se publica como la version de mayor tamano de una familia que incluye tambien un adaptador sobre Qwen3-4B, con los mismos datos de entrenamiento y el mismo formato de entrada y salida.

Es relevante ahora porque demuestra un patron habitual en el ecosistema open source: adaptadores pequenos (0,3 GB de repo) sobre modelos generalistas de 14B que especializan la extraccion de informacion en un dominio regulado, con un esquema JSON fijo y guias de despliegue concretas (vLLM con JSON guiado, plantilla de chat con las etiquetas think desactivadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-14B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Qwen3-14B |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (el entrenamiento y la tarea son en ingles, texto de Caltrans) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el modelo base Qwen/Qwen3-14B |

Otros datos del repositorio: libreria `peft`, pipeline `text-generation`, tamano del repo 0,3 GB, creado el 2026-12-23, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B con LoRA de rango 16 y alpha 32, en todas las capas de atencion y MLP, con precision bf16, tasa de aprendizaje 2e-4 y 3 epocas. Se selecciono la epoca con menor perdida en un conjunto de validacion separado (epoca 1). En una prueba previa con este modelo base, el rango 64 obtuvo puntuaciones inferiores al rango 16. El entrenamiento se realizo en una unica GPU H100 y duro aproximadamente 45 minutos.

Los datos son los mismos 3.620 ejemplos que usa la version de 4B: alrededor de 1.500 secciones de las Caltrans Standard Specifications publicas, con las tablas largas cortadas en partes, mas una copia de cada ejemplo con errores tipicos de escaneo introducidos. Las etiquetas (los requisitos extraidos) las genero un modelo de IA mayor, identificado en la model card como GPT-6.2, y se eliminaron los registros cuya cita no aparecia literalmente en la seccion. No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado sobre etiquetas generadas por modelo.

Una innovacion operativa destacable es el formato de inferencia: la plantilla de chat del repositorio se usa con el modo de pensamiento desactivado, de modo que se anade un bloque think vacio igual que en entrenamiento, y la salida se restringe al esquema `schema.json` del repositorio mediante JSON guiado (por ejemplo, en vLLM). El modelo aprendio un orden concreto de campos en el JSON de salida que conviene respetar.

## Capacidades

- Extraccion de informacion estructurada: convierte una seccion de especificacion en un objeto JSON con la lista `records` de requisitos medibles.
- Cada registro incluye `quote` (texto exacto de la seccion), `property` (propiedad medida, por ejemplo "compressive strength"), `comparator` (`min`, `max`, `eq` o `range`), `value` (numero o numeros), `unit`, `condition` (cuando aplica) y `test_method` (norma de ensayo si el texto la nombra).
- Salida guiada por esquema: compatible con JSON guiado (vLLM guided JSON) para limitar la generacion a `schema.json`.
- Modo de pensamiento desactivado: la plantilla de chat admite `enable_thinking=False`, que reproduce el formato visto en entrenamiento.
- Procesamiento de tablas largas mediante troceado previo: el modelo espera tablas cortadas en partes de 12 a 16 celdas no vacias y como maximo 10 filas, con titulo, cabeceras y notas al pie repetidos en cada parte.
- Deduplicacion de resultados entre partes: los registros repetidos entre partes se identifican por comparador, valor, unidad y cita.
- Capacidad conversacional heredada del modelo base (pipeline `text-generation` con plantilla de chat), aunque la tarea entrenada es de un solo turno.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion masiva de requisitos de pliegos de carreteras: se envian secciones de las Caltrans Standard Specifications (troceadas segun las reglas de la model card) y se obtiene una lista JSON de limites, unidades y metodos de ensayo lista para volcar a una base de datos o a un sistema de control de calidad.
- Construccion de una base de conocimiento de cumplimiento normativo: los registros con `quote`, `property`, `comparator`, `value` y `unit` permiten indexar requisitos y enlazarlos a la clausula de origen para auditorias.
- Asistencia a la redaccion de pliegos y presupuestos: un ingeniero puede consultar que limites de gradacion o resistencia exige una seccion concreta y reutilizar la cita literal como justificacion.
- Generacion de checklists de inspeccion en obra: a partir de los registros extraidos se pueden crear listas de comprobacion con el metodo de ensayo (`test_method`) y la condicion de aplicacion (`condition`) ya asociados.
- Validacion automatica de documentos de licitacion: comparar los requisitos extraidos de un pliego frente a una plantilla de referencia para detectar omisiones o desviaciones en valores y unidades.
- Preprocesado para RAG sobre normativa tecnica: la extraccion estructurada reduce el ruido de las tablas de gradacion y produce fragmentos con metadatos tipados (comparador, valor, unidad) mucho mas faciles de filtrar que el texto en bruto.
- Digitalizacion de documentos escaneados con ruido: el entrenamiento incluye copias con errores de escaneo tipicos; en ese escenario el modelo encuentra el 75 % de los requisitos y el 60 % de su salida es correcta, por lo que sirve como borrador que despues revisa una persona.
- Prototipado de pipelines de extraccion sobre Qwen3-14B: al ser un adaptador LoRA de 0,3 GB, se puede cargar y descargar sobre el modelo base sin duplicar los pesos completos.

## Benchmarks y rendimiento

Evaluacion sobre 140 secciones no usadas en entrenamiento que contienen 482 requisitos:

| Version | Found | Correct | F1 | Numbers only F1 |
|---|---|---|---|---|
| 14B (este modelo) | 72,6 % | 70,0 % | 71,3 | 86,0 |
| 4B (caltrans-spec-mapper-qwen3-4b) | 75,5 % | 70,1 % | 72,7 | 83,3 |

Definiciones segun la model card: "Found" es la proporcion de los 482 requisitos que el modelo devuelve (se cuenta como encontrado cuando coinciden comparador, valor, unidad y propiedad); "Correct" es la proporcion de la salida del modelo que coincide con un requisito real; "F1" combina ambas; "Numbers only F1" comprueba solo comparador y valor, sin propiedad ni unidad.

La mayor parte de la diferencia entre versiones procede de una tabla de gradacion grande: en ella la version de 14B acierta 70 de 73 limites frente a 55 de la de 4B, pero nombra la propiedad "gradation compliance" donde la clave de referencia dice "percent passing", y el evaluador no cuenta esos registros. En las otras 139 secciones, la version de 14B obtiene F1 de 75,0 frente a 72,3 de la de 4B.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GB para la version de 14B segun la model card (la version de 4B cabe en 24 GB).
- GPU recomendadas: la model card cita el entrenamiento en una H100; para inferencia, una GPU con al menos 40 GB de memoria (por ejemplo A100 40/80 GB, H100 o L40S) es el punto de partida razonable. No se especifican modelos concretos de GPU para inferencia.
- Cabe en GPU de consumo: no en configuracion bf16 sin cuantizar; la model card recomienda la version de 4B si se dispone de una GPU pequena (24 GB).
- Opciones de despliegue: carga del adaptador con `peft` sobre Qwen/Qwen3-14B; la model card menciona vLLM con JSON guiado como ejemplo para restringir la salida a `schema.json`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caltrans-spec-mapper-qwen3-14b (este) | Adaptador LoRA sobre Qwen3-14B | No disponible | 71,3 (86,0 solo numeros) | apache-2.0 | Hugging Face, 0,3 GB de repo |
| caltrans-spec-mapper-qwen3-4b | Adaptador LoRA sobre Qwen3-4B | No disponible | 72,7 (83,3 solo numeros) | No indicada en la informacion | Hugging Face |
| Modelos generalistas de extraccion (Qwen3-14B sin adaptador) | 14B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa relevante es interna a la familia: el modelo de 4B obtiene un F1 global ligeramente superior (72,7 frente a 71,3) y un "Found" mayor (75,5 % frente a 72,6 %), mientras que el de 14B obtiene mejor puntuacion cuando solo se evaluan comparador y valor (86,0 frente a 83,3) y mejor F1 en las 139 secciones sin la tabla de gradacion grande (75,0 frente a 72,3). No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La clave de referencia no es exacta: segun la model card, la escribio Claude Opus sin revision humana, y una segunda ejecucion de Opus coincide con la clave solo con F1 de 0,84; por tanto, diferencias de pocos puntos entre modelos pueden ser ruido.
- Nombres de propiedad inconsistentes: esta version a veces usa sus propias palabras para nombrar una propiedad, lo que provoca fallos cuando se compara contra una lista fija.
- Texto escaneado: con errores de escaneo, encuentra el 75 % de los requisitos y solo el 60 % de su salida es correcta.
- Generalizacion limitada: todas las secciones de prueba proceden del mismo libro que el texto de entrenamiento; no se ha probado con especificaciones de otros estados.
- Obligacion de revisar la salida: la model card indica explicitamente que cada resultado debe tratarse como un borrador y ser revisado por una persona antes de su uso.
- Requiere troceado previo de tablas largas y deduplicacion posterior de registros entre partes; enviar una seccion sin trocear puede degradar el resultado.
- Requiere respetar el formato de entrenamiento: plantilla de chat del repositorio, pensamiento desactivado y orden fijo de campos en el JSON.
- Riesgo de alucinacion no cuantificado fuera de la tarea de extraccion; el modelo base Qwen3-14B conserva sus sesgos y limitaciones propias.
- Restricciones de licencia: el adaptador se publica con apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base Qwen/Qwen3-14B, que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/NovusEdge/caltrans-spec-mapper-qwen3-14b
- Version de 4B: https://huggingface.co/NovusEdge/caltrans-spec-mapper-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
