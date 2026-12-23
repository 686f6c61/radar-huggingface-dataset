# sv314/workpaper-slm-v0.5-lora

## Resumen

Workpaper evidence SLM v0.5 LoRA es un adaptador QLoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario sv314 en Hugging Face. Su proposito es especializar un modelo de lenguaje pequeno (SLM) de 4.000 millones de parametros en una tarea muy concreta: sugerir la interpretacion de un mensaje o transcripcion en el contexto de evidencia TCPA (Telephone Consumer Protection Act), determinando si la comunicacion senala una revocacion de consentimiento o cual es su proposito, y devolviendo una etiqueta, un fragmento textual de evidencia y una marca de revision.

El adaptador se entrena exclusivamente con datos sinteticos (482 casos de entrenamiento del conjunto sv314/workpaper-evidence-sf-tcpa-v05) y esta pensado para un flujo de trabajo con supervision humana: un auditor acepta o rechaza cada sugerencia. No es un modelo de proposito general, sino un componente de un pipeline de revision documental. La relevancia practica reside en que demuestra como un adaptador LoRA de bajo coste (el repositorio ocupa 0,1 GB) puede convertir un modelo base de 4B en un clasificador de evidencia con metricas de recall y precision muy altas sobre un conjunto de evaluacion bloqueado de 100 casos.

El autor indica que el runtime local aprobado no carga este adaptador sobre el checkpoint bf16 original, sino que utiliza una build GGUF fusionada en NF4 (sv314/workpaper-slm-v0.5-nf4merge-GGUF). La licencia es Apache-2.0 tanto para el modelo base como para los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (entrenamiento en NF4); build GGUF q8_0 aprobada para inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (build nf4merge) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA, una tecnica de ajuste fino con cuantizacion de 4 bits en formato NF4 que congela los pesos del modelo base y entrena matrices de bajo rango. El modelo base es Qwen/Qwen3-4B-Instruct-2507, fijado en la revision cdbee75f17c01a7cc42f958dc650907174af0554. El adaptador corresponde a la revision 794692d9cbe3ee5e4408d4a07940dee12d1c091b.

El conjunto de entrenamiento es sv314/workpaper-evidence-sf-tcpa-v05, compuesto por 482 casos sinteticos sin identificadores reales de clientes. El conjunto de evaluacion bloqueado (100 casos) no forma parte del entrenamiento. El autor advierte que el adaptador depende de la base de entrenamiento NF4: fusionarlo en el checkpoint bf16 original degrada la precision. Por ello, el flujo recomendado consiste en cargar el modelo base en NF4, descomprimir los pesos Linear4bit a bf16 y fusionar el adaptador, generando una build GGUF (workpaper-slm-v0.5-nf4merge-q8_0.gguf) para inferencia con decodificacion restringida por gramatica.

## Capacidades

- Generacion de texto orientada a una tarea especifica de interpretacion de evidencia TCPA.
- Clasificacion de mensajes o transcripciones en etiquetas como revocacion, no revocacion, contexto insuficiente, proposito promocional, servicio de cuenta o ambiguo.
- Extraccion de un fragmento textual literal (evidence span) que respalda la etiqueta sugerida.
- Emision de una marca de revision (review flag) para indicar que la salida requiere validacion humana.
- Salida restringida por gramatica en la build Q8_0 evaluada, lo que garantiza formatos validos de revocacion y proposito.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso documentados.
- Capacidades multilingues no disponibles.

## Casos de uso

- Revision de evidencia de revocacion en cumplimiento TCPA: el modelo recibe un mensaje o transcripcion y sugiere si senala una revocacion, con el fragmento literal que lo justifica; el auditor acepta o rechaza la sugerencia antes de que tenga efecto en el expediente.
- Clasificacion de proposito de comunicaciones: identificar si un mensaje es promocional, de servicio de cuenta o ambiguo, para enrutar cada caso al flujo de revision correspondiente.
- Triage documental en bufetes o departamentos legales: procesar lotes de transcripciones y priorizar las que contienen posibles revocaciones, reduciendo el volumen que llega a revision manual.
- Deteccion de casos con contexto insuficiente: marcar mensajes que no permiten determinar con claridad la intencion, evitando decisiones precipitadas sobre consentimiento.
- Generacion de borradores de etiquetas para revision humana: el modelo propone etiqueta, evidencia y flag, y el auditor confirma o corrige, lo que acelera el trabajo repetitivo.
- Integracion en pipelines de cumplimiento: la build GGUF q8_0 puede ejecutarse en local con decodificacion restringida por gramatica, lo que permite desplegar el modelo en entornos con requisitos de confidencialidad sin enviar datos a la nube.
- Evaluacion de calidad de conjuntos sinteticos: servir como referencia para comprobar la coherencia de etiquetas en nuevos lotes de datos de evidencia.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de evaluacion bloqueado de 100 casos, obtenidos con la build Q8_0 y decodificacion restringida por gramatica:

| Metrica | Resultado |
|---|---|
| Recall de revocacion | 50/50 = 1.000 |
| Precision de revocacion | 50/50 = 1.000 |
| Alcance de revocacion | 46/50 = 0.920 |
| Fallos criticos | 0 |
| Recall promocional | 12/12 = 1.000 |
| Precision de proposito | 32/33 = 0.970 |
| Salida valida de revocacion / proposito | 67/67 y 33/33 |

Fallos conocidos en el conjunto bloqueado (solo etiquetas): rev_031, oro INSUFFICIENT_CONTEXT, predicho NO_REVOCATION (no critico); pur_028, oro AMBIGUOUS, predicho ACCOUNT_SERVICING (no critico). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-4B en cuantizacion q8_0 requiere aproximadamente 4-6 GB de VRAM, y en NF4 alrededor de 3-4 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles; al tratarse de un modelo de 4B, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en modelos con al menos 8 GB de VRAM usando la build GGUF q8_0 o cuantizaciones menores.
- Opciones de despliegue: llama.cpp u Ollama con la build GGUF nf4merge; PEFT con el adaptador sobre el base en NF4. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo base Qwen3-4B-Instruct-2507 es un transformer de 4B con licencia Apache-2.0, pero no se han encontrado en la informacion datos de rendimiento de otros adaptadores o SLM especializados en la misma tarea de evidencia TCPA.

## Limitaciones y advertencias

- El adaptador depende de la base de entrenamiento NF4: fusionarlo en el checkpoint bf16 original degrada la precision. El despliegue debe usar la build GGUF nf4merge o cargar el base en NF4 antes de fusionar.
- El conjunto de evaluacion bloqueado tiene solo 100 casos, por lo que los intervalos de confianza son amplios y las metricas pueden no generalizar a distribuciones reales.
- El entrenamiento usa exclusivamente datos sinteticos (482 casos), sin identificadores reales de clientes; el comportamiento sobre lenguaje real o variado no esta garantizado.
- El modelo puede fallar en detectar lenguaje de opt-out indirecto o hostil, y puede clasificar como servicio de cuenta algunos casos de proposito ambiguo.
- Cualquier salida invalida o incierta debe enviarse a revision de auditor; el modelo no toma decisiones legales.
- Fuera de alcance: decidir si una revocacion es legalmente efectiva, determinar exenciones o aplicabilidad TCPA, calcular plazos, emitir conclusiones o responder preguntas fuera de la evidencia suministrada.
- Riesgo de alucinacion en el fragmento de evidencia si el texto de entrada no contiene un span claro; la marca de revision mitiga parcialmente este riesgo.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso debe respetar el alcance definido y la supervision humana recomendada.

## Enlaces

- Adaptador LoRA: https://huggingface.co/sv314/workpaper-slm-v0.5-lora
- Build GGUF nf4merge: https://huggingface.co/sv314/workpaper-slm-v0.5-nf4merge-GGUF
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sv314/workpaper-evidence-sf-tcpa-v05
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
