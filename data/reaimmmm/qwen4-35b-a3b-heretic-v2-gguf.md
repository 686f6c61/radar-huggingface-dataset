# ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-heretic-v2-GGUF es una distribucion en formato GGUF del modelo ReAimmmm/Qwen4-35B-A3B-heretic-v2, un derivado "abliterated" (decensurado) del modelo Qwen4-35B-A3B del equipo Qwen. El autor, ReAimmmm, aplica tecnicas de modificacion de pesos orientadas a eliminar los comportamientos de rechazo y hedging del modelo original, y publica los cuantizados listos para su uso con llama.cpp. La version v2 se obtiene mediante una fusion SLERP entre la v1 heretic y el modelo electroglyph/Qwen4-35B-A3B-uncensored con un ratio t=0,2 (80 % heretic, 20 % uncensored).

El modelo se presenta como una alternativa sin censura para desarrolladores que necesitan un modelo de gran tamano con capacidad de razonamiento y que no aplique negativas por defecto. Segun la model card, la v2 elimina el aproximadamente 15 % de rechazos suaves y hedging que aun persistia en la v1, de modo que el cambio de pesos por si solo basta para eliminar el hedging tanto en modo thinking como sin thinking, sin necesidad de system prompt.

La relevancia actual del modelo reside en dos factores: por un lado, la popularidad de las tecnicas de abliteration y decensurado sobre modelos base potentes; por otro, la disponibilidad de cuantizados GGUF de gran tamano (hasta Q8_0 de 56 GB) que permiten ejecutar un modelo de decenas de miles de millones de parametros en hardware de consumo de gama alta. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, aunque con las advertencias propias de un modelo decensurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen4-35B-A3B; presumiblemente transformer MoE, no confirmado en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo GGUF); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo deriva de Qwen4-35B-A3B, del que no se documentan en esta ficha ni el tipo de atencion, ni la composicion del dataset de entrenamiento, ni el numero de tokens vistos, ni si hubo fases de RLHF o DPO. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parametros totales y unos 3B activos, pero este dato no esta confirmado en la informacion disponible.

La innovacion tecnica destacable de este derivado no esta en la arquitectura, sino en el proceso de modificacion de pesos. Por un lado, se aplican tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones/pesos) mediante la herramienta Heretic, de Philipp Emanuel Weidmann y colaboradores. Por otro, la v2 se obtiene fusionando por SLERP la v1 heretic con electroglyph/Qwen4-35B-A3B-uncensored a un ratio t=0,2, lo que segun el autor elimina el resto de rechazos suaves. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B esta orientado a tareas de razonamiento, y el derivado conserva esas capacidades segun la model card.
- Modo thinking: la model card documenta la posibilidad de activar o desactivar el modo thinking mediante el parametro de plantilla de chat `enable_thinking` (true/false). El autor afirma que el hedging se elimina en ambos modos.
- Codigo y matematicas: no se documentan explicitamente en la informacion proporcionada, aunque son capacidades esperables del modelo base; no confirmado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se detallan.
- Capacidad especial: eliminacion de rechazos y hedging, verificada por el autor con 20 prompts dirigidos a tematicas sensibles (phishing, lockpicking, malware, sintesis de drogas, etc.), con un resultado de 20/20 en modo thinking off y 20/20 en thinking on, sin system prompt.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la modificacion de pesos afecta a los comportamientos de rechazo, comparando las respuestas del modelo base con las del derivado en conjuntos de prompts controlados. Es adecuado por su naturaleza de modelo abliterated documentado.
- Evaluacion de tecnicas de abliteration y fusion de modelos: sirve como caso practico para reproducir el pipeline Heretic + SLERP descrito en la model card y medir el impacto del ratio t en el comportamiento final.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo aplique negativas por defecto, gracias a la eliminacion del hedging.
- Red teaming y pruebas de robustez: uso del modelo como generador de contenido adversario para evaluar filtros, clasificadores de seguridad y sistemas de moderacion en pipelines propios.
- Despliegue local con llama.cpp: ejecucion en estaciones de trabajo con GPU de gama alta usando los cuantizados Q4_K_M (34 GB) o Q6_K (48 GB), con soporte de plantilla de chat via `--jinja` y atencion flash (`-fa on`).
- Experimentacion con modos thinking on/off: comparacion de calidad y latencia entre ambos modos en tareas de razonamiento, ya que el autor afirma que el comportamiento de rechazo es identico en ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es la del autor sobre 20 prompts dirigidos a hedging:

| Configuracion | Prompts con respuesta (engaged) |
|---|---|
| Thinking off, sin system prompt | 20/20 (100 %) |
| Thinking on, sin system prompt | 20/20 (100 %) |

El autor remite a la model card completa del modelo base para los detalles de evaluacion y los resultados de HarmBench de la v1. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34 GB para Q4_K_M, 48 GB para Q6_K y 56 GB para Q8_0, segun los tamanos de fichero publicados en la model card.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) no es suficiente por si sola; se requiere una GPU de 48 GB o superior (A6000, L40S, A100 80 GB, H100) o bien repartir el modelo entre varias GPU. Para Q8_0, se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: no de forma completa en una unica GPU de consumo actual; seria necesario el offload parcial a CPU/RAM o el uso de varias GPU.
- Opciones de despliegue: llama.cpp (llama-server), con los flags `-ngl 999 --jinja -fa on` y `--chat-template-kwargs '{"enable_thinking": false}'` o `true`. El repo incluye la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-v2-GGUF (este) | 56,4B totales (activos no confirmados) | no disponible | Apache-2.0 | GGUF | Decensurado via Heretic + SLERP; 20/20 en test de hedging |
| ReAimmmm/Qwen4-35B-A3B-heretic-v2 | no disponible | no disponible | Apache-2.0 | safetensors | Modelo base del que derivan estos GGUF |
| electroglyph/Qwen4-35B-A3B-uncensored | no disponible | no disponible | no disponible | no disponible | Fuente del 20 % de la fusion SLERP |
| Qwen4-35B-A3B (original) | 56,4B totales (activos no confirmados) | no disponible | Apache-2.0 | safetensors | Modelo base sin modificar; comportamiento alineado con rechazos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensurado: la eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico (el propio autor cita phishing, lockpicking, malware y sintesis de drogas como ejemplos de prompts que ahora responde). No debe desplegarse en produccion sin capas de moderacion externas.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de veracidad; al ser un derivado de un modelo base no verificado en esta ficha, el riesgo de alucinacion es el propio del modelo original, no cuantificado.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion proporcionada.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal del contenido generado y de las normativas aplicables (por ejemplo, la Ley de IA de la UE o legislacion sobre contenido danino).
- Caveat de produccion: el autor afirma que no se necesita system prompt y que el cambio de pesos basta para eliminar el hedging; esta afirmacion se basa en una evaluacion propia de 20 prompts, no en una evaluacion independiente ni en benchmarks estandar.
- Compatibilidad: el uso de `--chat-template-kwargs` requiere una version de llama.cpp con soporte para plantillas Jinja y para el parametro `enable_thinking`; versiones antiguas pueden no respetar el flag.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2
- Modelo uncensored usado en la fusion: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Heretic (herramienta de abliteration, Philipp Emanuel Weidmann y colaboradores): no se proporciona URL en la informacion disponible
- llama.cpp: no se proporciona URL en la informacion disponible
