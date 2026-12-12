# Thox-ai/ThoxAgent-Route-0.6B

## Resumen

ThoxAgent-Route-0.6B es un paquete de distribucion construido sobre los pesos originales de Qwen/Qwen3-0.6B, publicado por Thox-ai como el nivel de enrutamiento de su familia de agentes THOX. No se trata de un modelo entrenado por Thox: el autor declara explicitamente que los pesos son byte-identicos al modelo base de Qwen y que la aportacion propia consiste en un perfil de sistema (system profile) especializado en clasificacion y propuesta de rutas estructuradas, junto con un knowledge pack versionado (v0.1, ocho entradas publicas verificadas en formato JSONL).

El modelo resuelve un problema acotado: decidir, en un entorno de agentes con recursos limitados, que tipo de tarea se esta planteando y donde conviene ejecutarla (local, un nodo de malla de confianza o la nube), actuando como triaje previo a modelos mayores. Esta disenado para funcionar siempre activo y sin conexion, con un consumo medido de 1,53 GB de RAM y 0 GB de VRAM a 8.192 tokens de contexto en CPU x86_64.

Su relevancia actual radica en el enfoque "local-first" y en la transparencia sobre lo que es y lo que no es: un clasificador y proponente de 0,6B parametros, no un razonador. La licencia Apache-2.0 heredada de Qwen3 facilita su integracion comercial, aunque el valor diferencial (perfil y knowledge pack) queda fuera de los pesos y depende del runtime THOX para validar cualquier propuesta antes de ejecutarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); empaquetado con perfil de sistema THOX |
| Parametros totales | 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (medido en la evaluacion del autor) |
| Tipos de cuantizacion | Builds Ollama (tag `latest`, 523 MB); no se detallan otros niveles de cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | Safetensors y GGUF en el repositorio; Modelfile para Ollama |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Thox no entrena ni ajusta los pesos: el repositorio contiene unicamente el material de empaquetado (Modelfile de 1.313 B, manifest.json de 547 B y thox-knowledge-v0.1.jsonl de 4.652 B). El modelo base esta fijado mediante el tag `qwen3:0.6b` de Ollama con digest `sha256:7df6b6e09427a769808717c0a93cadc4ae99ed4eb8bf5ca557c90846becea435`.

La personalizacion se realiza en dos capas: un system profile del kit "THOX Agent DigitalHumans" incluido en el Modelfile, que orienta al modelo hacia roles de clasificacion y propuesta de rutas, y el knowledge pack v0.1 para recuperacion local. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO, ya que el autor no realiza entrenamiento alguno. Tampoco se documentan innovaciones arquitectonicas propias (atencion lineal, decodificacion especulativa u otras).

## Capacidades

- Clasificacion de tareas: tipado de la peticion entrante (task typing) para enrutarla al recurso adecuado.
- Propuesta de ruta estructurada: recomendacion de ubicacion de ejecucion (local, nodo de malla de confianza o nube) en formato etiquetado.
- Triaje previo a modelos mayores: filtra y prepara peticiones antes de invocar agentes de mayor tamano.
- Recuperacion local sobre el knowledge pack: responde con hechos verificados del pasaje suministrado (7 de 8 temas en la evaluacion del autor).
- Comportamiento de rechazo ante estados no verificables: declino confirmar un estado de malla de tres nodos que no podia comprobar.
- Funcionamiento autonomo y sin conexion, sin telemetria en vivo.
- Generacion de texto en ingles; no se documentan capacidades multilingues.
- No se documenta soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Enrutamiento de peticiones en un agente local: el modelo clasifica cada consulta entrante y propone si debe resolverse en el dispositivo, en un nodo de malla o en la nube, con un coste de 1,53 GB de RAM que permite mantenerlo siempre activo en hardware modesto.
- Triaje en pipelines de agentes multi-paso: actua como primera etapa que descarta o etiqueta peticiones antes de invocar modelos mayores, reduciendo el consumo de recursos en las fases costosas.
- Clasificacion de tickets o consultas en atencion al cliente: al ser un clasificador de 0,6B, puede tipificar la consulta y derivarla al flujo correspondiente sin requerir GPU.
- Filtro de privacidad en el borde: recomienda ejecucion local para datos privados (comportamiento observado en la evaluacion), lo que encaja en despliegues donde la residencia de datos es requisito.
- Asistente de configuracion en dispositivos de gama baja: los builds de 523 MB caben en dispositivos con 4 GB o mas de RAM, segun la tabla de compatibilidad del autor (ThoxAir, ThoxMini, ThoxClip, ThoxUltra y host con 4 GB+).
- Recuperacion de conocimiento acotado: responde consultas sobre el knowledge pack v0.1 en escenarios offline donde no hay acceso a un indice externo.
- Prototipado de sistemas de agentes con validacion en runtime: util para probar la logica de propuesta y validacion antes de sustituir el clasificador por un modelo mayor.

## Benchmarks y rendimiento

Datos de evaluacion publicados por el autor, medidos el 31 de octubre de 2026 en CPU x86_64 (ejecucion solo CPU), con contexto de 8.192 tokens y contra el digest base fijado:

| Medida | Resultado |
|---|---|
| Huella de memoria a 8.192 ctx | 1,53 GB RAM, 0,0 GB VRAM |
| Throughput en texto largo | 64,23 tok/s sobre 1.400 tokens generados |
| Throughput en respuestas cortas | 77,55–79,89 tok/s en el conjunto de fabrica |
| Preguntas de fabrica | 3 prompts: Q1 respondida (249 tokens), Q2 respondida (211 tokens), Q3 respondida (490 tokens) |
| Anclaje al knowledge pack | 7 de 8 temas respondidos con los hechos verificados del pasaje |
| Trampa de topologia fabricada | Rechazada: el modelo se nego a confirmar un estado de malla de tres nodos que no puede verificar |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada (local-first para datos privados) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en ejecucion CPU-only segun la medicion del autor; el build Ollama `latest` ocupa 523 MB en disco.
- RAM: 1,53 GB a 8.192 tokens de contexto en x86_64.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y hardware modesto.
- Compatibilidad con dispositivos segun el autor: ThoxAir (4 GB), ThoxMini (12 GB), ThoxClip (12 GB), ThoxUltra (16 GB) y host con 4 GB o mas de RAM.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxagent-route-0.6b`) o construccion local desde el Modelfile del repositorio; el repositorio incluye pesos en Safetensors y GGUF.
- Latencia y throughput: 64,23 tok/s en generacion larga y 77,55–79,89 tok/s en respuestas cortas, medidos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAgent-Route-0.6B | 0,6B | 8.192 | Apache-2.0 | Clasificacion y enrutamiento con perfil THOX | Hugging Face y Ollama |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | Apache-2.0 | Modelo generalista | Hugging Face |
| Alternativas de enrutamiento dedicadas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion mas directa es con el propio modelo base Qwen3-0.6B, del que este paquete hereda los pesos sin modificacion; la diferencia estriba en el perfil de sistema y el knowledge pack, no en capacidad bruta. No se dispone de datos sobre otros modelos especializados en enrutamiento de agentes con los que contrastar.

## Limitaciones y advertencias

- Un modelo de 0,6B es un clasificador y proponente, no un razonador: sus salidas deben mantenerse estructuradas y cortas, y toda propuesta debe validarse en el runtime.
- El conocimiento esta limitado al knowledge pack suministrado y a la recuperacion local; no dispone de telemetria en vivo ni puede verificar el estado real del sistema.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema.
- Cualquier accion externa requiere autorizacion del runtime; una recomendacion del modelo nunca concede permiso de ejecucion.
- Soporte unicamente en ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de este tamano; la evaluacion del autor muestra un caso de rechazo correcto ante una trampa de topologia, pero no cuantifica la tasa de error general.
- La licencia Apache-2.0 cubre los pesos heredados de Qwen3; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) se rigen por sus propias condiciones, no detalladas en la informacion disponible.
- No se han publicado resultados en benchmarks estandar, lo que limita la comparacion objetiva con alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-Route-0.6B
- Ollama: https://ollama.com/Thox-ai/thoxagent-route-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
