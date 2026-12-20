# QinEmPeRoR93/nassila-sanad-9b

## Resumen

Nassila Sanad 9B es un ajuste fino (checkpoint FT-6) del modelo Qwen/Qwen3.5-9B, publicado por el usuario QinEmPeRoR93, orientado a una tarea muy concreta: grounding de afirmaciones (claim grounding) sobre texto completo. Dado un pasaje de un manuscrito y una serie de extractos de fuentes, el modelo devuelve un objeto JSON estructurado con las afirmaciones extraidas, un veredicto por afirmacion (supported, parcial, no soportado), citas textuales literales de la fuente y una justificacion. La decision final de aceptar o rechazar ("ship verdict") no la toma el modelo, sino un verificador determinista de la aplicacion Nassila.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones desde Q2_K (3,6 GB) hasta Q8_0 (8,9 GB), y dispone de variantes con cabeza MTP (multi-token prediction) para decodificacion especulativa en llama-server. El checkpoint FT-6 se entreno con QLoRA sobre el conjunto `l3_grounding_train_v119.jsonl`, con foco en la division de afirmaciones atomicas y multi-claim.

Es relevante ahora porque representa un caso de uso muy especializado (verificacion academica de citas y afirmaciones) empaquetado para ejecucion local en GPU de consumo, con una licencia Apache 2.0 permisiva. No obstante, la propia model card lo marca como "superseded (legacy English-only)": el autor recomienda para trabajo nuevo el modelo bilingue `nassila-sanad-7b` (FT-7L / v131, ingles y arabe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), con cabeza MTP opcional para decodificacion especulativa |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (en dos familias: default sin MTP y MTP) |
| Idiomas soportados | Ingles (entrenamiento y evaluacion); el tag de Hub incluye `ar` pero la model card indica que el arabe L3 no esta reclamado en este checkpoint |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 189,1 GB con todos los ficheros cuantizados |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | QLoRA sobre `l3_grounding_train_v119.jsonl` (checkpoint FT-6) |
| Estado | Superseded / legacy (sustituido por nassila-sanad-7b) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parametros. Sobre ese tronco, el autor aplico un ajuste QLoRA (cuantizacion de 4 bits durante el entrenamiento con adaptadores de bajo rango) usando el dataset `l3_grounding_train_v119.jsonl`, cuyo contenido no se detalla en la informacion disponible. El checkpoint FT-6 se centro especificamente en la division de afirmaciones atomicas y multi-claim, porque el gold de FT-5 contenia casi siempre una sola afirmacion por fila.

Una innovacion tecnica destacable es la inclusion de una cabeza MTP (multi-token prediction) real heredada de Qwen3.5, que permite decodificacion especulativa en `llama-server` mediante `--spec-type draft-mtp`. Los ficheros de la familia "default" se convirtieron con `--no-mtp` para eliminar el bloque MTP fantasma y maximizar la compatibilidad con versiones antiguas de llama.cpp, mientras que la familia MTP conserva la cabeza real y requiere una version reciente de llama.cpp.

Qwen3.5 piensa por defecto (emite una traza de razonamiento antes de la respuesta). Para obtener JSON limpio y evitar truncamientos, la model card exige usar una plantilla de chat especifica (`qwen3.5-no-thinking.jinja`) que desactiva el modo thinking, junto con `max_tokens: 2048` y un post-procesado en la aplicacion (`stripQwenThinkingTraces`). No se han publicado detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Grounding de afirmaciones sobre texto completo: extrae afirmaciones de un pasaje y las contrasta con extractos de fuentes.
- Salida estructurada en JSON con campos `claims` (claim, verdict, sourceQuotes, rationale, hasNumericClaim) y `overallVerdict`.
- Extraccion de citas textuales literales (verbatim quotes) de las fuentes proporcionadas.
- Division de afirmaciones atomicas y multi-claim en una misma fila.
- Razonamiento y generacion de texto general, heredados del modelo base Qwen3.5-9B.
- Modo thinking nativo de Qwen3.5, aunque la model card recomienda desactivarlo para esta tarea mediante plantilla de chat.
- Decodificacion especulativa mediante cabeza MTP en llama-server (variantes `-mtp-`).
- Capacidades multilingues limitadas: entrenamiento y evaluacion solo en ingles en este checkpoint (el arabe no esta reclamado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de citas academicas: el modelo recibe un parrafo de un manuscrito y los extractos de las fuentes citadas, y devuelve un JSON con cada afirmacion, su veredicto y las citas literales que la respaldan. Es adecuado porque su entrenamiento se centro precisamente en grounding de afirmaciones y porque el verificador determinista de Nassila se encarga de la decision final.
- Revision editorial asistida: integrado en un flujo de revision de articulos, permite detectar afirmaciones sin respaldo en las fuentes antes de publicar, con trazabilidad mediante `sourceQuotes`.
- Auditoria de trabajos de investigacion: para revisar tesis o informes tecnicos, el modelo descompone parrafos densos en afirmaciones atomicas y marca cuales carecen de soporte documental.
- Pipeline local de verificacion sin conexion: al distribuirse en GGUF Q4_K_M (5,2 GB), puede ejecutarse en un portatil con GPU de 8 GB o incluso en CPU con 12 GB de RAM, lo que permite procesar documentos confidenciales sin enviarlos a la nube.
- Extraccion estructurada de afirmaciones para bases de datos: el JSON de salida encaja directamente en un pipeline que almacene claims y veredictos en una base de datos para analisis posterior (por ejemplo, `hasNumericClaim` para filtrar afirmaciones numericas).
- Servicio de inferencia con decodificacion especulativa: desplegando la variante `mtp-q4_k_m.gguf` en `llama-server` con `--spec-type draft-mtp`, se reduce la latencia de generacion para lotes grandes de verificaciones.
- Prototipado de sistemas RAG con verificacion: el modelo puede actuar como capa de comprobacion de que las respuestas generadas por otro LLM estan respaldadas por los documentos recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que el checkpoint FT-6 se evaluo en ingles, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de metricas especificas de grounding (precision, recall o exactitud de veredictos).

## Requisitos de hardware

- VRAM estimada para inferencia (familia default, sin MTP):
  - Q2_K (3,6 GB): cabe en GPU de 4 GB de VRAM o 8 GB de RAM.
  - Q3_K_M (4,3 GB): cabe en GPU de 6 GB de VRAM o 8 GB de RAM.
  - Q4_K_M (5,2 GB): recomendado; cabe en GPU de 8 GB de VRAM o 12 GB de RAM.
  - Q5_K_M (6,0 GB): GPU de 8 GB de VRAM o 16 GB de RAM.
  - Q6_K (6,9 GB): GPU de 10 GB o mas de VRAM.
  - Q8_0 (8,9 GB): GPU de 12 GB o mas de VRAM.
- VRAM estimada para la familia MTP (ligeramente mayor): Q2_K 3,9 GB, Q3_K_M 4,7 GB, Q4_K_M 5,8 GB, Q5_K_M 6,6 GB, Q6_K 7,6 GB, Q8_0 9,8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por los tamanos, encaja en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100, aunque el caso de uso apunta a GPU de consumo.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB (Q4_K_M) hasta 12 GB (Q8_0).
- Opciones de despliegue: `llama.cpp` (binario `llama-server`) con `--jinja` y la plantilla `qwen3.5-no-thinking.jinja`; integracion con la aplicacion Nassila (2.0.x–2.1.x para este checkpoint); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card indica que las variantes MTP permiten decodificacion especulativa con `--spec-type draft-mtp`, pero no aporta cifras de tokens por segundo.
- Contexto de ejecucion recomendado en los ejemplos: `--ctx-size 8192 --n-gpu-layers 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Nassila Sanad 9B (FT-6) | ~8,95B | 8192 | Grounding de afirmaciones, solo ingles | Apache 2.0 | Superseded / legacy |
| Nassila Sanad 7B (FT-7L / v131) | no disponible | no disponible | Grounding bilingue ingles + arabe | Apache 2.0 | Recomendado por el autor |
| Nassila Sanad 4B | no disponible | no disponible | Grounding (era abstracta, legacy) | Apache 2.0 | Retirado |
| Nassila Sanad 12B | no disponible | no disponible | Grounding (era abstracta, legacy) | Apache 2.0 | Retirado |
| Nassila Sanad E4B | no disponible | no disponible | Grounding (era abstracta, legacy) | Apache 2.0 | Retirado |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | Modelo generalista | no disponible | Base del ajuste |

La model card recomienda explicitamente usar `nassila-sanad-7b` (Q6_K por defecto) para trabajo nuevo, ya que el 9B FT-6 es solo ingles y esta marcado como superseded. Los modelos 4B, 12B y E4B pertenecen a una "era abstracta" retirada y solo se conservan por compatibilidad.

## Limitaciones y advertencias

- Checkpoint legacy y superseded: el autor recomienda no usarlo para trabajo nuevo y migrar a `nassila-sanad-7b`.
- Solo ingles: el entrenamiento y la evaluacion se hicieron unicamente en ingles; el arabe no esta reclamado en este checkpoint pese al tag `ar` en el Hub.
- Dependencia de plantilla de chat: sin `qwen3.5-no-thinking.jinja`, el modelo emite una traza de razonamiento (etiquetas think) y el JSON suele truncarse.
- El veredicto final no lo da el modelo: la model card insiste en que la decision de aceptar ("ship verdict") corresponde al verificador determinista de Nassila, no al modelo; no debe confiarse en la salida del modelo como decision final.
- Riesgo de alucinacion: como cualquier LLM, puede generar citas o justificaciones que no aparezcan literalmente en las fuentes; el campo `sourceQuotes` debe validarse contra los extractos originales.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia, que no se detalla en la informacion disponible y conviene verificar antes de uso comercial.
- Contexto limitado a 8192 tokens en los ejemplos: pasajes y fuentes muy largos pueden requerir troceado.
- Repo de 189,1 GB: incluye todas las cuantizaciones y variantes; descargar solo el fichero GGUF necesario.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en grounding debe validarse en el dominio concreto de uso.
- Requiere una version reciente de llama.cpp para las variantes MTP; las variantes default son compatibles con versiones antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo recomendado (bilingue): https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Modelos legacy retirados: https://huggingface.co/QinEmPeRoR93/nassila-sanad-4b, https://huggingface.co/QinEmPeRoR93/nassila-sanad-12b, https://huggingface.co/QinEmPeRoR93/nassila-sanad-e4b
- Repositorio de la aplicacion Nassila: https://github.com/jamalesam93/Nassila
- Guia de configuracion de Nassila Sanad: https://nassila-web.vercel.app/
