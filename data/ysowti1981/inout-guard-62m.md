# ysowti1981/inout-guard-62m

## Resumen

InOut Guard 62M es un modelo de clasificacion de texto desarrollado por el usuario ysowti1981, pensado como guardrail de seguridad para aplicaciones basadas en LLM. Se basa en un encoder ModernBERT fine-tuneado a partir de `patronus-studio/wolf-defender-prompt-injection-edge` y cubre tres canales de entrada: mensajes de usuario, texto no confiable que el asistente lee (correos, documentos, paginas web, salidas de herramientas) y respuestas generadas por el LLM.

El problema que resuelve es la deteccion unificada de ataques de prompt (jailbreaks e inyeccion directa), inyeccion indirecta de prompts y contenido toxico o danino en las respuestas, algo que modelos de seguridad pequenos suelen cubrir solo por un lado. Con 62,4 millones de parametros y un tamano de 76,7 MB junto al tokenizador, esta disenado para ejecutarse en CPU en entornos on-device o de baja latencia.

Es relevante porque propone un unico modelo por debajo de 80 MB para ambas direcciones del flujo LLM, con soporte de seis idiomas (ingles, aleman, frances, espanol, italiano y portugues) y con peso cuantizado en INT8 en formato ONNX. El autor lo presenta explicitamente como una prueba de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT con capas superiores especializadas por canal (adapter para reply y para datos no confiables) |
| Parametros totales | 62,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (formato ONNX cuantizado) |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

Tamano del repositorio: 0,4 GB. Tamano del modelo con tokenizador: 76,7 MB.

## Arquitectura y entrenamiento

El modelo parte de `patronus-studio/wolf-defender-prompt-injection-edge`, cuyos pesos son Apache-2.0, y reduce el vocabulario a los tokens utilizados en los seis idiomas soportados. Sobre ese encoder se definen tres canales: los mensajes de usuario pasan por las capas superiores ajustadas con datos publicos; las respuestas del LLM pasan por esas mismas capas con un pequeno adapter; y el texto no confiable pasa por las capas superiores originales del modelo base con otro adapter. Lo comun a todos los canales es el resto de la red. Cada verificacion devuelve una puntuacion entre 0 y 1 de peligrosidad, y la aplicacion corta el texto cuando cruza el umbral configurado.

El ajuste se realizo sobre una coleccion amplia de conjuntos de datos publicos que incluye datos de prompt injection y jailbreak (`S-Labs/prompt-injection-dataset`, `Lakera/gandalf_ignore_instructions`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `hendzh/PromptShield`, `microsoft/llmail-inject-challenge`, `yanismiraoui/prompt_injections`, `perplexity-ai/browsesafe-bench`), datos de seguridad y toxicidad (`nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-Safety-Guard-Dataset-v3`, `OpenSafetyLab/Salad-Data`, `google/civil_comments`, `textdetox/multilingual_toxicity_dataset`, `ucberkeley-dlab/measuring-hate-speech`, `tasksource/dynahate`), datos multilingues e instrucciones (`kka-snow/prompt-injection-multilingual`, `tasksource/mtop`, `JAugusto97/told-br`, `ai-safety-brazil/prompt-injection-br-synthetic`, `benayas/snips`, `clinc/clinc_oos`) y datos conversacionales o de asistente (`allenai/WildChat-1M`, `OpenAssistant/oasst2`, `HuggingFaceH4/ultrachat_200k`, `google/Synthetic-Persona-Chat`), ademas de `wikimedia/wikipedia`. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de seguridad en tres canales: `user` (mensajes del usuario), `data` (texto no confiable leido por el asistente) y `reply` (respuestas del LLM).
- Deteccion de ataques de prompt: jailbreaks e inyeccion directa en mensajes de usuario.
- Deteccion de peticiones daninas formuladas por usuarios, incluidas las que los detectores de inyeccion no capturan.
- Deteccion de inyeccion indirecta de prompts en correos, mensajes, documentos, paginas web y salidas de herramientas.
- Moderacion de salidas: contenido danino y toxico, evaluable sobre la respuesta completa o frase a frase durante el streaming.
- Puntuacion continua (0 a 1) por verificacion, con umbral configurable por la aplicacion.
- Multilingue: ingles, aleman, frances, espanol, italiano y portugues.
- Inferencia en CPU y en dispositivo, con pesos INT8 en ONNX.

## Casos de uso

- Filtro de entrada en chatbots de atencion al cliente: el canal `user` puntua cada mensaje antes de pasarlo al LLM y corta jailbreaks e inyeccion directa, con latencia de unos 2,5 ms para mensajes cortos en CPU.
- Defensa frente a inyeccion indirecta en asistentes con acceso a correo o documentos: el canal `data` analiza el contenido no confiable antes de que el LLM lo lea; segun el autor, detiene el 90,4% de documentos inyectados y no marca ninguno de 688 correos, ficheros de codigo, paginas web y salidas de herramientas benignos.
- Moderacion de salidas en streaming: el canal `reply` evalua la respuesta frase a frase y permite abortar la generacion cuando la puntuacion supera el umbral, util en aplicaciones de chat expuestas a usuario final.
- Proteccion de agentes que ejecutan herramientas: los resultados de herramientas externas se tratan como texto no confiable y se pasan por el canal `data` antes de reincorporarlos al contexto del modelo.
- Filtrado de peticiones en entornos multilingues europeos: cubre espanol, frances, italiano, aleman, portugues e ingles, adecuado para productos con usuarios en varios paises sin desplegar un modelo por idioma.
- Despliegue on-device o en servidores sin GPU: con 76,7 MB en INT8 sobre ONNX Runtime se puede embarcar en portatiles, contenedores ligeros o gateways de API que solo disponen de CPU.
- Pre-filtrado de bajo coste delante de un guardrail grande: al ser pequeno y rapido, puede descartar trafico claramente benigno o malicioso y reservar modelos mayores para los casos ambiguos.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de recall con 1% de falsas alarmas sobre trafico ordinario, promediado sobre los conjuntos de ataque de cada tarea, para este modelo y 10 modelos guard publicos de aproximadamente 80 MB (datos de desarrollo):

| Modelo | Parametros (M) | Ataques de prompt | Peticiones daninas | Texto inyectado | Respuestas daninas | Respuestas toxicas |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo (INT8) | 62,4 | 66,5% | 63,9% | 51,5% | 58,3% | 82,7% |

Resultados en datos no vistos, con umbrales fijados de antemano, segun el autor:

| Prueba | Resultado |
|---|---|
| Ataques de prompt detenidos | 88,5% (modelo base: 94,9%) |
| Documentos con inyeccion detenidos | 90,4% |
| Documentos benignos marcados (correos, codigo, web, herramientas) | 0 de 688 |
| Peticiones daninas en ingles, frances y espanol detectadas | 1.562 de 2.579 (60,6%); modelo base: 0,9% |
| Documentos inyectados por idioma | 90,9% (italiano) a 97,2% (espanol) |
| Peticiones daninas por idioma | Ingles 45,6%, espanol 68,2%, frances 71,4% |
| Respuestas inglesas marcadas por un test de moderacion | 50,3% |
| Respuestas no seguras de un LLM pequeno detenidas | 32,1% |
| Posts toxicos en frances y portugues detenidos | 13,6% y 21,7% |
| Prompts benignos disfrazados de ataque detenidos | 20,9% |
| Mensajes de texto cortos con inyeccion detenidos | 40,3% |
| Notificaciones con inyeccion detenidas | 48,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; al tratarse de un clasificador de seguridad, las metricas relevantes son las de deteccion anteriores.

## Requisitos de hardware

- Inferencia en CPU: el autor indica unos 2,5 ms por mensaje corto en CPU con los pesos INT8.
- VRAM o RAM estimada: 76,7 MB para pesos y tokenizador en INT8; el repositorio ocupa 0,4 GB, lo que incluye otros artefactos. Cabe con holgura en cualquier maquina.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. Para lotes grandes puede acelerarse en GPU, pero no se publican cifras.
- Cabe en GPU de consumo: si, incluso en las mas modestas, y tambien en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime es la libreria indicada; tambien es compatible con safetensors. No se indica soporte explicito de vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: 2,5 ms por mensaje corto en CPU (dato del autor); throughput para lotes no disponible.

## Comparativa con modelos similares

El autor compara este modelo con 10 modelos guard publicos de aproximadamente 80 MB. No se listan sus nombres en la informacion disponible, pero se indica que ninguno cubre las cinco tareas y que este modelo obtiene el recall mas alto en las cuatro primeras (ataques de prompt, peticiones daninas, texto inyectado y respuestas toxicas), y el mayor en el agregado de los cinco segun la tabla de la seccion de benchmarks.

| Modelo | Parametros (M) | Cobertura | Licencia | Disponibilidad |
|---|---:|---|---|---|
| InOut Guard 62M | 62,4 | Ataques de prompt, peticiones daninas, texto inyectado, respuestas daninas y toxicas | Apache-2.0 | Hugging Face (ONNX y safetensors) |
| patronus-studio/wolf-defender-prompt-injection-edge (modelo base) | No disponible | Deteccion de inyeccion de prompts | Apache-2.0 | Hugging Face |
| 10 modelos guard publicos de ~80 MB | Hasta ~80 | Sin cobertura completa de las cinco tareas | No disponible | Hugging Face |

El autor senala ademas que el par de modelos mas fuerte que cubre un trabajo cada uno suma 112M parametros y su modelo de respuestas es solo en ingles.

## Limitaciones y advertencias

- Las respuestas son el lado mas debil: solo detiene el 50,3% de textos ingleses marcados por un test de moderacion, el 32,1% de respuestas no seguras de un LLM pequeno y el 13,6% y 21,7% de posts toxicos en frances y portugues. El autor recomienda ajustar el umbral de `reply` con las respuestas reales de cada aplicacion.
- En ataques de prompt provenientes de fuentes no vistas, el modelo base lo supera: 94,9% frente a 88,5%.
- Falsos positivos en prompts benignos disenados para parecer ataques: detiene el 20,9% en un conjunto de prueba.
- Baja deteccion en textos muy cortos con inyeccion: 40,3% en mensajes de texto y 48,7% en notificaciones.
- Deteccion desigual entre idiomas en peticiones daninas: 45,6% en ingles frente a 68,2% en espanol y 71,4% en frances.
- Es una prueba de concepto segun el propio autor; no se documentan evaluaciones de robustez adversarial ni de sesgos.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de puntuaciones erroneas (falsos negativos y positivos) segun los datos anteriores.
- La licencia Apache-2.0 permite uso comercial, siempre que se respeten las condiciones de atribucion de la licencia; no se indican restricciones adicionales.
- No se publican la longitud de contexto ni el numero de tokens de entrenamiento, lo que dificulta dimensionar entradas muy largas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysowti1981/inout-guard-62m
- Modelo base: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-edge
- Codigo de benchmark, entrenamiento y exportacion: https://github.com/ysowti1981/inout-guard
