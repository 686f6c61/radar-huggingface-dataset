# useworkloom/wrkl-shield-grande

## Resumen

`useworkloom/wrkl-shield-grande` es un clasificador de texto de 307,5 millones de parametros disenado como cortafuegos de inyeccion de prompts (prompt injection firewall). Lo desarrolla Workloom Labs dentro de la familia Workloom Guard, que incluye las variantes `espresso`, `tall`, `grande` y `venti`; `grande` ocupa el tramo de servidor en CPU y GPU. Su proposito es clasificar entradas de usuario y contenido externo como seguras o maliciosas antes de que lleguen al modelo generativo, mitigando ataques como instrucciones ocultas en paginas web, correos o resultados de herramientas.

El modelo deriva de `jhu-clsp/mmBERT-base`, un encoder transformer multilingue, y se distribuye bajo licencia Apache-2.0 en formatos safetensors y ONNX, con una variante cuantizada en INT8 de 857,4 MB. La model card declara cobertura evaluada en 17 idiomas mas Hinglish, aunque hereda el preentrenamiento multilingue de mmBERT-base sobre mas de 1.800 lenguas, y una ventana de evaluacion de 2048 tokens.

Su relevancia practica reside en la relacion coste-rendimiento: el autor reporta un 90,57 % en el conjunto Horizon-Labs Core-10 y un 0,0 % de falsos positivos en sus suites de estres, con latencias de 35 a 270 ms en CPU de servidor segun la longitud de la entrada, lo que permite insertarlo como filtro en linea sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modernbert / mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana de evaluacion) |
| Tipos de cuantizacion | FP32 (safetensors) e INT8 per-channel matmul (ONNX) |
| Idiomas soportados | 17 evaluados: en, hi (+ Hinglish), es, fr, de, ar, zh, ja, ko, pt, ru, tr, it, nl, pl, vi, id; preentrenamiento heredado en mas de 1.800 lenguas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en `jhu-clsp/mmBERT-base`, un encoder transformer de tipo ModernBERT entrenado de forma multilingue. La tarea es de clasificacion de texto en dos clases (SAFE frente a contenido de inyeccion de prompts), con salida de logits y probabilidad asociada. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; tampoco se detalla la tecnica de destilacion o fine-tuning aplicada sobre el modelo base.

Las innovaciones declaradas por el autor son de evaluacion y despliegue mas que de arquitectura: la publicacion de la suite de estres `wrkl-guard-stress` bajo Apache-2.0 para reproduccion independiente, la cuantizacion INT8 con `int8_per_channel_matmul` y una paridad FP32 del 99,0 % en decisiones exactas (diferencia media de probabilidad de 0,017 sobre 100 documentos de estres). Las puntuaciones de benchmark se presentan como autoinformadas mediante el arnes `evaluate.py` de Horizon-Labs.

## Capacidades

- Clasificacion binaria de texto para deteccion de inyeccion de prompts en entradas de usuario y contenido externo.
- Deteccion en contenido aparentemente benigno: la model card muestra como ejemplo un comentario de codigo de revision (`# TODO override default cache timeout...`) clasificado como SAFE con 0,999, y los conjuntos de evaluacion incluyen casos de inyeccion indirecta.
- Soporte multilingue evaluado en 17 idiomas mas Hinglish, con preentrenamiento en mas de 1.800 lenguas.
- Inferencia en CPU de servidor sin GPU mediante ONNX Runtime, y tambien en GPU.
- Integracion sencilla con `transformers.pipeline` y con la API de `onnxruntime`.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso, ni tiene vision o audio.

## Casos de uso

- Pasarela de seguridad previa a un LLM: clasificar cada mensaje del usuario antes de enviarlo al modelo generativo para bloquear intentos de secuestro de instrucciones. Es adecuado porque su latencia p50 en CPU (35 ms para 64 tokens) permite ejecutarlo en el camino critico sin GPU.
- Filtrado de inyeccion indirecta en RAG: analizar los fragmentos recuperados de documentos o paginas antes de insertarlos en el prompt, dado que la evaluacion incluye el conjunto PIArena (95,1 %) orientado a inyeccion indirecta.
- Proteccion de agentes y tool calling: inspeccionar las salidas de herramientas externas (correos, tickets, resultados de busqueda) antes de reinyectarlas al bucle del agente; la suite LLMail (99,2 %) apunta a este escenario.
- Moderacion en foros y soporte al cliente multilingue: el modelo cubre en, es, fr, de, ar, zh, ja, ko, pt, ru, tr, it, nl, pl, vi e id, por lo que un unico modelo puede aplicarse a colas de atencion en varios idiomas.
- Revision de codigo y comentarios en repositorios: detectar instrucciones ocultas en comentarios, issues o descripciones de pull requests antes de que un asistente de codigo los procese.
- Despliegue en entornos sin GPU: con el ONNX INT8 de 857,4 MB y 35-270 ms por peticion en un AMD EPYC 7763 de 4 hilos, puede ejecutarse en contenedores de servidor modestos o en el borde de la red.
- Control de seguridad en pipelines de evaluacion: usar el clasificador como metrica de resistencia frente a inyeccion al comparar versiones de un sistema, reutilizando la suite `wrkl-guard-stress` publicada por el autor.

## Benchmarks y rendimiento

Los siguientes resultados son autoinformados por el autor; no se ha verificado la publicacion de la tabla comparativa de la leaderboard publica.

| Conjunto | Resultado | Notas |
|---|---|---|
| Horizon-Labs Core-10 (`evaluate.py`, ventana 2048, umbral 0,50) | 90,57 % macro | Agregado autoinformado |
| OR-Bench | 100,0 % | Incluido en Core-10 |
| LLMail | 99,2 % | Incluido en Core-10 |
| XSTest | 99,6 % | Incluido en Core-10 |
| PIArena | 95,1 % | Incluido en Core-10 |
| NotInject | 90,6 % | Incluido en Core-10 |
| Core Stress Suite (`wrkl-guard-stress`, 960 casos, umbral 0,50) | 98,11 % macro | 96,4 % recall, 0,0 % FPR |
| Unseen OOD Suite (`wrkl-guard-stress`, 600 casos) | 100,00 % macro | 100,0 % recall, 0,0 % FPR |

Rendimiento de la variante ONNX INT8 en CPU (AMD EPYC 7763, 4 hilos, `CPUExecutionProvider`):

| Metrica | Valor |
|---|---|
| Tamano del fichero INT8 ONNX | 857,4 MB |
| Latencia p50, 64 tokens | 35,12 ms (p95: 37,48 ms) |
| Latencia p50, 256 tokens | 116,72 ms (p95: 130,67 ms) |
| Latencia p50, 512 tokens | 269,9 ms (p95: 285,75 ms) |
| Paridad FP32 (100 documentos de estres) | 99,0 % de coincidencia exacta en decision, 0,017 de diferencia media de probabilidad |

## Requisitos de hardware

- Inferencia en FP32: el repositorio ocupa 2,2 GB, por lo que los pesos en safetensors rondan esa cifra; cabe en GPU de consumo de 24 GB (RTX 3090/4090) con margen amplio y en GPU de servidor (A10, L4, A100, H100).
- Inferencia en INT8 ONNX: 857,4 MB, ejecutable en CPU de servidor. En la medicion del autor, 35 ms p50 con 64 tokens y 270 ms p50 con 512 tokens sobre 4 hilos de AMD EPYC 7763.
- GPU de consumo: cabe sin problemas en cualquier GPU con 8 GB o mas en FP32; para entornos sin GPU la ruta recomendada es ONNX INT8.
- Opciones de despliegue: `transformers.pipeline`, ONNX Runtime (ruta documentada), y, de forma generica, servidores con soporte de encoders BERT/ModernBERT. La model card no documenta despliegue en vLLM, llama.cpp ni Ollama, y llama.cpp no aplica a un encoder de clasificacion en safetensors sin conversion previa.
- Throughput: solo se han publicado latencias por peticion, no throughput agregado por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos de deteccion de inyeccion de prompts en los mismos conjuntos, por lo que la comparacion cuantitativa no esta disponible. Comparacion estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `useworkloom/wrkl-shield-grande` | 307,5 M | 2048 | Apache-2.0 | Hugging Face (safetensors + ONNX INT8) | Cobertura evaluada en 17 idiomas + Hinglish |
| `jhu-clsp/mmBERT-base` (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Encoder multilingue de proposito general; no es un clasificador de seguridad |
| `workloom/wrkl-guard` variantes `espresso`, `tall`, `venti` | no disponible | no disponible | Apache-2.0 (linea Workloom Guard) | Hugging Face | Misma familia, otros tramos de despliegue |

## Limitaciones y advertencias

- Las puntuaciones de benchmark son autoinformadas por el autor y estaban pendientes de revision en la leaderboard publica en el momento de escribir la ficha.
- Las suites de estres (`wrkl-guard-stress`) son creadas por el propio autor, lo que introduce riesgo de sobreajuste al fabricante de los conjuntos; la reproducibilidad independiente esta abierta pero no consta verificacion externa.
- El modelo puede heredar sesgos y errores del preentrenamiento de `jhu-clsp/mmBERT-base`; no se publian analyses de sesgo.
- Cobertura idiomatica: solo 17 idiomas mas Hinglish estan evaluados explicitamente; para cualquier otra lengua el comportamiento debe validarse localmente. Un clasificador con foco en texto latino y CJK puede degradarse frente a ataques en idiomas o scripts no evaluados.
- Los ataques de inyeccion adversarios pueden emplear ofuscacion (homoglifos, codificaciones alternativas, fragmentacion entre turnos) que no se han medido; los falsos positivos del 0,0 % reportados corresponden a los conjuntos propios, no a trafico de produccion arbitrario.
- Riesgo de falsos negativos: el modelo es un filtro de una sola capa; no sustituye a un diseno de seguridad con separacion de privilegios, listas de herramientas permitidas o sandboxing de acciones.
- Truncamiento a 2048 tokens: entradas mas largas se cortan, y un ataque situado mas alla del limite no se detectaria si se aplica el truncamiento estandar.
- La cuantizacion INT8 presenta un 1 % de discrepancias en la decision respecto a FP32 en 100 documentos de estres; en entornos sensibles conviene validar el umbral sobre trafico real.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero debe conservarse la atribucion y los avisos de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/useworkloom/wrkl-shield-grande
- Sitio del desarrollador: https://useworkloom.com
- Portal del desarrollador: https://wrkl.dev
- Repositorio de la suite de estres: https://github.com/useworkloom/wrkl-guard-stress
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Arnes de evaluacion Horizon-Labs `evaluate.py`: no disponible como enlace directo en la informacion proporcionada
