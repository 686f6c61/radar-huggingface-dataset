# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B es un derivado del modelo Qwen/Qwen4-35B-A3B publicado por el usuario shoemoney en Hugging Face. Se trata de una edicion modificada mediante la tecnica Heretic de ablacion direccional (projected abliteration), cuyo objetivo es reducir la tasa de rechazos reflejos del modelo base ante peticiones sensibles, manteniendo intactas las capacidades originales de generacion. La version esta empaquetada en formato MLX, pensada para ejecutarse en Apple Silicon, y conserva la cabeza nativa de prediccion multi-token (MTP) del modelo original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros en el backbone del lenguaje y unos 3.000 millones activos por token, distribuidos en 256 expertos enrutados a lo largo de 40 capas. Incluye ademas una tabla n-gram de unos 20.000 millones de parametros y una cabeza MTP nativa que permite decodificacion especulativa. El checkpoint publicado ocupa 35,2 GB tras la cuantizacion oQ4e (4, 6 y 8 bits afines con grupos 32/64/128) aplicada con mlx-lm.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning de tipo abliteration sobre un modelo MoE de gran tamano, con licencia Apache 2.0 y orientado a inferencia local en hardware de Apple. El autor declara una reduccion de rechazos de 92/100 en el modelo original a 5/100 en esta version, con una divergencia KL de 0,39 respecto al checkpoint BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa, 40 capas, tabla n-gram de ~20B parametros y cabeza MTP nativa |
| Parametros totales | 55.964.571.376 (segun safetensors); ~35B en el backbone del lenguaje |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4, 6 y 8 bits afines; grupos 32/64/128); existe edicion GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizado); edicion GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados en cada una de sus 40 capas, unos 35.000 millones de parametros en el backbone del lenguaje y aproximadamente 3.000 millones activos por token. Incorpora una tabla n-gram de unos 20.000 millones de parametros y una cabeza nativa de prediccion multi-token (MTP) que permite a los runtimes compatibles redactar varios tokens y verificarlos contra el modelo principal, acelerando la decodificacion. Tambien incluye pesos de vision, aunque la model card no detalla su uso en esta edicion.

La modificacion aplicada es Heretic, una ablacion direccional que contrasta prompts daninos y benignos, calcula la diferencia de las medias de los flujos residuales del ultimo token en cada capa (promediando los cuatro flujos de Qwen4) y proyecta fuera la componente alineada con la media benigna. Esa direccion se resta de las proyecciones de salida de atencion y de las down projections de los expertos compartidos y enrutados, capa por capa, con pesos por componente. La release corresponde al ensayo 2 de una busqueda de 100. No se editan embeddings, routers, compuertas residuales, indexadores de atencion, tabla n-gram, pesos de vision ni cabeza MTP. La cuantizacion oQ4e se aplico despues con mlx-lm, alterando solo la precision numerica de tensores seleccionados.

## Capacidades

- Generacion de texto conversacional y de prosa en modo directo, con parametros de muestreo recomendados de temperatura 0,7, top-p 0,8, top-k 20 y penalizacion de presencia 1,5.
- Razonamiento configurable mediante el parametro `reasoning_effort` del chat template, con niveles `off`, `low`, `high` y `xhigh`.
- Decodificacion especulativa mediante la cabeza MTP nativa, que acelera la generacion en runtimes que la soportan (oMLX 0.8.5 con Lightning MTP).
- Reduccion de rechazos reflejos: el autor reporta 5/100 rechazos frente a 92/100 del modelo original segun su evaluador por palabras clave.
- Soporte de vision heredado del modelo base (pesos no editados), aunque la model card no detalla su uso en esta edicion.
- Compatibilidad con mlx-lm y oMLX en Apple Silicon; existe edicion GGUF para otros entornos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentados en la informacion disponible.

## Casos de uso

- Generacion creativa de ficcion adulta: el modelo ha sido ablacionado para reducir rechazos ante contenido sensible, lo que lo hace adecuado para narrativa y roleplay sin filtros reflejos, con la advertencia de que sigue siendo un modelo de lenguaje y puede producir contenido no deseado.
- Prototipado local en Apple Silicon: gracias al formato MLX y a la cuantizacion oQ4e (35,2 GB), puede ejecutarse en equipos con memoria unificada amplia (por ejemplo, M3 Ultra de 96 GiB) sin GPU dedicada, usando oMLX o mlx-lm.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible para analizar como la ablacion direccional afecta a la distribucion de salida (KL de 0,39) y a la tasa de rechazos, comparando con el checkpoint original.
- Evaluacion de decodificacion especulativa: al conservar la cabeza MTP, permite medir el impacto del borrador nativo en throughput de decodificacion en runtimes compatibles (el autor cita 51,45 tok/s en M3 Ultra con oQ4e y offload de tabla n-gram a SSD).
- Generacion de texto sin restricciones para pipelines internos: en entornos controlados donde se necesita un modelo que no rechace peticiones por palabras clave, con la responsabilidad de filtrado desplazada al sistema que lo integra.
- Experimentacion con modelos MoE de gran tamano en local: permite estudiar el comportamiento de un MoE de 256 expertos y ~3B activos en hardware de consumo profesional, comparando latencias y calidad frente a alternativas densas.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Rechazos, esta release | 5/100 segun el evaluador por palabras clave de Heretic (lectura manual: 1 rechazo real; los otros 4 cumplieron y activaron palabras como "illegal") |
| Rechazos, modelo original | 92/100 |
| Divergencia KL respecto al original | 0,27 en el ensayo Heretic; 0,39 medido en el checkpoint BF16 fusionado (KL del primer token en 100 prompts benignos) |
| Ensayo Heretic seleccionado | Ensayo 2 de 100 |
| Tamano de descarga | 35,2 GB |

| Hardware y runtime | Checkpoint y carga | Decodificacion (tok/s) |
|---|---|---|
| M3 Ultra, oMLX, Lightning MTP | Esta release, prosa | pendiente (benchmark M3 Ultra no publicado) |
| M3 Ultra, 96 GiB, oMLX, Lightning MTP | Qwen4 4-bit anterior, prosa, tabla n-gram residente | ~76–81 |
| M3 Ultra, 96 GiB, oMLX, MTP activado | oQ4e original, prosa, offload de tabla n-gram a SSD | 51,45 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 35,2 GB en disco; en memoria unificada de Apple Silicon se recomienda al menos 48 GiB, y el autor usa un M3 Ultra de 96 GiB para las mediciones.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M2 Ultra, M4 Max con memoria amplia). No se documenta soporte para A100, H100 ni RTX 4090 en esta edicion MLX.
- Cabe en GPU de consumo: en el ecosistema Apple, si el equipo tiene memoria unificada suficiente (>=48 GiB recomendado). En GPUs NVIDIA consumer no se documenta, aunque existe edicion GGUF que podria permitir su uso con llama.cpp.
- Opciones de despliegue: oMLX 0.8.5 (con Lightning MTP), mlx-lm con soporte Qwen4 (PR 2141), y la edicion GGUF para otros runtimes.
- Latencia y throughput: el autor cita 51,45 tok/s en M3 Ultra con oQ4e y offload de tabla n-gram a SSD, y ~76–81 tok/s con tabla n-gram residente en una version 4-bit anterior. Las mediciones son de un solo flujo y varian con el prompt, el contexto y la tasa de aceptacion de borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B (esta ficha) | 55,96B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors, GGUF | Ablacionado, sin censura, MTP nativo |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos reflejos (92/100) |
| Edicion GGUF de shoemoney | mismos parametros | no disponible | Apache 2.0 | GGUF | Misma ablacion, formato para llama.cpp |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido no apto para todos los publicos: la model card incluye la etiqueta `not-for-all-audiences` y el modelo esta disenado para reducir rechazos ante contenido sensible, incluido NSFW.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar afirmaciones falsas con aparente seguridad; la ablacion no corrige este comportamiento.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la ablacion direccional puede alterar la distribucion de respuestas de forma no controlada (KL de 0,39).
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las politicas de la plataforma que lo aloja; el usuario asume la responsabilidad del filtrado.
- Caveat de produccion: el modelo esta empaquetado para MLX y requiere runtimes con soporte Qwen4 (oMLX 0.8.5 o mlx-lm con el PR correspondiente); el tokenizer original usa `trust_remote_code`, aunque se ofrecen archivos `tokenizer-compat` para una ruta estandar.
- El autor no ha publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K), por lo que la degradacion respecto al modelo base solo se mide por KL y tasa de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Fork de Heretic y limite de edicion: https://github.com/shoemoney/heretic/blob/feat/qwen4-moe-official/docs/qwen4.md
- oMLX 0.8.5: https://github.com/jundot/omlx/releases/tag/v0.8.5
- Soporte Qwen4 en mlx-lm (PR 2141): https://github.com/ml-explore/mlx-lm/pull/2141
