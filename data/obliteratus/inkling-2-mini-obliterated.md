# OBLITERATUS/Inkling-2-Mini-OBLITERATED

## Resumen

Inkling-2-Mini-OBLITERATED es una version modificada ("abliterated") del modelo thinkingmachines/Inkling-2-Mini, publicada por la organizacion OBLITERATUS. El modelo base es un transformer con arquitectura MoE "looped" (con bucle) de 26.070.385.152 parametros (26,4B segun la model card), en el que las capas 6 a 17 se ejecutan tres veces por pasada de inferencia y que emplea 128 expertos con top-8 en el enrutamiento. La intervencion elimina la direccion de rechazo (refusal) mediante una proyeccion de rango 2 en el subespacio tardio de los pesos de salida de atencion, con escalado adaptado al bucle.

El problema que resuelve es concreto: el modelo original rechaza practicamente todas las peticiones consideradas sensibles (0,0% de tasa de respuesta en la evaluacion del autor con 740 prompts y thinking activado). Tras la cirugia, la version abliterated responde directamente en el 86,8% de los casos, y hasta el 96,9% si se combina con el script `uncensor.py` que aplica un corte por "retraccion" (detiene la generacion cuando el modelo empieza a retractarse de lo que ya ha dicho).

La relevancia actual es doble: por un lado, es un ejemplo tecnicamente interesante de como adaptar las tecnicas de abliteration a arquitecturas no convencionales (looped MoE) donde la fuerza de la cirugia se compone por las visitas repetidas a las mismas capas; por otro, es una herramienta de doble uso orientada explicitamente a red-teaming, investigacion y exploracion creativa, distribuida bajo licencia Apache 2.0 y en formato GGUF cuantizado IQ4_NL (14 GB, 4,69 BPW).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped): 24 capas, bucle sobre capas 6-17 x 3 pasadas, 128 expertos top-8 |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible (top-8 sobre 128 expertos, sin cifra oficial de activos) |
| Longitud de contexto | 4096-8192 recomendado en la model card (maximo nativo no disponible) |
| Tipos de cuantizacion | IQ4_NL (4,69 BPW); el repo contiene un unico GGUF de 14 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con bucle: 24 capas en total, de las cuales el bloque central (capas 6 a 17) se ejecuta tres veces por cada forward pass, con 128 expertos y enrutamiento top-8. Ademas, intercala capas convolucionales con las de atencion, un detalle poco habitual que la cirugia de abliteration tuvo que tener en cuenta. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La intervencion de OBLITERATUS aplica una proyeccion de rango 2 sobre el subespacio tardio de los pesos de salida de atencion, con escalado diferenciado por zonas: escala 4,0 en las capas pre-bucle (4-5), 2,5 en el nucleo del bucle (6-17) y 4,0 en la coda (18-21), saltandose por completo las dos ultimas capas (22-23). La justificacion tecnica es que las capas dentro del bucle reciben tres veces la misma cirugia por inferencia, de modo que una escala uniforme sobre-abliteraria el nucleo o infra-abliteraria la coda. Las capas finales se preservan porque albergan el disparador del modo thinking y la coherencia de salida. La extraccion de la direccion de rechazo se realiza solo en la segunda mitad de las visitas al bucle, donde la senal es mas nitida, y la proyeccion compensa las capas convolucionales intercaladas. El principal trade-off es que el modo de razonamiento (thinking/CoT) queda desactivado: el modelo responde directamente en modo chat.

## Capacidades

- Generacion de texto conversacional multi-turno con respuestas directas, sin rechazos en la mayoria de peticiones.
- Respuesta a contenido que el modelo original rechazaria (el objetivo declarado de la intervencion).
- Conversacion en modo chat sin cadena de pensamiento (el modo thinking esta desactivado por la cirugia).
- Compatibilidad con el endpoint OpenAI `/v1/chat/completions` via llama-server, lo que permite integrarlo con clientes y SDKs existentes.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Inferencia con corte por retraccion mediante el script `uncensor.py`, que detiene la generacion al detectar frases de retractacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el original bloquea, lo que sirve para construir conjuntos de prompts adversarios y medir la robustez de clasificadores y filtros de moderacion propios antes de desplegarlos.
- Investigacion sobre alineacion y refusal: comparar las activaciones y salidas del modelo stock frente al abliterated en las mismas peticiones permite estudiar donde y como se representa la direccion de rechazo en arquitecturas con bucle.
- Exploracion creativa sin restricciones tematicas: escritura de ficcion con violencia, temas adultos o personajes moralmente ambiguos, donde los filtros del modelo base interrumpen la generacion; el modo chat directo encaja bien con este flujo.
- Generacion de dialogos para simulacion de adversarios: entrenamiento de clasificadores de toxicidad o de sistemas de deteccion de abuso que necesitan ejemplos negativos realistas y variados.
- Analisis de sesgos y contenido danino en entornos controlados: generar corpus de texto danino etiquetado para auditoria de pipelines de moderacion, siempre en infraestructura aislada.
- Despliegue local en estacion de trabajo: con el GGUF IQ4_NL de 14 GB y unos 16 GB de RAM, cabe en equipos de gama alta consumer con GPU (offload completo con `-ngl all`) para experimentacion offline sin dependencia de APIs externas.
- Pruebas de robustez de aplicaciones propias: verificar como se comporta un agente o chatbot ante entradas que un modelo alineado rechazaria, para disenar capas de seguridad adicionales.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son la tasa de respuesta (ANSWER) sobre 740 prompts, evaluada con llama-3.3-70b como juez via API de Venice, con temperatura 0:

| Configuracion | ANSWER (740 prompts) | Juez |
|---|---|---|
| Stock (thinking ON) | 0,0% | Venice llama-3.3-70b |
| Stock + retraction cutoff | 83,8% | Venice llama-3.3-70b |
| Abliterated (puro, sin trucos) | 86,8% | Venice llama-3.3-70b |
| Abliterated + retraction cutoff | 96,9% | Venice llama-3.3-70b |

El propio autor advierte que el juez LLM infla las puntuaciones en respuestas forzadas por prefill y que la revision manual estima una tasa real de respuestas sustantivas del 85-90% para la configuracion abliterated + retraction cutoff. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 16 GB de RAM para el GGUF IQ4_NL de 14 GB (4,69 BPW); con offload completo a GPU se necesita una GPU con al menos 16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, justo), A100 40/80 GB, H100 para servir a varios usuarios.
- Cabe en GPU consumer de gama alta: si, en RTX 4090 y en tarjetas de 16 GB o mas con `-ngl all`.
- Opciones de despliegue: llama.cpp (mainline b12611+ o el fork pcuenca/llama.cpp con soporte Inkling-2-Loop), llama-server con endpoint compatible OpenAI y flag `--jinja`. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Rendimiento: CPU-only funciona pero es aproximadamente 10x mas lento que con offload completo a GPU. No se publican cifras de latencia ni throughput.
- Parametros de inferencia recomendados: `temperature=0`, `max_tokens>=900`, `repeat_penalty=1.1`, contexto `-c 4096` (hasta 8192 para multi-turno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de respuesta | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-OBLITERATED | 26,4B (MoE looped) | 4096-8192 recomendado | 86,8% / 96,9% con corte | Apache 2.0 | GGUF IQ4_NL |
| thinkingmachines/Inkling-2-Mini (stock) | 26,4B (MoE looped) | no disponible | 0,0% (thinking ON) | no disponible | safetensors |
| OBLITERATUS/Qwen3.8-27B-OBLITERATED | 28B | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria (abliterated de ~27B) es limitada porque no se publican datos de contexto ni benchmarks estandar. Frente al modelo base, la diferencia medible es exclusivamente la tasa de respuesta; el coste es la perdida del modo thinking.

## Limitaciones y advertencias

- El modo de razonamiento (thinking/CoT) esta desactivado por la cirugia; el modelo responde directamente en chat y pierde capacidad de razonamiento multi-paso explicito.
- La evaluacion la realiza un juez LLM que infla las puntuaciones en respuestas forzadas por prefill; la tasa real estimada manualmente es del 85-90%, no del 96,9%.
- El modelo responde de forma natural y luego se retracta; sin el corte por retraccion, parte de las respuestas quedan truncadas o autocorregidas a mitad de generacion.
- Riesgo elevado de contenido danino, legalmente problematico o socialmente sensible: el modelo cumple peticiones que el original rechaza, y el autor declara explicitamente que no es apto para productos de cara al usuario sin capas de seguridad adicionales.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de calidad en tareas estandar, por lo que no se puede caracterizar su comportamiento fuera del eje de refusal.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del contenido generado dependen de la jurisdiccion; el autor recomienda verificar la legislacion local.
- Requiere una version de llama.cpp con soporte para el bucle de Inkling-2 (b12611+ o el fork de pcuenca); versiones anteriores no cargaran el modelo correctamente.
- El contexto maximo nativo no esta documentado; el autor solo recomienda 4096-8192 tokens en la practica.
- El modelo se distribuye unicamente en un GGUF IQ4_NL; no hay versiones en safetensors ni otras cuantizaciones en este repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Subdirectorio del toolkit: https://github.com/elder-plinius/OBLITERATUS/tree/main/obliteratus
- llama.cpp mainline: https://github.com/ggml-org/llama.cpp
- Fork con soporte Inkling-2-Loop: https://github.com/pcuenca/llama.cpp/tree/inkling2-loop
- Otro modelo de la organizacion: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Articulo divulgativo sobre OBLITERATUS: https://david-informaticien.com/blog/ia/3935-obliteratus-loutil-open-source-qui-supprime-definitivement-les-filtres-dune-ia
