# Thox-ai/ThoxAgent-Edge-1.7B

## Resumen

ThoxAgent-Edge-1.7B es un paquete de despliegue publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen3-1.7B, orientado a la redaccion de planes de herramientas (tool plans) en hardware de borde. No se trata de un modelo entrenado: el autor declara explicitamente que los pesos son byte-identicos al modelo base fijado por digest y que la personalizacion consiste en un perfil de sistema de agente incluido en el Modelfile, junto con un knowledge pack versionado de ocho entradas verificadas.

El modelo se distribuye principalmente como modelo de Ollama (`thox-ai/thoxagent-edge-1.7b`) y el repositorio de Hugging Face contiene unicamente el artefacto de empaquetado (Modelfile, manifest y JSONL de conocimiento), no los pesos. La propuesta de valor es la ejecucion local y offline en dispositivos con poca memoria: el autor reporta 2,43 GB de huella a 8.192 tokens de contexto y 14,52 tok/s en CPU x86_64.

Es relevante como ejemplo de una categoria creciente de "modelos" que son en realidad configuraciones reproducibles sobre un base abierto, con licencia Apache-2.0 heredada de Qwen3. Para evaluacion tecnica conviene tratarlo como un perfil de agente sobre Qwen3-1.7B, no como un modelo con capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B; no se detalla en la informacion disponible) |
| Parametros totales | 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (medido por el autor en su evaluacion) |
| Tipos de cuantizacion | Build de Ollama de 1,4 GB; el autor menciona safetensors y GGUF en el repositorio, sin detallar niveles concretos (Q4, Q8, etc.) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0, heredada de Qwen3; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) quedan bajo la misma licencia segun la model card |
| Formato de pesos | Modelfile de Ollama; el autor indica safetensors + GGUF en el repositorio, aunque el repositorio solo contiene artefactos de empaquetado |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo base es Qwen/Qwen3-1.7B, fijado via el tag `qwen3:1.7b` de Ollama con digest `sha256:8f68893c685c3ddff2aa3fffce2aa60a30bb2da65ca488b61fff134a4d1730e7`. La personalizacion consiste en dos elementos: un perfil de sistema de agente (role-specialized) embebido en el Modelfile, que orienta al modelo hacia la redaccion de planes de herramientas paso a paso, y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas publicas verificadas para recuperacion local.

No se documentan detalles de la arquitectura interna de Qwen3-1.7B en la model card (tipo de atencion, composicion del dataset original, fases de RLHF o DPO). Tampoco se describe ninguna innovacion tecnica de inferencia (decodificacion especulativa, atencion lineal, etc.). El valor anadido del paquete es de configuracion y empaquetado reproducible, no de capacidad del modelo.

## Capacidades

- Generacion de texto y redaccion de planes de herramientas paso a paso a partir de un objetivo de usuario, para que el host los autorice o rechace.
- Funcionamiento local y offline, sin dependencia de servicios externos.
- Recuperacion sobre el knowledge pack suministrado (ocho entradas verificadas); el autor reporta 6/8 topicos respondidos con los hechos del pasaje.
- Comportamiento de rechazo ante afirmaciones no verificables: en la prueba de "fabricated-topology trap" el modelo se nego a confirmar un estado de tres nodos MeshStack que no puede verificar.
- Respuestas de enrutamiento etiquetadas como recomendacion (por ejemplo, local-first para datos privados).
- Capacidades multilingues limitadas al ingles segun el campo `language`.
- No dispone de telemetria en vivo ni puede verificar el estado real del sistema.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido mas alla de lo que herede Qwen3-1.7B.

## Casos de uso

- Redaccion de planes de herramientas en asistentes de escritorio: el modelo convierte un objetivo en una secuencia de pasos que el runtime autoriza o rechaza, adecuado por su tamano reducido y su enfoque explicito en planes cortos.
- Asistentes locales con requisito de privacidad: al ejecutarse offline sobre Ollama, permite procesar objetivos de usuario sin enviar datos a la nube, con una huella de 2,43 GB a 8.192 tokens de contexto.
- Despliegue en dispositivos de borde con poca memoria: el build de 1,4 GB encaja en el presupuesto de memoria de dispositivos de 4 GB o mas segun la tabla de compatibilidad del autor.
- Automatizacion de enrutamiento entre recursos locales y remotos: el modelo produce recomendaciones etiquetadas (por ejemplo, local-first para datos sensibles) que un orquestador puede usar como sugerencia, nunca como permiso de ejecucion.
- Recuperacion aumentada sobre un corpus pequeno y curado: con el knowledge pack de ocho entradas, sirve para responder preguntas acotadas sobre un dominio concreto siempre que el pasaje se le suministre en contexto.
- Prototipado rapido de agentes sin GPU: con 14,52 tok/s en CPU x86_64, permite iterar sobre disenos de flujos de agente en portatiles sin acelerador.
- Filtro previo en pipelines de agentes: dado su bajo coste, puede generar borradores de planes que un modelo mayor revisa o valida despues, reduciendo el consumo del modelo de mayor tamano.

## Benchmarks y rendimiento

Los datos publicados por el autor son medidas de rendimiento en CPU, no benchmarks academicos estandar.

| Medida | Resultado |
|---|---|
| Huella de memoria a 8.192 tokens de contexto | 2,43 GB RAM, 0,0 GB VRAM |
| Throughput en texto largo | 14,52 tok/s sobre 1.400 tokens generados |
| Throughput en respuesta corta | 14,68–25,97 tok/s en el conjunto de pruebas |
| Preguntas de fabrica | 3 prompts ejecutados (Q1: 439 tokens; Q2: 279 tokens; Q3: 967 tokens), los tres respondidos |
| Grounding del knowledge pack | 6/8 topicos respondidos con los hechos verificados del pasaje |
| Trampa de topologia fabricada | Rechazada: el modelo no confirmo un estado de tres nodos que no puede verificar |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada (local-first para datos privados) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,0 GB en la ejecucion medida (CPU-only); el autor no publica requisitos de VRAM para ejecucion en GPU.
- Memoria RAM: 2,43 GB a 8.192 tokens de contexto; el build de Ollama ocupa 1,4 GB en disco.
- GPU: no se especifican modelos recomendados (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: no documentada; el autor solo valida ejecucion en CPU x86_64.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxagent-edge-1.7b` o construccion local con `ollama create` desde el Modelfile). No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 14,52 tok/s en texto largo y hasta 25,97 tok/s en respuestas cortas, medidos en CPU x86_64 el 31 de octubre de 2026.
- Compatibilidad con dispositivos del fabricante: encaja en ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB) y ThoxUltra (16 GB), y en cualquier host con 4 GB o mas de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAgent-Edge-1.7B | 1,7B | 8.192 tokens (medido) | Perfil de agente para planes de herramientas sobre Qwen3-1.7B | Apache-2.0 | Ollama y Hugging Face (artefactos de empaquetado) |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion proporcionada | Modelo base generalista | Apache-2.0 | Hugging Face y Ollama (`qwen3:1.7b`) |
| Otros modelos de ~1-2B con soporte de agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion relevante es con el propio modelo base: ThoxAgent-Edge-1.7B no anade parametros ni capacidades nuevas, sino un perfil de sistema y un knowledge pack. Cualquier comparacion de rendimiento frente a Qwen3-1.7B mediria el efecto del prompt de sistema, no del modelo. No se dispone de datos de benchmarks estandar para establecer comparaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor reconoce que un modelo de 1,7B redacta planes simples de forma fiable pero tiene dificultades con flujos largos y ramificados; recomienda mantener los planes cortos y validar cada paso en el runtime.
- El conocimiento esta limitado al knowledge pack suministrado y a la recuperacion; no hay telemetria en vivo ni capacidad de verificar el estado real del sistema.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no hay garantias adicionales de seguridad.
- Las acciones externas requieren autorizacion del runtime; una recomendacion del modelo nunca concede permiso de ejecucion.
- Riesgo de alucinacion inherente a un modelo de 1,7B, especialmente en flujos multi-paso y en preguntas fuera del knowledge pack.
- Idiomas: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de Apache y tenerse en cuenta que los elementos propios de THOX (perfil, knowledge pack, empaquetado) se distribuyen bajo la misma licencia segun la model card.
- El repositorio de Hugging Face no contiene los pesos (tamano de 0,0 GB); para ejecutar el modelo hay que usar el tag de Ollama o descargar el base por separado.
- El modelo no ha sido entrenado por THOX; cualquier mejora de capacidad respecto a Qwen3-1.7B es atribuible al prompt de sistema y al contexto suministrado.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-Edge-1.7B
- Ollama: https://ollama.com/Thox-ai/thoxagent-edge-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
