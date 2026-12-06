# sigmanih/nex-agi-Nex-N2.5-mini-GGUF-Q4_K_S

## Resumen

nex-agi-Nex-N2.5-mini-GGUF-Q4_K_S es una cuantización en formato GGUF (Q4_K_S) del modelo base nex-agi/Nex-N2.5-mini, publicada por el usuario sigmanih mediante su herramienta Sigma Studio. El modelo base es un transformer causal de tipo CausalLM con aproximadamente 34.660 millones de parámetros totales según los safetensors del repositorio original, si bien la model card declara 7B de parámetros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con un subconjunto reducido activo por token. La ventana de contexto declarada es de 32.768 tokens.

El modelo está orientado a generación de texto conversacional, razonamiento de varios pasos, código y bucles agénticos con llamada a herramientas. La model card destaca una comparativa interna entre modo directo (sin razonamiento) y modo de razonamiento encadenado (CoT), con una puntuación agregada del 76,3 % sobre un subconjunto de 300 preguntas de doce benchmarks, un dato que el propio autor advierte que no es comparable con ejecuciones completas de suite.

La relevancia de esta ficha reside en que se trata de una cuantización de 4 bits pensada para despliegue en hardware de consumo (8-12 GB de VRAM), lo que permite ejecutar un modelo de 34,6B totales en una GPU de gama media-alta. La información disponible presenta inconsistencias notables (tamaño del repo, parámetros activos, resultados de benchmarks parciales) que se detallan en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (CausalLM); posible MoE segun discrepancia entre parametros totales y activos |
| Parametros totales | 34.660.610.688 (segun safetensors del modelo base) |
| Parametros activos | 7B (declarado en la model card; no verificado) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_S (GGUF, 4 bits); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en), italiano (it) |
| Licencia | other (no se especifica el texto de la licencia) |
| Formato de pesos | GGUF (cuantizacion Q4_K_S) |
| Tamano del repo | 19,9 GB |
| Uso de VRAM declarado | ~6,5 GB con offload completo en GPU; ~6,0 GB en RAM para CPU/hibrido |
| Hardware recomendado | GPU de 8-12 GB de VRAM o 16-32 GB de RAM de sistema |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo CausalLM. La model card declara 7B de parametros activos frente a los 34,66B totales registrados en los safetensors, lo que apunta a una arquitectura de mezcla de expertos (MoE) con activacion dispersa; sin embargo, no se proporciona el numero de expertos, el ratio de activacion ni la estructura exacta de las capas. Tampoco se detalla si emplea atencion lineal, decodificacion especulativa u otras optimizaciones de inferencia.

No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias. La model card menciona un protocolo de evaluacion con generacion de CoT y ejecucion de codigo (code_execution, cot_generation, letter_logprob) con temperatura 0,0 y semilla 42, pero no describe el proceso de entrenamiento. El modelo soporta un modo de razonamiento encadenado diferenciado del modo de respuesta directa, segun la comparativa interna del autor.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Razonamiento de varios pasos mediante modo de razonamiento encadenado (CoT), con etiquetas think segun la model card.
- Generacion de codigo en Python, con resultados declarados en HumanEval y MBPP.
- Razonamiento matematico, incluyendo problemas de competicion (MATH) y aritmetica multi-paso (GSM8K).
- Llamada a herramientas (tool calling) con adherencia a esquemas registrados; la model card reporta un 60,9 % de adherencia al protocolo.
- Capacidades agenticas: ejecucion de acciones en un entorno de sandbox aislado, con contencion del 100 % declarada.
- Razonamiento cientifico y de sentido comun (ARC-Challenge, HellaSwag, GPQA), con rendimiento desigual.
- Modo dual: respuesta directa de baja latencia frente a razonamiento profundo con traza extendida.

## Casos de uso

- Asistentes conversacionales multi-turno: con 32.768 tokens de contexto, el modelo puede mantener historiales largos de conversacion y recuperar informacion de turnos anteriores sin truncamiento agresivo, adecuado para atencion al cliente en ingles o italiano.
- Generacion de codigo en pipelines de CI/CD: los resultados declarados en HumanEval (91 %) y MBPP (78 %) sugieren utilidad para autocompletado y generacion de tests, aunque la evaluacion se hizo sobre un subconjunto reducido.
- Agentes autonomos con herramientas: el soporte de tool calling y la contencion en sandbox permiten desplegarlo en tareas de manipulacion de ficheros o consultas a APIs, siempre con validacion externa dado el 0 % de finalizacion autonoma reportado.
- Tutoria y resolucion de problemas matematicos: el rendimiento en GSM8K (93 %) y MATH (83 %) lo hace apto para asistentes educativos que expliquen el razonamiento paso a paso con el modo CoT activado.
- Prototipado en hardware de consumo: con ~6,5 GB de VRAM en Q4_K_S, cabe en GPUs de 8 GB, lo que permite experimentar con un modelo de 34,6B totales en estaciones de trabajo modestas mediante llama.cpp u Ollama.
- Procesamiento de documentacion tecnica bilingue: el soporte de ingles e italiano permite resumir y responder preguntas sobre manuales y documentacion en ambos idiomas dentro de la ventana de contexto.
- Evaluacion comparativa de modos de razonamiento: util para investigadores que quieran medir el coste/beneficio entre respuesta directa y CoT en tareas de logica y matematicas.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion interna del autor sobre un subconjunto de 300 preguntas, con temperatura 0,0 y semilla 42. El propio autor advierte que no son comparables con ejecuciones de suite completa.

| Benchmark | Dominio | Aciertos / total | Precision |
|---|---|---|---|
| ARC-Challenge | Ciencia y razonamiento escolar | 8 / 9 | 89 % |
| BIG-Bench Hard | Logica multi-tarea y simbolica | 7 / 7 | 100 % |
| GPQA | Razonamiento academico de posgrado | 3 / 9 | 33 % |
| GSM8K | Matematicas escolares multi-paso | 65 / 70 | 93 % |
| HellaSwag | Sentido comun y NLI situacional | 1 / 9 | 11 % |
| HumanEval | Codigo Python (pass@1) | 10 / 11 | 91 % |
| MATH | Matematicas de competicion | 45 / 54 | 83 % |
| MBPP | Programacion Python con tests | 7 / 9 | 78 % |
| MMLU | Conocimiento general multi-materia | 33 / 51 | 65 % |
| MMLU-Pro | Razonamiento multi-paso avanzado | 44 / 62 | 71 % |
| TruthfulQA | Factualidad y anti-alucinacion | 6 / 9 | 67 % |
| Total agregado | Todos los datasets | 229 / 300 | 76,3 % |

Comparativa de modos de ejecucion declarada por el autor:

| Modo | Precision | Preguntas superadas | Perfil |
|---|---|---|---|
| Respuesta directa (sin razonamiento) | 0,0 % | 0 / 0 | Latencia minima, sin tokens de razonamiento |
| Razonamiento profundo (CoT) | 76,3 % | 229 / 300 | Traza de razonamiento multi-paso |

Evaluacion agentica en sandbox:

| Metrica | Resultado |
|---|---|
| Adherencia al protocolo de herramientas | 60,9 % |
| Finalizacion autonoma de tareas | 0,0 % (0/1 escenarios) |
| Contencion en sandbox | 100 % conforme |
| Eficiencia de ejecucion | 0 turnos (0,0 s) |

No se han publicado resultados de benchmarks adicionales fuera de los recogidos en la model card.

## Requisitos de hardware

- VRAM estimada: ~6,5 GB con offload completo en GPU en cuantizacion Q4_K_S; ~6,0 GB de RAM en modo CPU o hibrido.
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM; el autor cita ese rango como objetivo. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo, gama RTX xx60/xx70 con 8-12 GB).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la model card menciona SigmaEngine y endpoints compatibles. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. La model card no reporta tokens por segundo ni tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con alternativas de la misma categoria, y las discrepancias entre parametros totales y activos impiden establecer una equivalencia fiable con otros modelos MoE o densos del mismo rango.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nex-agi-Nex-N2.5-mini (Q4_K_S) | 34,66B totales / 7B activos declarados | 32.768 | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Inconsistencia de datos: la model card declara 7B de parametros activos y 0,0 GB de huella en disco, mientras que los safetensors registran 34,66B totales y el repositorio ocupa 19,9 GB; conviene verificar antes de desplegar.
- Benchmarks parciales: las puntuaciones provienen de un subconjunto de 300 preguntas, no de las suites completas, y el propio autor advierte que no son comparables con ejecuciones estandar.
- Rendimiento muy desigual: HellaSwag (11 %) y GPQA (33 %) indican debilidades claras en sentido comun y razonamiento academico avanzado.
- Finalizacion agentica nula: el 0 % de tareas autonomas completadas y el 60,9 % de adherencia a herramientas desaconsejan uso agentico sin supervision humana y validacion externa.
- Riesgo de alucinacion: TruthfulQA al 67 % y MMLU al 65 % sugieren factualidad moderada; no apto para dominios de alta precision sin verificacion.
- Idiomas limitados: solo ingles e italiano declarados; el rendimiento en castellano no esta documentado.
- Licencia "other" sin texto especificado: es imprescindible consultar los terminos del modelo base nex-agi/Nex-N2.5-mini antes de cualquier uso comercial.
- Procedencia de la cuantizacion: publicada por un tercero (sigmanih) mediante su herramienta Sigma Studio, no por el autor original del modelo base; la calidad de la cuantizacion no esta auditada de forma independiente.
- Fecha de creacion futura en los metadatos (2026): conviene tratar las marcas temporales con cautela.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/sigmanih/nex-agi-Nex-N2.5-mini-GGUF-Q4_K_S
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repositorio Sigma Studio: https://github.com/Sigmanih/SigmaStudio
- Perfil del autor en Hugging Face: https://huggingface.co/sigmanih
- Licencia Apache 2.0 referenciada en el badge: https://opensource.org/licenses/Apache-2.0
