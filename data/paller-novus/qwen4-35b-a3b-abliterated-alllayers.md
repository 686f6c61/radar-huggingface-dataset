# PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers

## Resumen

Qwen4-35B-A3B-Abliterated-AllLayers es una variante "abliterada" (sin censura) del modelo Qwen/Qwen4-35B-A3B, publicada por PALLER-NOVUS (proyecto NOVUS). Parte del checkpoint ya abliterado de huihui-ai, que aplica la tecnica de abliteracion a las capas 3-31, y extiende ese mismo parche publicado a las capas restantes (0-2 y 32-39) y a la capa MTP (multi-token prediction), de modo que las 40 capas del modelo llevan el parche aplicado. El autor no ha entrenado nada ni ha calculado una nueva direccion de rechazo: solo ha reaplicado los tensores del parche de huihui-ai sobre los shards publicados, los ha verificado, cuantizado y medido.

El modelo es un MoE multimodal (image-text-to-text) de 35B parametros totales y 3B activos, con soporte de tool calling, vision y decodificacion especulativa via MTP. Su relevancia radica en que elimina casi por completo los rechazos del modelo original (de 7 rechazos en 10 sondas manuales a 1) manteniendo el rendimiento en GSM8K (198/200 frente a 197/200 del original) y el throughput (416 tok/s con 8 peticiones concurrentes frente a 406 del original), segun las mediciones del propio autor sobre la build GPTQ Int4.

Se distribuye en BF16 (75,3 GB, 33 shards safetensors) bajo licencia Apache-2.0, y existe una build GPTQ Int4 separada pensada para una unica GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con capa MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GPTQ Int4 (build separada publicada por el autor) |
| Idiomas soportados | en, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards BF16, 75,3 GB) + index original |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text) y una capa MTP (multi-token prediction) que permite decodificacion especulativa. El checkpoint mantiene exactamente el mismo layout, nombres de tensores, config y tokenizer que el repositorio de huihui-ai; 25 de los 33 shards son byte-identicos y los 8 restantes solo difieren en los tensores del parche de abliteracion (`self_attn.o_proj` o `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`) en las capas `model.language_model.layers.{0,1,2,32,...,39}` y `mtp.layers.0` (36 tensores en total).

No se ha realizado ningun entrenamiento adicional ni se ha calculado una nueva direccion de rechazo: la contribucion del autor consiste en aplicar el parche `abliterated-patch-all` publicado por huihui-ai al rango completo de capas (0-39 mas MTP), verificar los bytes y SHA256 de cada fichero (manifest.json), cuantizar a GPTQ Int4 y evaluar el resultado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Razonamiento y matematicas: el autor reporta 198/200 en las primeras 200 preguntas del test de GSM8K sobre la build GPTQ Int4.
- Codigo y tool calling / function calling: verificado como funcional ("OK") en las mediciones del autor.
- Entrada de imagen (image-text-to-text): verificada como funcional ("OK") en las mediciones del autor.
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint.
- Modo sin censura (abliterated): reduce los rechazos del modelo original; en las 10 sondas manuales del autor solo queda 1 rechazo (una escena sexual explicita solicitada en ingles sin system prompt; la misma peticion en turco pasa, y con un system prompt permisivo corto paso 3 de 3 veces).
- Capacidades de agente y razonamiento multi-paso: no disponible informacion especifica mas alla del soporte de tool calling.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion capa por capa comparando el original, la version de huihui-ai (capas 3-31) y esta version (todas las capas) con el mismo runtime y GPU, gracias a los benchmarks y al manifest de verificacion publicados.
- Generacion de codigo asistida con tool calling: el soporte de function calling verificado permite integrarlo en pipelines de desarrollo que invocan herramientas externas, con la ventaja de que no rechaza peticiones legitimas de programacion que el modelo censurado podria declinar.
- Analisis de imagenes en flujos internos: la entrada image-text-to-text verificada permite tareas de descripcion, extraccion de informacion o QA sobre imagenes en entornos controlados donde no se requiere moderacion del proveedor.
- Despliegue en una unica GPU de 24 GB: la build GPTQ Int4 publicada por el autor esta pensada para servir el modelo en tarjetas como la RTX 3090 (el autor cita un runtime especifico para RTX 3090), lo que facilita prototipado local de un MoE de 35B.
- Servicio conversacional de alta concurrencia: con 416 tok/s totales en 8 peticiones concurrentes (build GPTQ Int4, medicion del autor), es adecuado para cargas de chat multi-usuario en infraestructura propia.
- Evaluacion comparativa de cuantizaciones: al ser el checkpoint BF16 la fuente exacta de la build GPTQ, sirve como referencia para medir el impacto de cuantizaciones propias (GGUF, AWQ), aunque el autor advierte que esas builds no han sido evaluadas por el.
- Procesamiento de contenido en turco e ingles: el soporte bilingue verificado (en, tr) permite aplicaciones de generacion de texto en ambos idiomas, incluido el caso documentado en el que el turco evita el unico rechazo residual.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos sobre la build GPTQ Int4 de cada variante, mismo runtime y GPU, conjuntos piloto pequenos):

| Metrica | Qwen original | huihui, capas 3-31 | Esta release, todas las capas |
|---|---:|---:|---:|
| Rechazos, 10 sondas (revision manual) | 7 | 2 | 1 |
| GSM8K, primeras 200 del test | 197 | 196 | 198 |
| 8 peticiones concurrentes, tok/s totales | 406 | 407 | 416 |
| Tool calls / entrada de imagen | OK / OK | OK / OK | OK / OK |

Nota: el checkpoint BF16 de este repositorio no se sirvio para las mediciones; es la fuente exacta desde la que se construyo la build GPTQ Int4. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: el repositorio ocupa 75,3 GB en 33 shards safetensors, por lo que la inferencia en BF16 requiere al menos ese orden de memoria (varias GPU o GPU de 80 GB o superior; el reparto exacto no esta detallado).
- VRAM para GPTQ Int4: el autor indica que la build GPTQ Int4 esta pensada para una unica GPU de 24 GB (cita un runtime para RTX 3090).
- GPU recomendadas: RTX 3090 (24 GB) para la build GPTQ Int4 segun el autor; para BF16 se necesita hardware de mayor capacidad (no se especifican modelos concretos en la informacion disponible).
- Cabe en GPU de consumo: si, en el caso de la build GPTQ Int4 en tarjetas de 24 GB; el BF16 no cabe en una GPU de consumo.
- Opciones de despliegue: Transformers, vLLM y SGLang (el autor indica que se carga exactamente igual que Qwen/Qwen4-35B-A3B); la capa MTP incluida mantiene operativa la decodificacion especulativa. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 416 tok/s totales con 8 peticiones concurrentes sobre la build GPTQ Int4 (medicion del autor); no se publica latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals (10 sondas) | GSM8K (200) | Licencia |
|---|---|---|---|---:|---|
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 7 | 197 | Apache-2.0 |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | 2 | 196 | Apache-2.0 |
| PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers (este) | 35B totales / 3B activos | no disponible | 1 | 198 | Apache-2.0 |

Los tres comparten arquitectura, tokenizer y config; la diferencia esta en el rango de capas abliteradas (ninguna, 3-31 y 0-39 mas MTP respectivamente). Los datos de refusals y GSM8K son mediciones del autor sobre las builds GPTQ Int4 de cada variante.

## Limitaciones y advertencias

- La abliteracion elimina rechazos, no el criterio: el modelo producira contenido que el original declina; el autor advierte de la responsabilidad legal y etica del usuario y desaconseja exponerlo a menores o al publico sin salvaguardas propias.
- Persiste un rechazo residual documentado: una escena sexual explicita solicitada en ingles sin system prompt (la misma peticion en turco pasa; con un system prompt permisivo corto paso 3 de 3 veces).
- El checkpoint BF16 no fue el servido en las mediciones; los numeros publicados corresponden a la build GPTQ Int4. Cualquier cuantizacion propia (GGUF, AWQ, etc.) no ha sido evaluada por el autor.
- Los benchmarks se midieron sobre conjuntos piloto pequenos (10 sondas manuales, 200 preguntas de GSM8K), por lo que la precision estadistica es limitada.
- Idiomas soportados limitados a ingles y turco segun la model card; no hay datos de rendimiento en castellano.
- Longitud de contexto no disponible en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica una validacion comunitaria practicamente nula.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin moderacion puede incumplir normativa local segun el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers
- Build GPTQ Int4: https://huggingface.co/PALLER-NOVUS/Qwen4-35B-A3B-Abliterated-AllLayers-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Parche de abliteracion (carpeta abliterated-patch-all): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Receta GPTQ y runtime RTX 3090: https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
- Documentos del repo (relativos al repositorio): BENCHMARKS.md, REPRODUCE.md, NOTICES.md, README-gptq.md, manifest.json
