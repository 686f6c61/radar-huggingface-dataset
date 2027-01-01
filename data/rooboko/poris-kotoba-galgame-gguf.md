# Rooboko/Poris-Kotoba-Galgame-GGUF

## Resumen

Poris Kotoba Galgame (GGUF) es un paquete de modelos especializados en traduccion automatica de japones a chino simplificado para novelas visuales (galgame), publicado por el usuario Rooboko. El repositorio no contiene un modelo unico, sino dos ficheros GGUF cuantizados en Q4_K_M derivados de dos bases distintas: `Qwen/Qwen3.5-9B` y `google/gemma-4-E4B-it`. El autor etiqueta esta variante como "edicion pura para todas las edades", frente a una version NSFW alojada en un repositorio separado.

El problema que aborda es la localizacion de visual novels japonesas en chino simplificado con restricciones de despliegue local: el modelo se ha disenado para ejecutarse en PC con GPU de 8 GB o en telefonos y tabletas de gama alta (16 GB / 12 GB de RAM), con una plantilla de prompt especifica que inyecta contexto de dialogo previo, glosario de nombres y tipo de narrador. La base Qwen3.5-9B tiene 7.518.069.290 parametros de pesos completos segun los metadatos del Hub, y los dos ficheros ocupan en conjunto 11,0 GB.

Su relevancia actual es acotada pero practica: es un ejemplo de ajuste fino orientado a una tarea de traduccion muy especifica (registro conversacional japones de visual novel, con control de personajes, honorificos y direccionalidad de la accion) y con requisitos de despliegue moviles mediante llama.cpp y aceleracion por NPU. Cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un proyecto recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen/Qwen3.5-9B y google/gemma-4-E4B-it); detalles de capas, atencion y dimensiones no disponibles |
| Parametros totales | 7.518.069.290 (metadatos del Hub, pesos completos) |
| Parametros activos | No disponible (no se indica que los modelos base sean MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 8192` (8192 tokens) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Japones (ja) como origen y chino simplificado (zh) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (el Hub declara `library_name: gguf` y el repo incluye solo ficheros GGUF; el base_model aparece como `quantized:Qwen/Qwen3.5-9B`) |

Tamano de cada variante:

| Fichero | Modelo base | Tamano | RAM / VRAM recomendada |
|---|---|---|---|
| `Poris-Kotoba-Qwen3.5-9B-Galgame-Q4_K_M.gguf` | Qwen/Qwen3.5-9B | 5,29 GB | Telefono/tableta 16 GB RAM; GPU PC 8 GB o mas |
| `Poris-Kotoba-Gemma4-E4B-Galgame-Q4_K_M.gguf` | google/gemma-4-E4B-it | 4,97 GB | Telefono/tableta 12 GB RAM; GPU PC 8 GB o mas |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna de los modelos base ni sobre el proceso de ajuste. Se sabe que ambos derivan de modelos transformer publicados: `Qwen/Qwen3.5-9B` y `google/gemma-4-E4B-it`, y que el autor los ha ajustado para traduccion japones-chino especializada en guiones de visual novel. Los metadatos del Hub cifran los pesos de la variante principal en 7.518.069.290 parametros.

La model card no indica numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni si hubo destilacion. Si documenta el comportamiento esperado del fine-tuning en la interfaz de instrucciones: system prompt fijo de traductor, plantilla de usuario con campos opcionales de glosario (`matched_terms`), contexto previo (`prev_lines`, 0 a 6 frases), contexto futuro (`next_lines`, 1 a 2 frases) y hablante actual (`speaker`). Los parametros recomendados de inferencia se orientan a decodificacion determinista (`temperature: 0.0`, `top_p: 1.0`, `repeat_penalty: 1.0`) y a desactivar el modo de razonamiento mediante `--reasoning off` y `chat_template_kwargs: {"enable_thinking": false}`, lo que sugiere que los modelos base tienen un modo de razonamiento basado en etiquetas think que el autor recomienda desactivar para esta tarea.

## Capacidades

- Traduccion japones -> chino simplificado de lineas de dialogo y narracion de visual novel.
- Manejo de contexto conversacional corto: plantilla que admite de 0 a 6 frases previas y 1 a 2 frases posteriores, lo que se usa para resolver elipsis, pronombres y elipses japonesas.
- Inyeccion de glosario en el prompt para mantener la coherencia onomastica (nombres propios japones -> chino) a nivel de frase.
- Control de hablante: campo `speaker` distingue dialogo y narracion, y permite ajustar el registro.
- Coherencia con prefijos de personaje: el prompt exige no anadir prefijos de hablante ni explicaciones.
- Soporte de modo de razonamiento desactivable (etiquetas think) desde la interfaz de chat de llama.cpp.
- Compatible con `llama.cpp` (llama-server) y con endpoints OpenAI-compatibles segun las etiquetas del Hub (`endpoints_compatible`, `conversational`).
- No se documentan capacidades de vision, audio, generacion de codigo, matematicas ni tool calling.

## Casos de uso

- Traduccion en pipeline de localizacion de visual novel: envoltura de llama-server con la plantilla de prompt proporcionada, iterando sobre los scripts extraidos del motor; el modelo devuelve una sola linea en chino simplificado por frase y admite el glosario de nombres del proyecto, lo que reduce el trabajo de correccion posterior.
- Traduccion en tiempo real sobre el motor de visual novel: se inyectan las frases previas y siguientes del script en la nube local, permitiendo al modelo resolver elipses y referencias antes de mostrar el texto en pantalla; la ventana de 8 tokens de contexto configurada en el ejemplo (`-c 8192`) es suficiente para un bloque de dialogo.
- Despliegue en dispositivos moviles: con la variante Gemma4-E4B (4,97 GB) y 12 GB de RAM, o la variante Qwen3.5-9B (5,29 GB) con 16 GB de RAM; segun el autor, con descarga al Hexagon NPU de un Snapdragon 8 Elite de quinta generacion se obtiene en la variante Qwen3.5-9B 187 ms hasta el primer token, 774 t/s de prefill y 12,1 t/s de decode (frase completa en 1,35 s), y en la Gemma4-E4B 192 ms hasta el primer token, 749 t/s de prefill y 18,7 t/s de decode (frase completa en 1,04 s).
- Edicion y correccion de traducciones automaticas: al usar `temperature=0.0` y la restriccion de salida de una sola linea, el modelo funciona como paso de normalizacion de traducciones ya existentes, manteniendo el glosario del proyecto.
- Localizacion de obras independientes o doujin: la licencia Apache 2.0 permite uso comercial y la cuantizacion Q4_K_M cabe en GPUs modesta de 8 GB, lo que encaja con equipos de traduccion pequenos que trabajan sin servicios en la nube.
- Investigacion sobre fine-tuning de traduccion de registro conversacional: el repositorio esta documentado con la plantilla de prompt y los parametros de muestreo, lo que sirve como referencia metodologica para proyectos de traduccion especializada con modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo proporciona cifras de rendimiento de inferencia en movil para el Snapdragon 8 Elite de quinta generacion con descarga al Hexagon NPU:

| Variante | Primer token | Prefill | Decode | Frase completa |
|---|---|---|---|---|
| Qwen3.5-9B Q4_K_M | 187 ms | 774 t/s | 12,1 t/s | 1,35 s |
| Gemma4-E4B Q4_K_M | 192 ms | 749 t/s | 18,7 t/s | 1,04 s |

Y una estimacion de PC: aproximadamente 85 t/s para la variante Qwen3.5-9B y aproximadamente 97 t/s para la variante Gemma4-E4B (no se especifica la GPU empleada).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 5,5 GB para Qwen3.5-9B Q4_K_M y unos 5,1 GB para Gemma4-E4B Q4_K_M, incluyendo la cache KV en q8_0 para 8.192 tokens (la cache KV ocupa poco en ambos casos).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, incluida RTX 4060 de 8 GB; el autor recomienda expliciamente GPU de PC de 8 GB+. No hay cifras para A100/H100 publicadas.
- Cabe en GPU de consumo: si, en GPUs de 8 GB en adelante (RTX 3060 Ti, 4060, 4070, etc.). En GPUs de 6 GB obliga a cuantizaciones menores no publicadas o descarga parcial a RAM.
- Despliegue movil: telefonos y tabletas con 12 GB de RAM (variante Gemma4-E4B) o 16 GB (variante Qwen3.5-9B), con descarga al Hexagon NPU de Snapdragon 8 Elite de quinta generacion segun los datos del autor.
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 99 -fa on -c 8192 -ctk q8_0 -ctv q8_0 -np 4 --jinja --reasoning off` en el ejemplo); compatibilidad con endpoints OpenAI y con `Ollama`/`TGI`/`vLLM` no indicada explicitamente.
- Parámetros de muestreo recomendados: `temperature=0.0`, `top_p=1.0`, `repeat_penalty=1.0`, con reintento a `temperature=0.2, repeat_penalty=1.12` si aparecen repeticiones; `enable_thinking=false`.
- Latencia y throughput: los del apartado anterior para Snapdragon 8 Elite de quinta generacion y PC (85 y 97 t/s, GPU no especificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Poris Kotoba Galgame Qwen3.5-9B (Q4_K_M) | 7.518.069.290 (base 9B) | no disponible (ejemplo a 8192) | Apache 2.0 | Traduccion ja->zh de visual novel | En el repositorio |
| Poris Kotoba Galgame Gemma4-E4B (Q4_K_M) | No disponible (base E4B) | no disponible (ejemplo a 8192) | Apache 2.0 | Traduccion ja->zh de visual novel | En el repositorio |
| Poris Kotoba Galgame NSFW | No disponible | No disponible | Apache 2.0 | Traduccion ja->zh, incluye contenido R18 | Repositorio hermano (`Rooboko/Poris-Kotoba-Galgame-NSFW-GGUF`) |

No se dispone de datos de benchmarks para establecer una comparativa cuantitativa con alternativas genericas de traduccion japon-chino. Las alternativas mencionadas por el autor son proyectos propios: la variante NSFW del mismo modelo y el proyecto Poris Kokoro, orientado a rol conversacional y traduccion masiva, del que no se aportan parametros ni contexto.

## Limitaciones y advertencias

- Alcance restringido a traduccion japon -> chino simplificado: el autor advierte explicitamente de que no debe usarse para roleplay ni conversacion abierta.
- El repositorio "puro" no incluye cobertura de contenido para adultos ni generos oscuros; el autor recomienda la variante NSFW para esos casos.
- Riesgo de repeticiones: la propia model card contempla la aparicion ocasional de caracteres repetidos y propone un reintento con `temperature=0.2` y `repeat_penalty=1.12`; se desaconsejan temperaturas altas.
- Sin datos de evaluacion de calidad (BLEU, chrF, evaluacion humana) ni de benchmarks generales; el unico dato de rendimiento son las cifras de velocidad medidas por el autor.
- La longitud de contexto no esta declarada en la ficha del modelo; la recomendacion de ejecucion usa 8.192 tokens, y ampliarla puede elevar la memoria y degradar la calidad de la traduccion con ventanas muy largas.
- El fine-tuning es sobre dos bases distintas y el autor no aclara que variante es la recomendada como predeterminada: Qwen3.5-9B es descrita como mas natural en frases largas y monologos, y Gemma4-E4B como mas rapida y mas obediente con glosarios y caracteres de control.
- La licencia Apache 2.0 cubre tanto la distribucion como uso comercial, pero conviene verificar la licencia de las bases y de los datos de entrenamiento, que no se detallan.
- Publicacion reciente con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de estabilidad a largo plazo.
- El modo de razonamiento (etiquetas think) debe desactivarse segun la model card; si se deja activo, puede añadir texto no deseado a la traduccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rooboko/Poris-Kotoba-Galgame-GGUF
- Repositorio hermano NSFW: https://huggingface.co/Rooboko/Poris-Kotoba-Galgame-NSFW-GGUF
- Proyecto en GitHub (manual completo y motor de glosarios): https://github.com/PorisRora/Poris-Kotoba
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Gemma4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
