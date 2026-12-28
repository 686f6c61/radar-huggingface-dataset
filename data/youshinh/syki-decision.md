# youshinh/syki-decision

## Resumen

syki-decision es un modelo de enrutamiento de decisiones (decision router) para texto, desarrollado por youshinh y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito no es generar prosa, sino leer una peticion del usuario junto con contexto ligero de interfaz (texto seleccionado, fichero activo, estado del panel lateral y correcciones recientes) y emitir un unico token de eleccion (`0-9`, `A-F`) en aproximadamente 60 ms sobre CPU. Forma parte del proyecto syki, una aplicacion de escritorio local y offline.

La version v2 se deriva de Qwen/Qwen3-0.6B: se recorta el vocabulario a 24.576 tokens con cierre estricto de merges BPE y se poda por sensibilidad de capas de 28 a 16 capas, quedando en 276,86 millones de parametros, destilados desde el profesor de 28 capas sobre 17.246 ejemplos de enrutamiento en japones e ingles. La version v1.2, de 116,05 millones de parametros, se basa en google/functiongemma-270m-it. El repositorio ocupa 0,4 GB y el modelo se distribuye en formato GGUF cuantizado Q4_K_M.

Es relevante porque propone un patron distinto al de los LLM conversacionales: un modelo minusculo, ejecutable en CPU sin GPU, que resuelve tres tareas de enrutamiento (8 vias de intencion de escritorio, clasificacion de seguridad de comandos CLI en 3 vias y clasificacion zero-shot con hasta 16 opciones dinamicas) con latencias de decenas de milisegundos y sin salida a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (v2: 16 capas, vocabulario de 24.576 tokens) / FunctionGemma 270M (v1.2) |
| Parametros totales | v2: 276,86 M; v1.2: 116,05 M (metadatos del Hub: 116.054.656 para los pesos publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (con `imatrix` en v2); no se documentan otras |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | google/functiongemma-270m-it y Qwen/Qwen3-0.6B |
| Pipeline declarado | token-classification |
| Tamano del repositorio | 0,4 GB (GGUF v2 Q4_K_M: 163,88 MiB / 171.840.224 B; v1.2: 81,66 MiB) |
| Descargas / likes | 4.055 descargas, 1 like |

## Arquitectura y entrenamiento

syki-decision v2 parte de Qwen/Qwen3-0.6B (28 capas). El proceso de derivacion consiste en un recorte de vocabulario a 24.576 tokens manteniendo cierre estricto de merges BPE, una poda por sensibilidad de capas que reduce la profundidad de 28 a 16 capas (276,86 M de parametros) y una destilacion de conocimiento desde el profesor de 28 capas sobre 17.246 ejemplos de enrutamiento en japones e ingles. Finalmente se cuantiza a Q4_K_M con `imatrix`. La version v1.2, de 116,05 M de parametros, se construyo sobre google/functiongemma-270m-it.

El modelo no genera texto libre: recibe un prompt estructurado con la etiqueta `<DECIDE>`, un bloque `[CHOICES]` con las opciones numeradas o etiquetadas en hexadecimal, una linea `[UI]` con el estado de la interfaz (`src`, `sel`, `file`, `content`, `pane`, `agent`), bloques opcionales `[SEL]` (fragmento seleccionado) y `[H]` (correcciones recientes del usuario) y la consulta en `[Q]`, y responde con un unico token de eleccion. La salida se invoca en `/v1/completions` con `max_tokens: 1` y `temperature: 0.0`. El ajuste de fronteras de clasificacion se realiza editando las descripciones de `[CHOICES]` y los ejemplos de `[H]`, no mediante prompts de sistema en texto libre. Para clasificacion zero-shot se recomienda restringir la salida con una gramatica GBNF de un token (por ejemplo, `root ::= [0-3]`). La card no documenta tecnicas de RLHF ni DPO.

## Capacidades

- Enrutamiento de intencion en escritorio con 8 acciones integradas: `ask_ai` (consulta general y fallback), `edit_note` (reescritura, resumen, traduccion o formateo de texto seleccionado), `diagram` (diagramas Mermaid), `search_semantic` (busqueda por significado), `search_grep` (busqueda exacta de identificadores, nombres de fichero o codigos de error), `send_agent` (despacho a un agente de codigo o investigacion, con efecto lateral), `run_cli` (ejecucion de comandos o scripts, con efecto lateral) e `infographic` (tarjeta visual de resumen).
- Clasificacion de seguridad de comandos CLI en 3 vias: seguro, confirmar y bloquear.
- Clasificacion zero-shot personalizada con hasta 16 opciones dinamicas, codificadas como `0-9` y `A-F`.
- Uso de contexto de interfaz para desambiguar: estado de seleccion, fichero activo, contenido, panel lateral y agente activo.
- Aprendizaje de correcciones del usuario mediante el bloque `[H]` con ejemplos de reasignacion de etiquetas.
- Destilacion de enrutamiento en japones e ingles.
- Inferencia puramente local y offline sobre CPU, sin dependencia de red.
- Salida de un token, adecuada para constreñimiento via gramatica GBNF y para decisiones deterministas con temperatura 0.0.

## Casos de uso

- Enrutamiento de acciones en una aplicacion de escritorio: el modelo recibe la consulta del usuario y la linea `[UI]` y decide en un token si la peticion corresponde a consulta general, edicion de nota, diagrama, busqueda semantica, grep, despacho a agente, ejecucion de CLI o infografia. Es adecuado por su latencia P50 de 37,01 ms en CPU y por no requerir GPU.
- Clasificacion de seguridad de comandos antes de ejecutarlos: cada orden propuesta se etiqueta como segura, a confirmar o a bloquear, con el objetivo de evitar ejecuciones destructivas o no autorizadas en el flujo de `run_cli`. La suite interna reporta 60/60 en command safety y 0% de falsos positivos en la frontera de seleccion/CLI.
- Priorizacion de tickets o mensajes con etiquetas propias: usando la clasificacion zero-shot de hasta 16 opciones, se puede clasificar una consulta en categorias de negocio definidas ad-hoc (facturacion, reembolso, bug, peticion de funcionalidad, etc.) sin reentrenar, restringiendo la salida a la etiqueta con gramatica GBNF.
- Desambiguacion de busqueda en herramientas tipo notas o base de conocimiento: el modelo distingue entre busqueda por significado (`search_semantic`) y busqueda exacta de identificadores o codigos (`search_grep`) segun pistas como si hay seleccion o fichero activo, usando los campos `[UI]`.
- Prefiltrado de peticiones hacia agentes de codigo: decide si la peticion debe despacharse a un agente externo (`send_agent`), considerando el estado del panel de agente y el contexto de la seleccion, con recall del 100% sobre acciones de alto impacto segun la suite del autor.
- Enrutamiento en asistentes sobre documentos con correcciones iterativas: el bloque `[H]` permite incorporar reasignaciones previas del usuario (por ejemplo, una consulta que se clasifico como `run_cli` y se corrigio a `ask_ai`) para afinar la frontera sin tocar pesos.
- Ejecucion offline y con requisitos de privacidad: al residir completamente en local y no generar textos largos, es adecuado para entornos restringidos donde no se pueden enviar peticiones ni datos de interfaz a servidores externos.
- Evaluacion rapida en pipelines de CI local: el modelo cabe en ~100 MB de RAM segun el ejemplo de despliegue y permite ejecutar pruebas de enrutamiento en maquinas sin GPU.

## Benchmarks y rendimiento

| Metrica | v2 (Q4_K_M, 16L) | v1.2 (Q4_K_M) | Descripcion |
|---|---|---|---|
| Tamano del modelo | 163,88 MiB (171.840.224 B) | 81,66 MiB (85.622.720 B) | v2: 276,86 M de parametros; v1.2: 116,05 M |
| Latencia CPU P50 (`-ngl 0 -t 6`) | 37,01 ms | 59,41 ms | Suite Windows CPU-only con `llama.cpp b12818` |
| Latencia CPU P95 | 63,76 ms | 72,66 ms | Misma suite |
| Suite interna de 600 items | 97,17% (583/600) | 87,50% (525/600) | v2: Zero-Shot 100/100, Command Safety 60/60, Hard15 15/15 |
| Recall de efectos laterales | 100,0% (72/72) | 100,0% (72/72) | Acciones de alto impacto: `send_agent`, `run_cli` |
| FPR de efectos laterales | 0,00% | 0,00% | Frontera seleccion/CLI 40/40, rechazo de efectos 40/40, contrafactual UI 50/50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores son evaluaciones internas del autor sobre enrutamiento.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el modelo GGUF Q4_K_M v2 ocupa 163,88 MiB en disco y el ejemplo de despliegue de `llama-server` indica aproximadamente 100 MB de RAM en CPU.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU y el ejemplo oficial usa `-ngl 0` (cero capas en GPU). Cualquier GPU que ejecute llama.cpp podria cargarlo, pero no hay recomendaciones publicadas.
- Compatibilidad con GPU de consumo: si, cabe sobradamente en cualquier GPU de consumo; no obstante, el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, compilacion b12818 en la suite del autor) y cualquier runtime compatible con GGUF. El ejemplo de arranque es:
  `llama-server -m syki-decision-v2-16l-Q4_K_M.gguf --host 127.0.0.1 --port 8083 -ngl 0 -t 6 -np 1 -c 2048`.
- Latencia y throughput estimados: P50 de 37,01 ms y P95 de 63,76 ms en CPU con 6 hilos (`-t 6`) para el v2; P50 de 59,41 ms y P95 de 72,66 ms para v1.2. La card menciona aproximadamente 60 ms en CPU en la descripcion general. El throughput no se publica, pero al ser de un solo token por peticion equivale a una decision por decenas de milisegundos.
- Consumo de memoria: 100 MB de RAM indicados en el ejemplo de despliegue; ventana de contexto de ejemplo `-c 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-decision v2 | 276,86 M (Q4_K_M: 163,88 MiB) | No disponible (ejemplo `-c 2048`) | Enrutador de 1 token, CPU, japones/ingles | Apache 2.0 | GGUF en Hugging Face (youshinh/syki-decision) |
| syki-decision v1.2 | 116,05 M (Q4_K_M: 81,66 MiB) | No disponible | Enrutador de 1 token sobre FunctionGemma 270M | Apache 2.0 | Misma familia/repositorio |
| Qwen/Qwen3-0.6B | 0,6 B | No disponible | LLM de proposito general | Apache 2.0 | Hugging Face |
| google/functiongemma-270m-it | 270 M | No disponible | Modelo ajustado para function calling | Terminos de Gemma (no Apache 2.0) | Hugging Face |

La comparativa se limita a los modelos base y a la version anterior de la misma familia, que son los unicos datos presentes en la informacion disponible. No se dispone de benchmarks comparativos con otros enrutadores de intencion ni con clasificadores dedicados.

## Limitaciones y advertencias

- El modelo no genera texto: solo emite un token de eleccion. Cualquier uso que requiera explicaciones o respuestas abiertas precisa combinarlo con otro modelo.
- Los benchmarks publicados son evaluaciones internas del autor (600 items) y no resultados estandar reproducibles externamente.
- La longitud de contexto no esta documentada de forma explicita; el ejemplo usa 2048 tokens y no se garantiza mas.
- Idiomas cubiertos: japones e ingles. El comportamiento en castellano u otros idiomas no esta documentado y es una limitacion seria para su uso en produccion en espanol.
- Licencia Apache 2.0 para el modelo publicado, pero al derivar de google/functiongemma-270m-it (v1.2) y Qwen/Qwen3-0.6B, conviene revisar las condiciones de los modelos base antes de redistribuir o modificar.
- Riesgo de clasificacion erronea en fronteras de intencion mal definidas: la card recomienda restringir la salida con gramatica GBNF y afinar las descripciones de `[CHOICES]`, lo que indica que la robustez depende del diseno del prompt.
- La salida de un token sin gramatica puede derivar en tokens fuera del rango esperado; es imprescindible constreñirla.
- Lasmetricas de recall y FPR de efectos laterales se refieren a la suite interna del autor; no hay validacion independiente.
- La cuantizacion solo se ofrece en Q4_K_M; no se documentan variantes de mayor precision ni impactos de cuantizacion sobre la precision de enrutamiento.
- El modelo esta pensado para integrarse en syki; fuera de ese proyecto el prompt debe construirse manualmente respetando el formato `<DECIDE>` con `[CHOICES]`, `[UI]`, `[Q]` y `[OUT]`.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/syki-decision
- README en japones: https://huggingface.co/youshinh/syki-decision/blob/main/README.ja.md
- Demo en vivo: https://huggingface.co/spaces/youshinh/syki-decision-demo
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Video de producto (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base FunctionGemma 270M: https://huggingface.co/google/functiongemma-270m-it
