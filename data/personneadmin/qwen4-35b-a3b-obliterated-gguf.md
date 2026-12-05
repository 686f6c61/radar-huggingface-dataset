# PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-OBLITERATED, una version con los mecanismos de rechazo eliminados (abliterated) del Qwen4-35B-A3B original desarrollado por el equipo Qwen. El repositorio lo publica el usuario PersonneAdmin y su aportacion principal es reconstruir la cuantizacion UD-IQ4_XS siguiendo la receta de Unsloth, restaurando ademas la cabeza MTP (multi-token prediction) que faltaba en el checkpoint abliterated original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales y aproximadamente 35.000 millones de parametros activos por token, segun indica el nombre del modelo (35B-A3B). Incluye capacidades multimodales de imagen a texto, como refleja su pipeline `image-text-to-text` y el proyector de vision incluido.

Su relevancia practica radica en que ofrece un modelo multimodal MoE de gran tamano en formato GGUF listo para llama.cpp, con decodificacion especulativa funcional mediante la cabeza MTP restaurada, lo que permite ejecutarlo con aceleracion de inferencia en hardware de consumo alto (por ejemplo, una RX 7900 XTX de 24 GB). La contrapartida es que se trata de un modelo sin rechazos, lo que traslada toda la responsabilidad de uso al operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y proyector de vision (multimodal) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~35B (segun denominacion 35B-A3B; dato exacto no disponible) |
| Longitud de contexto | 131.072 tokens (flag `-c 131072` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | UD-IQ4_XS (tipos por tensor de Unsloth), IQ4_NL para la tabla engram; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 ficheros) + mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con unos 56.400 millones de parametros totales y del orden de 35.000 millones activos por token. Incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa, un proyector de vision para entrada de imagenes y una tabla engram de n-gramas que se distribuye como segundo fichero GGUF. El proceso de abliteration, realizado por OBLITERATUS, elimina las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a responder ciertas peticiones.

La cuantizacion de este repositorio replica la receta UD-IQ4_XS de Unsloth: mismos tipos por tensor (912 tipos leidos del fichero de Unsloth, con diff de 0 lineas), misma matriz de importancia y mismo diseno de ficheros divididos. El autor restauro la cabeza MTP (31 tensores, 1,72 GB en BF16) copiada byte a byte desde el checkpoint oficial de Qwen, ya que el upload de OBLITERATUS no la incluia pese a indicarlo su model card. Tambien sustituyo `config.json`, `tokenizer_config.json` y los ficheros de tokenizer por los oficiales de Qwen, dado que los del checkpoint abliterated estaban re-guardados con una version mas reciente de transformers y carecian de `tokenizer-compat/`. La tabla engram cuantizada a IQ4_NL conserva el mismo hash de datos que la de Unsloth, lo que confirma que OBLITERATUS no la modifico. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens).
- Razonamiento configurable por peticion mediante `reasoning_effort` con valores `off`, `low`, `high` y `xhigh`.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector de vision incluido.
- Decodificacion especulativa con la cabeza MTP, con profundidad de borrador configurable (`--spec-draft-n-max`).
- Generacion de codigo y prosa, con velocidades medidas distintas para cada tipo de contenido.
- Capacidades multilingues: no disponible (los idiomas no se detallan en la informacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo sin rechazos (uncensored): responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como varia el comportamiento del modelo al eliminar las direcciones de rechazo, comparando respuestas del modelo stock y del abliterated sobre el mismo conjunto de prompts.
- Generacion de codigo en local: con 150 tok/s de generacion en una RX 7900 XTX y procesamiento de prompt de ~1.960 tok/s, es viable para autocompletado y generacion de funciones en un entorno de desarrollo sin conexion.
- Procesamiento de documentos largos con imagenes: la ventana de 131.072 tokens y el proyector de vision permiten analizar informes con tablas y figuras en una sola pasada.
- Asistencia conversacional de contexto extendido: el modelo mantiene conversaciones multi-turno sobre repositorios o bases de codigo completas gracias a la ventana de contexto y a la decodificacion especulativa que acelera la generacion.
- Despliegue en hardware de consumo: al caber en 24 GB de VRAM con KV cache q8_0 y vision activa, sirve para prototipado y demos en estaciones de trabajo con GPU consumer de gama alta.
- Generacion creativa sin restricciones editoriales: util para escritura de ficcion o guiones donde el modelo original aplicaria rechazos, siempre bajo responsabilidad del operador.
- Servicio de inferencia con llama.cpp: el ejemplo con dos slots paralelos y contexto compartido de 160k permite montar un endpoint compatible con la API de OpenAI en una sola GPU.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) y remite a la model card de OBLITERATUS, cuyos datos son autodeclarados y no se incluyen aqui. Los unicos datos medidos son de rendimiento de inferencia en una RX 7900 XTX (24 GB, Vulkan), con 2 slots paralelos, contexto compartido de 160k y profundidad MTP 2:

| Metrica | Stock (Unsloth UD-IQ4_XS) | Este repositorio |
|---|---:|---:|
| Generacion en codigo (tok/s) | 148,6 | 150,6 |
| Generacion en prosa (tok/s) | 115,0 | 114,2 |
| Aceptacion MTP en codigo | 79% | 82% |
| Aceptacion MTP en prosa | 50% | 50% |
| Procesamiento de prompt, 29,5k tokens (tok/s) | 1.973 | 1.963 |
| VRAM (128k por slot, KV q8_0, vision) | ~25,0 GB | igual |

Con un solo slot las cifras suben a aproximadamente 163 tok/s en codigo y 127 tok/s en prosa. El autor realizo ademas una comprobacion puntual (greedy, razonamiento desactivado) en la que el modelo stock rechazaba una peticion sobre ganzuas y este modelo la respondia, con respuestas identicas en el resto de prompts probados; se trata de una prueba puntual, no de una evaluacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 25 GB con contexto de 128k por slot, KV cache q8_0 y vision activa; el fichero principal pesa 20,5 GB y el de la tabla engram 11,5 GB (este ultimo puede mapearse desde disco).
- GPU recomendadas: RX 7900 XTX (24 GB) validada por el autor con Vulkan; para mayor margen de contexto o mas slots conviene una GPU de 32 GB o superior (no se han publicado medidas en A100, H100 o RTX 4090).
- GPU consumer: cabe en tarjetas de 24 GB como la RX 7900 XTX; en GPUs de 16 GB no cabe el modelo completo en VRAM y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server), con flags `-ngl 99 -fa on --jinja --load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU --spec-type draft-mtp --spec-draft-n-max 2 -c 131072 -ctk q8_0 -ctv q8_0`.
- Parametros de muestreo sugeridos: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput: generacion de ~150 tok/s en codigo y ~114 tok/s en prosa con dos slots; ~163 y ~127 tok/s con un slot; procesamiento de prompt de ~1.960 tok/s para 29,5k tokens.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-OBLITERATED GGUF) | 56,4B totales, ~35B activos | 131.072 | GGUF UD-IQ4_XS + mmproj | Apache-2.0 | Sin rechazos, MTP restaurada, vision |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales, ~35B activos | 131.072 (segun configuracion) | GGUF UD-IQ4_XS | Apache-2.0 | Modelo stock con rechazos; misma receta de cuantizacion |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 56,4B totales, ~35B activos | no disponible | safetensors (BF16) | Apache-2.0 | Sin rechazos, sin cabeza MTP en el upload original |
| Qwen/Qwen4-35B-A3B | 56,4B totales, ~35B activos | no disponible | safetensors (BF16) | Apache-2.0 | Modelo oficial base, con rechazos |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: responde a peticiones que el modelo original denegaria, incluidas instrucciones potencialmente peligrosas; la responsabilidad de uso recae integramente en el operador.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo abliterated, no hay garantia de que el comportamiento en tareas factuales se mantenga identico al stock.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento fuera de los idiomas del modelo base.
- Tool calling y comportamiento agentico no documentados en esta ficha.
- La cabeza MTP restaurada proviene del modelo stock de Qwen, no del checkpoint abliterated; segun el autor, la verificacion especulativa garantiza que no altera las salidas, solo la tasa de aceptacion de borradores.
- Los ficheros `config.json`, `tokenizer_config.json` y el tokenizer se tomaron del modelo oficial de Qwen porque los del checkpoint abliterated estaban incompletos o re-guardados con otra version de transformers.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de responsabilidad sobre contenido generado sin filtros recaen en el desplegador.
- El modelo requiere aproximadamente 25 GB de VRAM en la configuracion medida; en GPUs de 16 GB o menos habra que recurrir a offload a CPU con la consiguiente perdida de velocidad.
- No se han publicado evaluaciones formales de calidad, sesgos ni seguridad para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
