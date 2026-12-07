# NoMusic/LSLM-beta

## Resumen

LSLM beta (Logical Small Language Model) es un adaptador LoRA desarrollado por NoMusic que transforma el modelo IBM Granite 4.2 3B en un asistente orientado a recuperacion aumentada (RAG) y uso de herramientas. La idea central es que el modelo no memorice hechos, sino que los busque en "packs de conocimiento" en disco intercambiables mediante una herramienta `search_knowledge`, responda unicamente a partir de los pasajes recuperados y cite cada afirmacion con `[n]`. El adaptador ensena al modelo a buscar antes de responder, a admitir cuando los packs no contienen la informacion y a responder en ingles claro independientemente del idioma de la pregunta.

El repositorio contiene unicamente el adaptador (31,1 millones de parametros en safetensors), no el modelo completo. Se distribuye en dos formatos: pesos PEFT para transformers sobre `ibm-granite/granite-4.2-3b` y un fichero GGUF (`lslm-lora-v1.gguf`) para cargar como LoRA en llama.cpp junto al modelo base cuantizado. El autor publica una hoja de ruta hacia un modelo propio entrenado desde cero (LSLM 1 de ~250M, LSLM 4 de ~3B), pero esta beta depende enteramente de Granite.

La relevancia actual es practica: demuestra que un ajuste fino pequeno (rango 16, 1.800 conversaciones generadas, 11 horas en un MacBook Air M4) puede convertir un modelo generalista de 3B en un asistente RAG con citas verificables y comportamiento disciplinado ante preguntas sin respuesta en la base documental, un patron muy demandado en despliegues empresariales con conocimiento privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (IBM Granite 4.2 3B) |
| Parametros totales | 31.129.600 (adaptador); modelo base ~3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento con secuencias de hasta 3.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M documentado para el base; el adaptador se aplica como LoRA GGUF |
| Idiomas soportados | Ingles (el modelo responde en ingles aunque la pregunta sea en otro idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a todas las proyecciones de atencion y MLP del modelo base (`q/k/v/o_proj`, `gate/up/down_proj`). No modifica la arquitectura subyacente de Granite 4.2 3B; solo anade matrices de bajo rango entrenables. El entrenamiento se realizo con 1.800 conversaciones generadas que incluyen llamadas reales a herramientas y resultados de busqueda extraidos del pack de Wikipedia en ingles simple: hechos, pasajes contrafactuales editados, preguntas sin respuesta, busquedas secundarias, preguntas de seguimiento, resumenes de tema, tareas de resumen y reescritura, charla trivial y preguntas en otros idiomas.

Detalles del proceso: una epoca, 224 pasos, batch efectivo de 8, learning rate 1e-4 con decaimiento coseno, secuencias de hasta 3.072 tokens y precision bf16. La perdida se calcula solo sobre los tokens que el modelo debe generar, no sobre el contexto de entrada. El entrenamiento se ejecuto en un MacBook Air M4 con 16 GB de RAM usando PyTorch sobre Apple Silicon durante aproximadamente 11 horas. La perdida de evaluacion en el conjunto reservado bajo de 1,07 a 0,039. La innovacion principal no es arquitectonica sino de comportamiento: forzar el patron "buscar primero, citar siempre, admitir ignorancia".

## Capacidades

- Generacion de texto con recuperacion aumentada: busca en packs de conocimiento en disco antes de responder a preguntas factuales.
- Citacion de cada hecho con marcadores `[n]` que apuntan al pasaje de origen.
- Uso de herramientas (tool calling) mediante la herramienta `search_knowledge`.
- Busqueda iterativa: reformula palabras clave y realiza una segunda busqueda cuando los primeros resultados no bastan.
- Manejo de preguntas de seguimiento manteniendo el contexto de la conversacion.
- Tareas simples sin busqueda: resumen, reescritura y charla trivial.
- Respuesta en ingles claro sea cual sea el idioma de la pregunta.
- Reconocimiento de ausencia de informacion: indica que los packs no contienen la respuesta en lugar de inventarla.
- Capacidad multilingue de entrada limitada: comprende preguntas en otros idiomas pero responde en ingles.

## Casos de uso

- Atencion al cliente con base documental propia: el modelo consulta el pack de manuales o FAQ de la empresa y responde citando el pasaje exacto, lo que permite auditar cada respuesta y reduce las alucinaciones en consultas de producto.
- Asistente interno sobre documentacion tecnica: desplegado con llama.cpp y un pack de wiki interna, responde preguntas de procedimientos citando la fuente, util para equipos de soporte y operaciones.
- Sistemas RAG con requisito de trazabilidad: en entornos donde cada afirmacion debe ser verificable (legal, sanitario, compliance), el patron de citacion `[n]` permite enlazar la respuesta al documento original.
- Sustitucion de conocimiento sin reentrenar: al ser los packs ficheros en disco intercambiables, se puede actualizar la base de conocimiento sin tocar el modelo, ideal para catalogos o normativas que cambian con frecuencia.
- Prototipado rapido en hardware modesto: el adaptador GGUF se carga con llama.cpp sobre el base Q4_K_M en equipos de consumo, lo que permite validar un asistente RAG documental sin infraestructura GPU dedicada.
- Deteccion de vacios de conocimiento: cuando el modelo responde "no esta en los packs", el equipo puede identificar lagunas en la documentacion y ampliar el pack correspondiente.
- Asistente de resumen y reescritura sobre material recuperado: para condensar pasajes largos o reformular respuestas a partir de la documentacion encontrada.

## Benchmarks y rendimiento

Evaluacion con 150 conversaciones reservadas (no usadas en entrenamiento), comparando Granite base frente a Granite + adaptador LSLM con los mismos prompts y herramientas (llama.cpp, Q4_K_M):

| Tipo de prueba | n | Base | LSLM beta |
|---|---|---|---|
| Hechos del pack | 75 | 80% | 95% |
| Pack contradice la memoria del modelo | 17 | 71% | 88% |
| Requiere segunda busqueda | 10 | 0% | 60% |
| Tareas (resumen, reescritura, matematicas simples) | 14 | 36% | 93% |
| Vision general de un tema | 2 | 0% | 100% |
| Pregunta en otro idioma, respuesta en ingles | 9 | 89% | 100% |
| Preguntas de seguimiento | 4 | 100% | 100% |
| Charla trivial | 5 | 100% | 100% |
| "No esta en los packs" | 14 | 100% | 93% |
| Total | 150 | 72% | 92% |

Con el adaptador, el 100% de las respuestas factuales llevan cita (frente al 95% del base) y el modelo deja de describir su proceso de busqueda. La perdida de evaluacion reservada paso de 1,07 a 0,039.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,2 GB; el modelo base Q4_K_M en GGUF requiere aproximadamente 2-2,5 GB de memoria, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para el base cuantizado; para precision completa del base (bf16, ~6 GB) se recomienda 8-12 GB. A100/H100 no son necesarias para esta beta.
- Cabe en GPU de consumo: si; RTX 3060, RTX 4060, RTX 4090 y similares, asi como en Apple Silicon con memoria unificada (el autor entreno en un M4 de 16 GB).
- Opciones de despliegue: llama.cpp (`llama-server -m granite-4.2-3b-Q4_K_M.gguf --lora lslm-lora-v1.gguf`), PEFT/transformers sobre el base, y teoricamente vLLM o TGI cargando el adaptador LoRA sobre el modelo base.
- Latencia y throughput: no disponibles de forma oficial; con Q4_K_M en GPU de consumo se espera inferencia interactiva, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM beta (este) | ~3B base + 31M adaptador | no disponible (entrena a 3.072) | RAG con citas y tool calling | Apache 2.0 | Hugging Face, GGUF + PEFT |
| IBM Granite 4.2 3B (base) | ~3B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face, GGUF oficial |
| Adaptadores RAG genericos sobre modelos 3B | variable | variable | Recuperacion sin disciplina de citacion estricta | variable | variable |

La comparativa directa mas relevante es contra el propio Granite 4.2 3B: LSLM beta mejora el total del 72% al 92% en la evaluacion del autor, a costa de especializarse en el patron de busqueda y citacion. Frente a otros adaptadores RAG de la misma categoria no hay datos publicados comparables en la informacion disponible.

## Limitaciones y advertencias

- Aritmetica de varios digitos: punto debil reconocido; el autor planea anadir una herramienta de calculadora.
- Solicitudes de consejo general fuera de los packs: el modelo puede no cubrir peticiones de opinion o asesoramiento no documentado.
- Dependencia total del modelo base: esta beta no es un modelo autonomo; requiere Granite 4.2 3B y no funciona sin el.
- Idioma: solo responde en ingles, aunque entienda preguntas en otros idiomas; no es adecuado para produccion en castellano sin trabajo adicional.
- Riesgo de alucinacion: reducido por el patron de citacion, pero no eliminado; el 88% en pruebas contrafactuales implica que aun falla en algunos casos donde el pack contradice la memoria del modelo.
- Cobertura de la evaluacion limitada: 150 conversaciones generadas por el propio autor; no hay evaluacion independiente ni benchmarks estandar (MMLU, HumanEval, GSM8K).
- Datos de entrenamiento sinteticos: las conversaciones fueron generadas, lo que puede introducir sesgos de estilo y no refleja necesariamente distribuciones reales de consultas.
- Contenido de terceros: las conversaciones citan Wikipedia en ingles simple bajo CC BY-SA 4.0, con obligaciones de atribucion si se redistribuyen.
- Madurez: version beta con 115 descargas y 0 likes en el momento de la consulta; sin garantias de soporte ni mantenimiento a largo plazo.
- Licencia: el adaptador es Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base Granite y del pack de conocimiento utilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoMusic/LSLM-beta
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Base en GGUF: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Aplicacion LSLM (codigo, instalador y packs): https://github.com/andrewtab4-commits/LSLM
