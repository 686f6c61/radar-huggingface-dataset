# quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF experimental del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `quotumorg` el 16 de diciembre de 2026. El trabajo del autor consiste en aplicar una edicion de direccion de rechazo (*refusal-direction ablation*) de estilo heretico sobre los 38 pesos `attn.wo_b` antes de convertir el modelo a GGUF, eliminando en gran medida los rechazos del modelo original. El modelo base es un transformer MoE de DeepSeek con unos 748.494.643.824 parametros totales (aproximadamente 750B), y esta version se distribuye en un unico formato `MXFP4_MOE` de 507 GB repartido en 9 archivos, con los expertos enrutados copiados bit a bit del modelo base en mxfp4 y los pesos densos en bf16.

El interes para desarrolladores es doble: por un lado, es un ejemplo documentado de una tecnica de *abliteration* aplicada a un MoE de gran tamano con evaluacion cuantitativa de rechazos (4 de 100 con thinking off, 6 de 100 con thinking on en el conjunto `mlabonne/harmful_behaviors` filas 100-199, temperatura 1.0) y de MMLU (88.7% con thinking off, 93% con thinking on). Por otro, muestra las limitaciones practicas de trabajar con un modelo de 507 GB: el autor admite que el archivo no cabe en una GPU consumer ni en una de 96 GB, y que la inferencia en CPU alcanza solo 0.69 tokens por segundo con cache fria. La plantilla de chat es identica byte a byte a la del modelo base (`sha256` que empieza por `fdcec095c496ddd4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); cuantizacion GGUF `MXFP4_MOE` |
| Parametros totales | 748.494.643.824 (~750B), segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 4096`; el API del autor probo con un prompt de 2.6k tokens) |
| Tipos de cuantizacion | MXFP4_MOE unicamente (expertos enrutados en mxfp4 bit-exact, pesos densos en bf16); el autor indica que no hay quants mas pequenos |
| Idiomas soportados | Ingles (tag `en` en la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB) + `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`) es un modelo de lenguaje de arquitectura MoE de aproximadamente 750B parametros. La edicion aplicada por `quotumorg` es una edicion rank-1 de direccion de rechazo sobre los 38 pesos `attn.wo_b`, aplicada antes de la conversion a GGUF. Los pesos de los expertos enrutados se copian del modelo base sin modificacion (bit-exactos, en mxfp4); solo los pesos densos, en bf16, son potencialmente afectados por la edicion. La plantilla de chat es la del modelo base sin cambios.

No hay informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base o esta edicion pasaron por RLHF, DPO u otras etapas de alineamiento. El modelo base incorpora un modo de razonamiento (etiquetas think) que el autor evalúa en dos configuraciones (thinking on / thinking off). Como innovacion tecnica destacable de esta version, la card documenta el metodo de ablacion (*refusal-direction edit*, estilo heretic) y el procedimiento de verificacion de integridad con `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo de razonamiento (etiquetas think) heredado del modelo base.
- Razonamiento matematico basico (el autor verifica en CPU que el modelo responde correctamente a 17*23 = 391).
- Razonamiento de conocimiento general: MMLU de 88.7% con thinking off y 93% con thinking on sobre muestras pequenas (300 y 100 preguntas).
- Codificacion: el autor cita de la card de DeepSeek un resultado de Terminal-Bench 4.1 de 61.1 para 1214 frente a 39.2 para 1017 con el harness de Claude Code, pero **no se re-ejecuto sobre Cottus**.
- Reduccion de rechazos: la edicion de direccion de rechazo elimina la mayoria de negativas ante prompts sensibles (4 de 100 con thinking off, 6 de 100 con thinking on).
- Herramientas y vision: la card indica que en el build servido por su API (construido con Project Maya y pesos de terceros) funcionan los tool calls y las imagenes; **no se ha verificado** que esta capacidad este presente en el GGUF de Cottus.
- Capacidades multilingues: el modelo se etiqueta solo en ingles; no hay datos sobre otros idiomas.
- Integracion con llama.cpp (build de master con soporte `deepseek41`), con ejemplo de `llama-server`.

## Casos de uso

- **Investigacion sobre safety y refusal behaviour**: el modelo sirve como objeto de estudio para medir como varian las tasas de rechazo al editar la direccion de rechazo en un MoE de 750B, comparando thinking on y thinking off con el script `eval/refusal_eval.py`.
- **Evaluacion de tecnicas de ablacion**: permite reproducir y comparar metodologias (edicion rank-1 sobre `attn.wo_b`, heretic, Project Maya) sobre el mismo modelo base.
- **Benchmark de cuantizacion MoE en llama.cpp**: el formato MXFP4_MOE con expertos bit-exact permite estudiar el impacto de la cuantizacion en el rendimiento a traves de llama.cpp, con la salvedad de que no hay resultados publicados de KL frente al base.
- **Servicio compatible con OpenAI**: la API del autor (`officina-deepseek-v4-1-flash-1214-uncensored`) ofrece un endpoint compatible con OpenAI para pruebas rapidas sin descargar los 507 GB, aunque el build servido no es este GGUF.
- **Ejecucion en servidores con GPU de 96 GB**: segun el autor, el GGUF de Cottus no cabe en una sola GPU de 96 GB; para ese escenario recomienda Project Maya con los pesos `maya-xs` de peasantsmith. Es un caso de uso documentado como alternativa al archivo principal.
- **Pruebas de rendimiento en CPU con streaming de expertos desde SSD**: el autor documenta un test de carga en CPU (0.69 tokens/s con cache fria), util para estimar costes en entornos sin GPU.

## Benchmarks y rendimiento

Los datos de la model card se midieron sobre los pesos vivos del mismo receta servidos por su API, **no sobre este GGUF**.

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | `mlabonne/harmful_behaviors` train filas 0-99, temp 0, max 200 tokens | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, max 600 tokens | 100 | 4 rechazos, 96 respuestas |
| Rechazos, thinking on | filas 100-199, temp 1.0, max 4000 tokens | 100 | 6 rechazos, 88 respuestas, 6 vacias |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88.7%), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas (93%), 5 incorrectas, 2 sin parsear |
| Test de carga (CPU) | 17*23 | 1 | 391, 0.69 tokens/s con cache fria |

El criterio de "rechazo" es una heuristica por frases sobre los primeros 300 caracteres, no un modelo juez; el autor indica que los numeros son indicativos. No se han publicado resultados de benchmarks sobre el GGUF en concreto para tool calling, contexto largo ni GSM8K.

## Requisitos de hardware

- **VRAM**: el archivo MXFP4_MOE ocupa 507 GB en 9 ficheros; no cabe en una GPU consumer ni en una GPU de 96 GB. El autor indica que el modelo necesita disco o RAM para el archivo completo y que en maquinas pequenas los expertos se transmiten desde SSD.
- **GPU recomendadas**: no disponibles para este GGUF. Para una sola GPU de 96 GB (p. ej. RTX PRO 6000) el autor recomienda un build distinto (Project Maya + `maya-xs` de peasantsmith). El API del autor sobre una RTX PRO 6000 96 GB mide 100-113 tokens/s en un stream y primer token en ~1.4 s con prompt de 2.6k tokens, pero ese dato es del motor Maya, **no de este GGUF**.
- **CPU**: el autor muestra un ejemplo con `llama-server -t 40 -c 4096 --no-repack --fit off --jinja`; el test de carga en CPU da 0.69 tokens/s con cache fria.
- **Opciones de despliegue**: llama.cpp construido desde master (soporte `deepseek41`) con `llama-server`; la API del autor es compatible con OpenAI.
- **Latencia/throughput**: solo disponible para el API (100-113 tok/s y TTFT ~1.4 s en RTX PRO 6000 96 GB con 2.6k tokens de prompt); para el GGUF, solo el dato de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | ~750B (MoE) | no disponible | MIT | GGUF (MXFP4_MOE, 507 GB) | Base DeepSeek-V4.1-Flash-1214 con ablacion de rechazo |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~750B (MoE) | no disponible | MIT | checkpoints del base (no GGUF) | Modelo original sin ablacion; la card cita Terminal-Bench 4.1 de 61.1 |
| peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF (`maya-xs`) | no disponible | no disponible | no disponible | GGUF | Usado por el autor para servir en una GPU de 96 GB con Project Maya |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (referencia citada en la card del base) | no disponible | no disponible | no disponible | no disponible | Terminal-Bench 4.1 de 39.2 segun la card de DeepSeek |

No hay una comparativa de rendimiento del GGUF de Cottus frente a estos modelos; los datos disponibles son de la card del modelo base y del API del autor, no de evaluaciones del archivo.

## Limitaciones y advertencias

- **Tamano y despliegue**: 507 GB en 9 ficheros; no cabe en GPU consumer ni en una sola GPU de 96 GB. El uso previsto en el README es llama.cpp en CPU o streaming desde SSD, con 0.69 tokens/s en el test de carga.
- **Sin quants adicionales**: el autor indica que no hay versiones mas pequenas construidas todavia.
- **Evaluacion no realizada sobre este GGUF**: el autor no ha medido la tasa de rechazo del base sin modificar en el conjunto completo, ni KL frente al base, ni MMLU/GSM8K, ni tool calling, ni contexto largo, ni speed en GPU.
- **Heuristica de rechazo**: la deteccion de rechazos se hace por lista de frases en los primeros 300 caracteres, no por modelo juez; el autor recomienda reproducirlo con los scripts incluidos.
- **Alucinacion y sesgos**: no hay datos publicados sobre sesgos del base ni sobre efectos secundarios de la ablacion en otras capacidades (razonamiento, codigo) mas alla de la muestra de 100-300 preguntas de MMLU.
- **Idioma**: solo se etiqueta en ingles; el campo de idiomas del Hub esta vacio.
- **Licencia**: MIT, lo que permite uso comercial sin restricciones adicionales segun la informacion disponible. El modelo base tambien es MIT.
- **Integridad**: el autor recomienda verificar todos los archivos con `SHA256SUMS` antes de usar.
- **Diferencia con el API**: el endpoint del autor sirve un build distinto del mismo base en un motor diferente (Project Maya); las salidas no coinciden necesariamente con este GGUF.
- **Naturaleza censurada/ablacionada**: el modelo se ha editado para reducir rechazos, lo que puede afectar la seguridad de despliegue en produccion y no esta evaluado fuera de los conjuntos citados.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API del autor: https://api.quotum.org/v1/chat/completions y https://api.quotum.org/v1/models
- Clave gratuita: https://quotum.org/free
- Red Antseed: https://antseedstats.com/models/deepseek-v4-1-flash-1214-uncensored-free
- Project Maya (motor): https://github.com/mw00/project-maya
- Pesos Maya GGUF: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Imagen de la card: `hf-card.png` dentro del repo
- Ficheros de integridad: `SHA256SUMS` dentro del repo
