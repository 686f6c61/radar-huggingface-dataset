# turkishai/ufakzeka-2

## Resumen

ufakzeka-2 es un modelo de lenguaje de 1.507 millones de parametros (1,51B) desarrollado por ufak AI, orientado prioritariamente al turco. Se construye a partir de `Qwen/Qwen3.5-2B-Base`, conservando la parte textual del modelo base pero sustituyendo su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco. Sobre esa base se realizo un preentrenamiento continuado con 35.000 millones de tokens (aproximadamente el 70 % en turco) y un postentrenamiento especifico para chat en turco, tool calling nativo, respuesta basada en texto proporcionado, respuestas orales cortas para uso por voz y matematicas.

El modelo se distribuye en formato safetensors (bf16) para la libreria transformers y como GGUF (Q4_K_M y Q3_K_M) para llama.cpp, lo que permite ejecutarlo en CPU, GPU y en el navegador. La licencia es Apache 2.0 y soporta turco e ingles. Su relevancia radica en cubrir el hueco de modelos pequenos con buen desempeno en turco, un idioma con menos recursos que el ingles, manteniendo un tamano apto para hardware de consumo.

La ficha se basa en un espejo comunitario (`turkishai/ufakzeka-2`) del repositorio original `ufakai/ufakzeka-2`, sin cambios en los pesos; solo se anadieron la atribucion y la documentacion de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (qwen3_5_text) con vocabulario extendido |
| Parametros totales | 1.507.483.456 (1,51B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (transformers), GGUF Q4_K_M y Q3_K_M (llama.cpp) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

ufakzeka-2 parte de `Qwen/Qwen3.5-2B-Base` y conserva su parte textual. La modificacion principal del vocabulario: se reemplazo por uno de 65.536 tokens que anade 20.000 tokens nuevos aprendidos de texto turco, lo que mejora la eficiencia de codificacion del idioma. Tras ello, el modelo paso por un preentrenamiento continuado con 35.000 millones de tokens, aproximadamente el 70 % en turco. El checkpoint resultante se publica como `ufakai/ufakzeka-2-base`.

El postentrenamiento se centro en chat en turco, tool calling nativo, respuesta basada en texto, respuestas cortas para voz y matematicas. Para el ajuste se empleo una amplia mezcla de datasets, entre ellos colecciones turcas (AkademikDerlem, BILGE-Synthetic-*, muri-it, Marul-SFT-TR, Turkce-Atlas-Instruct, entre otras), datasets de tool calling y function calling en turco (turkey-tool-calling-10k, turkish-function-calling-20k, Turkish-Hermes-Function-Calling), datasets generales de instruccion (tulu-3-sft-mixture, smol-smoltalk), matematicas (OpenMathReasoning, GSM8K, orca-math) y datasets de seguridad y alineacion (Nemotron-SFT-Safety-v2, tr-alignment-dataset, Nemotron-RL-instruction_following). También se realizo una ultima pasada de entrenamiento para reducir que el modelo copie sus propias respuestas previas cuando el usuario pide continuar, alargar o reescribir. Existe un articulo asociado (arXiv 2612.39131) y un repositorio de codigo con los entrenadores, simulacion de cuantizacion y arnes de evaluacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Tool calling y function calling nativo, con seleccion de funcion correcta en el 96,0 % de un conjunto de prueba turco de 150 elementos.
- Respuesta a preguntas basada en un texto proporcionado (grounded QA), pensada para un formato con system text de grounding.
- Razonamiento matematico y resolucion de problemas aritmeticos en ingles y turco.
- Respuestas orales cortas para interfaces basadas en voz.
- Generacion de codigo (con rendimiento medido inferior al modelo de comparacion).
- Capacidades multilingues limitadas a turco e ingles.
- Soporte de modo conversacional y utilidades de continuacion/reescritura parcialmente mejoradas.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo mantiene conversaciones multi-turno y gestiona tool calling para consultar herramientas o APIs desde un backend.
- Agente de automatizacion con function calling: integrado en un orquestador que expone tareas como consultar datos o ejecutar acciones, el modelo selecciona funciones y rellena argumentos (con tasa de acierto estricta limitada, ~54 %, y 89,9 % cuando todos los argumentos son inferibles del contexto).
- Preguntas y respuestas sobre documentos turcos: dado un texto de referencia y una pregunta, responde en el formato de grounding entrenado, adecuado para asistentes sobre manuales o bases de conocimiento (63,9 F1 en XQuAD-tr).
- Interfaz de voz para turco: genera respuestas orales cortas, adecuadas para asistentes de voz.
- Asistencia matematica escolar: resuelve problemas extremo a extremo en turco e ingles, con rendimiento en GSM8K de 63,0.
- Tutor de idioma o chatbot educativo bilingue: ayuda a estudiantes turcos en tareas de redaccion e instruccion (con limitaciones en textos largos).
- Prototipos en el navegador: la version GGUF ejecuta en el navegador via llama.cpp, permitiendo demos interactivos.

## Benchmarks y rendimiento

Los datos disponibles comparan ufakzeka-2 con el modelo instruct sin podar Qwen3.5-2B, ejecutado bajo el mismo arnes de evaluacion.

| Benchmark | ufakzeka-2 | Qwen3.5-2B instruct (referencia) |
|---|---|---|
| GSM8K (ingles) | 63,0 | 73,3 |
| MMLU (ingles) | 52,6 | 58,9 |
| HumanEval+ | 29,3 | 50,6 |
| MBPP+ | 39,2 | 46,3 |
| IFEval (prompt strict) | 55,6 | 65,2 |
| XQuAD-tr (F1, formato grounding) | 63,9 | no disponible |
| XQuAD-tr (F1, formato compacto) | 57,2 | no disponible |
| Tool calling estricto (150 items, turco) | 54,0 % | no disponible |
| Seleccion de funcion correcta | 96,0 % | no disponible |

Los resultados muestran que ufakzeka-2 esta por debajo de la referencia en ingles, codigo e instrucciones en ingles. Ademas, en comparacion con dos modelos de 4B incluidos en la tabla original, los 4B superan a ufakzeka-2 en la mayoria de filas medidas.

## Requisitos de hardware

- VRAM estimada para bf16: en torno a 3 GB solo para los pesos; con overhead de inferencia se recomienda 4-6 GB.
- Cuantizacion Q3_K_M y Q4_K_M en GGUF: cabe en CPU y GPUs consumer; Q3_K_M es la opcion mas ligera (entorno a 1 GB) y Q4_K_M en torno a 1,5-2 GB.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 en adelante) puede ejecutar la version cuantizada; A100/H100 permiten ejecutar bf16 sin problemas y con mayor throughput.
- Despliegue: transformers (safetensors), llama.cpp, Ollama. El autor indica compatibilidad con endpoints (endpoints_compatible) en metadatos del Hub.
- Latencia y throughput: no disponibles.
- Ejecucion en navegador: disponible mediante llama.cpp para las variantes GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-2 | 1,51B | no disponible | Apache 2.0 | GSM8K EN 63,0; MMLU 52,6 | Hugging Face, GGUF, navegador |
| Qwen3.5-2B instruct (sin podar) | ~2B | no disponible | no disponible | GSM8K EN 73,3; MMLU 58,9 | Hugging Face |
| Modelos de 4B de la comparativa del autor (sin identificar) | ~4B | no disponible | no disponible | mejor en 15-16 de 20-24 filas | no disponible |

No se dispone de datos detallados de la prueba de modelos 4B concretos ni de otros modelos turcos comparables. Tampoco se dispone de la longitud de contexto de los modelos de comparacion.

## Limitaciones y advertencias

- Rendimiento inferior a la referencia en ingles, codigo y seguimiento de instrucciones en ingles (HumanEval+ 29,3, IFEval 55,6).
- Tool calling estricto limitado: 54,0 % en el test turco de 150 items; en 61 casos el modelo invento valores en 4 (6,6 %) o pidio el dato en 2. La seleccion de funcion correcta tiene variabilidad entre checkpoints (84,0-96,0), con 96,0 sobre una muestra de prueba.
- Sesgos: sesgos potenciales derivados de los datos turcos y de los datasets de alineacion; no se detallan sesgos especificos.
- Riesgo de alucinacion en tareas mal cubiertas (codigo y matemáticas en ingles), y en tool calling cuando faltan argumentos.
- Respuestas en formato texto libre tienen peor resultado que el formato grounded (57,2 F1 vs 63,9 F1; rechazo erroneo del 10,3 %).
- La reparacion de continuaciones copiadas es parcial: en 48 de 218 peticiones de seguimiento el modelo aun copia o repite casi su respuesta previa; la generacion de textos largos es debil (solo 4 de 41 peticiones nuevas de texto largo alcanzaron al menos el 90 % de los parrafos solicitados).
- Contexto: no hay dato publicado de longitud de contexto; puede limitar casos de uso con textos largos.
- Licencia Apache 2.0, apta para uso comercial con las condiciones de atribucion.
- Advertencia de atribucion: este repositorio es un espejo comunitario; debe citarse al autor original ufak AI / ufakai.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/ufakzeka-2
- Repositorio original: https://huggingface.co/ufakai/ufakzeka-2
- Modelo base: https://huggingface.co/ufakai/ufakzeka-2-base
- GGUF: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Pagina del modelo: https://ufakzeka.com/en/ufakzeka-2
- Articulo (arXiv): https://arxiv.org/abs/2612.39131
- Codigo: https://github.com/ufakai/ufakzeka-2
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
