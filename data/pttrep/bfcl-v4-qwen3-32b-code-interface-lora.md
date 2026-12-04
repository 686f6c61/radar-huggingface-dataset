# PTTREP/bfcl-v4-qwen3-32b-code-interface-lora

## Resumen

El repositorio `PTTREP/bfcl-v4-qwen3-32b-code-interface-lora` contiene un adaptador LoRA de PEFT, no un modelo completo. Se aplica sobre Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`) para una tarea muy concreta: dado un request de un solo turno del benchmark BFCL V4 junto con la documentacion de las herramientas candidatas, generar una unica llamada a herramienta en JSON con nombre y argumentos. Lo publica el usuario PTTREP como material de experimentacion reproducible, no como modelo de proposito general.

El interes tecnico esta en el protocolo de entrenamiento: el autor reescribe la documentacion de herramientas en cuatro formas distintas y este adaptador corresponde a la forma "Interface CODE". El conjunto de entrenamiento son 400 ejemplos personalizados de BFCL de un solo turno (categorias `simple_python`, `multiple`, `live_simple` y `live_multiple`) con 549 definiciones de herramienta unicas, y no es el split oficial del leaderboard de BFCL. El adaptador pesa 0,5 GB y se distribuye bajo licencia Apache 2.0.

La relevancia es acotada y honesta: el autor reporta que en un test held-out de 800 preguntas el adaptador selecciona el nombre de herramienta correcto en 794 casos y supera el checker de llamada completa de BFCL en 708, frente a 714 del modelo base sin adaptar. Es decir, el adaptador mejora la seleccion de herramienta pero no supera al base en la validacion completa de la llamada, y el propio autor advierte que se trata de un unico split y una unica semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-32B |
| Parametros totales | no disponible (el adaptador ocupa 0,5 GB; el base Qwen3-32B tiene 32 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-32B; el autor no la especifica) |
| Tipos de cuantizacion | el adaptador se entrena con base cargada en 4-bit NF4; el adaptador en si se guarda en safetensors (bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado a todas las proyecciones lineales del Qwen3-32B. El base se carga en 4-bit NF4 durante el entrenamiento, con learning rate 1e-4, 3 epochs y semilla 42, sobre 400 ejemplos por forma de documentacion. La tarea es de generacion de una unica llamada a herramienta en JSON, emitida dentro de etiquetas `tool_call`, con el modo de razonamiento (thinking) desactivado.

La innovacion metodologica es la reescritura de la documentacion de herramientas: el autor define cuatro formas de presentar la documentacion (una de ellas, "Interface CODE") y entrena un adaptador por forma para comparar como afecta el formato de la documentacion al rendimiento en tool calling. El pipeline de reescritura y los prompts exactos estan publicados en el repositorio de GitHub del autor. El adaptador subido es byte-identico al checkpoint de entrenamiento (SHA-256 `6804f062009279ce179f6effdcd112c8ae7059dca1ca6c9f43e16fd52510aa50`); solo se sustituyo la ruta local del base por el ID publico en `adapter_config.json`.

## Capacidades

- Generacion de llamadas a herramienta en JSON canonico (nombre + argumentos) a partir de un request y la documentacion de herramientas candidatas.
- Seleccion de herramienta entre un conjunto de candidatas (hasta 549 definiciones vistas en entrenamiento).
- Tool calling de un solo turno, sin razonamiento explicito (thinking desactivado por protocolo).
- Especializado en las categorias BFCL `simple_python`, `multiple`, `live_simple` y `live_multiple`.
- No esta entrenado para conversacion multi-turno, agentes multi-paso, codigo general, matematicas ni vision.
- Capacidades multilingues: no documentadas; el entrenamiento se hizo sobre ejemplos BFCL, predominantemente en ingles.

## Casos de uso

- Evaluacion de formatos de documentacion de herramientas: el adaptador sirve para medir como afecta reescribir la documentacion (forma "Interface CODE") al acierto en tool calling frente al base, en un pipeline de investigacion controlado.
- Router de herramientas en produccion con documentacion compacta: si el sistema expone herramientas con firmas tipo codigo, el adaptador puede generar la llamada JSON directamente, aunque conviene validar contra el base en el dominio propio.
- Generacion de datos sinteticos de tool calling: usar el adaptador para producir pares request-llamada que alimenten otros entrenamientos o tests.
- Reproduccion de experimentos BFCL: el protocolo, los prompts y el codigo de evaluacion estan publicados, lo que permite replicar los numeros reportados.
- Baseline de comparacion en investigacion de PEFT: sirve como referencia de LoRA rango 16 sobre Qwen3-32B para tareas de function calling.
- Prototipado de asistentes con function calling en un dominio acotado: util si las herramientas del sistema se pueden describir con firmas compactas y el flujo es de un solo turno.

## Benchmarks y rendimiento

| Metrica (test held-out STRUCT, 800 preguntas) | Adaptador LoRA | Qwen3-32B base |
|---|---|---|
| Acierto en seleccion de nombre de herramienta | 794/800 | no disponible |
| Acierto en checker de llamada completa BFCL | 708/800 | 714/800 |

Los datos provienen de un unico split y una unica semilla de entrenamiento, segun advierte el propio autor. No se han publicado resultados en el leaderboard oficial de BFCL ni en otros benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador solo ocupa 0,5 GB, pero requiere cargar el base Qwen3-32B completo para inferencia.
- VRAM estimada para el base en bf16: en torno a 64 GB; en 4-bit NF4 (como en el entrenamiento): en torno a 18-20 GB mas overhead.
- GPU recomendadas: A100 80 GB o H100 para bf16; una RTX 4090 (24 GB) puede servir con cuantizacion 4-bit del base.
- Despliegue: transformers + peft (protocolo del autor); vLLM y TGI admiten adaptadores LoRA, pero el formato de prompt y las etiquetas `tool_call` deben respetarse para reproducir los resultados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3-32B) | 32B (base) + LoRA r16 | no disponible | Tool calling BFCL, forma Interface CODE | Apache 2.0 |
| Qwen/Qwen3-32B (base) | 32B | no disponible en esta ficha | Proposito general, tool calling nativo | Apache 2.0 |
| Otros adaptadores BFCL V4 del mismo autor (otras formas de documentacion) | 32B (base) + LoRA r16 | no disponible | Misma tarea, distinto formato de documentacion | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el base Qwen3-32B en la revision exacta indicada no funciona; mezclar revisiones puede degradar resultados.
- El autor advierte explicitamente que los numeros provienen de un unico split y una unica semilla y no establecen una mejora general.
- El adaptador no supera al base en el checker de llamada completa (708 frente a 714), solo en seleccion de herramienta.
- Entrenado solo con tool calling de un solo turno; no cubre agentes multi-paso ni conversacion multi-turno.
- Riesgo de alucinacion en nombres de herramienta o argumentos fuera de las 549 definiciones vistas; requiere validacion en produccion.
- Idiomas soportados no documentados; el entrenamiento es predominantemente en ingles.
- Sesgos: no documentados por el autor.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del base Qwen3-32B para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-code-interface-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pipeline de reescritura y prompts: https://github.com/zhenwu0831/PTTREP/tree/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite
- Codigo de evaluacion: https://github.com/zhenwu0831/PTTREP/blob/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite/scripts/eval_tool_selection_struct.py
