# sulabhkatiyar/SysOne-Micro-v1

## Resumen

SysOne-Micro-v1 es un encoder de 68,9 millones de parametros desarrollado por sulabhkatiyar, afinado a partir de `jhu-clsp/ettin-encoder-68m`. No es un modelo generativo: es un clasificador de decisiones tipadas que, dado un texto, una pregunta y un conjunto de opciones, devuelve una probabilidad calibrada para cada opcion. Esta disenado para las decisiones que ocurren dentro de aplicaciones de desarrollo: enrutamiento de herramientas y funciones, deteccion de intenciones, filtrado de phishing, verificacion de RAG y guardarrailes.

Su relevancia actual reside en su coste de ejecucion: con menos de 70 millones de parametros y 8k tokens de contexto, puede correr en CPU o en una GPU modesta, lo que permite usarlo como primer filtro barato antes de invocar un modelo grande. La model card reporta latencias de decenas de milisegundos en una GPU de portatil (RTX 2070 Max-Q) y un rendimiento util en tareas de seleccion de herramientas y recuperacion.

El modelo se distribuye con un paquete Python propio (`sysone_micro`) que sustituye a `transformers`; no es compatible con `AutoModel`. Esta orientado exclusivamente al ingles y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68.937.219 (68,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (operativo por defecto: 7.999 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-68m`, un encoder transformer de la familia Ettin. Sobre esa base se ha afinado para una tarea concreta: responder preguntas tipadas sobre un texto. La entrada combina un estado (texto, conversacion o lista de herramientas), una o varias preguntas con tipo y criterios, y un conjunto de opciones; la salida es una distribucion de probabilidad sobre las opciones, sin generacion de texto.

El entrenamiento se realizo con el denominado formato de entrada `a2p` (el que usa el motor por defecto): las preguntas polares de dos opciones se reformulan como yes/no y se remapean a las opciones originales; en el resto de preguntas multiple-choice se ocultan las claves y solo se muestran las descripciones. Parte de los datos de entrenamiento del Decision Index se renderizaron con este mismo formato. El modelo incluye un fichero `calibration.json` con temperaturas para las modalidades choice, yes/no y score, que afectan a las probabilidades pero no a la opcion elegida. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto con salida tipada: devuelve una probabilidad por opcion, no texto libre.
- Enrutamiento de herramientas y funciones: seleccionar la herramienta correcta para una peticion o decidir que no aplica ninguna.
- Deteccion de intenciones y fuera de alcance: intenciones de soporte y banca, filtrado de temas no relacionados, enrutamiento de quejas.
- Deteccion de phishing y estafas: decidir si un correo es un intento de phishing y de que tipo.
- Verificacion de RAG: decidir si una respuesta esta fundamentada en los pasajes recuperados, si una afirmacion esta respaldada y entailment en contexto largo.
- Guardarrailes: deteccion de inyeccion de prompt, jailbreak, PII y moderacion como primer filtro de bajo coste.
- Decisiones de conocimiento y dominio: clasificacion de texto medico, financiero y legal.
- Capacidades multilingues: no disponibles (solo ingles).
- Soporte de agentes multi-paso: indirecto, mediante decisiones de enrutamiento y verificacion que un orquestador puede encadenar.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el mensaje del usuario y el catalogo de funciones disponibles, el modelo puntua cada herramienta y permite al orquestador elegir la correcta o decidir que ninguna aplica, con una latencia de decenas de milisegundos que no penaliza el bucle del agente.
- Filtro de guardarrail previo a un LLM grande: clasificar cada peticion como inyeccion de prompt, jailbreak, PII o contenido a moderar antes de invocar el modelo generativo, reduciendo coste y superficie de ataque.
- Verificacion de fidelidad en RAG: comprobar si la respuesta generada esta respaldada por los pasajes recuperados y descartar o marcar respuestas no fundamentadas antes de mostrarselas al usuario.
- Deteccion de phishing en correo entrante: clasificar un email como intento de phishing y su tipologia, integrado en un pipeline de seguridad como primer nivel de triaje.
- Enrutamiento de tickets de soporte: asignar quejas e incidencias a la cola o equipo correcto, incluyendo la deteccion de mensajes fuera de alcance que deben descartarse.
- Clasificacion de dominio en documentos: etiquetar texto medico, financiero o legal en pipelines de ingestion, aprovechando su contexto de 8k tokens para documentos de tamano medio.
- Seleccion de tipo de commit o relevancia de busqueda: tareas de clasificacion estructurada dentro de herramientas de desarrollo y motores de busqueda internos.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | Notas |
|---|---:|---|
| Decision Index 0.3, indice publico | 36,71 | 140.178 peticiones, kit `25c6ec7` |
| Decision Index 0.3, indice bruto | 52,12 | |
| Area de herramientas | 58,52 | seleccion de funciones y herramientas |
| Area de conocimiento | 12,98 | |
| Area de lenguaje | 31,74 | |
| Area de recuperacion | 53,28 | |
| Panel de once tareas de desarrollo (media) | 0,7793 | inyeccion, PII, moderacion, fidelidad RAG, fuera de tema, enrutamiento (20 y 77 clases), enrutamiento de herramientas, enrutamiento de quejas, tipo de commit, relevancia de busqueda |
| API-Bank, exactitud bruta | 0,5472 | IC 95%: 0,5039-0,5925, n = 508 |
| Habilidad PhishNChips | 0,333 | |

Latencia medida por el autor en una RTX 2070 Max-Q (batch 1, 750 peticiones estratificadas tras 10 llamadas de calentamiento): mediana 24,16 ms, media 219,19 ms, p80 107,70 ms, p95 1.160,37 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (68,9 M de parametros, repo de 0,3 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor midio latencias en una RTX 2070 Max-Q. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en CPU.
- Opciones de despliegue: paquete propio `sysone_micro` (requiere torch, numpy, pydantic, tokenizers y safetensors; no requiere transformers). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 24,16 ms y p95 de 1.160,37 ms por peticion en RTX 2070 Max-Q con batch 1; el throughput depende del batching, no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| SysOne-Micro-v1 | 68,9 M | 8k | Clasificador de decisiones tipadas (encoder) | MIT |
| jhu-clsp/ettin-encoder-68m | 68 M | no disponible | Encoder base de proposito general | no disponible |
| Modelos generativos pequenos (p. ej. <1B) | 100 M-1 B | variable | Generacion de texto y clasificacion via prompting | variable |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos comparables en las mismas tareas, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Solo produce salidas tipadas: no genera texto.
- No es compatible con `AutoModel`; es obligatorio usar el paquete `sysone_micro`.
- Solo soporta ingles; las entradas en otros idiomas no estan cubiertas.
- Las entradas que superan el contexto (7.999 tokens por defecto) se rechazan, no se truncan.
- Las probabilidades calibradas se ajustaron en un split de desarrollo y pueden desviarse en dominios nuevos.
- El modelo no sustituye la revision humana.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al no generar texto, el riesgo de alucinacion se limita a clasificaciones erroneas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `jhu-clsp/ettin-encoder-68m`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1
- Dataset de resultados: https://huggingface.co/datasets/sulabhkatiyar/SysOne-Micro-v1-decision-index
- Codigo del paquete: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1/tree/main/package
- Dependencia decision-index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
