# pinatcha/travel-agent-qwen3-gguf

## Resumen

travel-agent-qwen3-gguf es una adaptacion especializada del modelo Qwen3-1.7B de Alibaba, publicada por el usuario pinatcha (vinculado al proyecto multilingual-travel-assistant en GitHub). No se trata de un modelo de proposito general, sino de un componente de "query understanding" dentro de un asistente de agencia de viajes multilingue (frances, ingles y arabe): recibe el prompt de sistema del proyecto y devuelve un unico objeto JSON compacto que representa entre una y tres peticiones, cada una con su subcategoria y sus slots rellenados.

Tecnicamente es un Qwen3-1.7B (1.720.574.976 parametros) al que se le ha fusionado un adaptador LoRA y que se ha cuantizado a Q8_0 para su ejecucion con llama.cpp sobre CPU. El repositorio ocupa 1,8 GB y emplea la licencia Apache 2.0, la misma del modelo base. El modelo esta pensado para decodificacion restringida (constrained decoding) contra un esquema JSON definido en el proyecto, con la plantilla de chat de Qwen3 y el modo de pensamiento desactivado.

Su relevancia es acotada pero clara: demuestra el patron de destilar un modelo pequeno (1,7B) hacia una tarea estructurada concreta, de modo que pueda ejecutarse en CPU sin GPU y con latencia aceptable, integrándose como primera etapa de un pipeline mayor de atencion al viajero. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-1.7B base) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Frances, ingles y arabe (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre el modelo base se entreno un adaptador LoRA (publicado de forma separada como pinatcha/travel-agent-qwen3-lora, commit 6eaafc1) que posteriormente se fusiono en los pesos del modelo base (commit 70d244c) y se cuantizo a Q8_0 con llama.cpp (commit f5e6915, llama-cpp-python 0.3.38). El resultado es un unico fichero GGUF con SHA256 b9f017d178767c4dd31407dfee57d62fab51ee60b802a37ed57c20d24ee94374.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. Lo que si se especifica es el contrato de inferencia: se debe usar la plantilla de chat de Qwen3 con la opcion enable_thinking desactivada (etiquetas think deshabilitadas) y decodificacion restringida contra el esquema JSON del proyecto, lo que garantiza que la salida sea siempre un objeto ParsedQuery valido. Esta combinacion de modelo pequeno mas gramatica forzada es la innovacion practica del artefacto: reduce el problema de generacion libre a un problema de extraccion estructurada.

## Capacidades

- Comprension de consultas de viaje: transforma lenguaje natural en un objeto JSON ParsedQuery con entre una y tres peticiones.
- Segmentacion en subcategorias: cada peticion se etiqueta con una subcategoria y se rellenan sus slots correspondientes.
- Multilinguee limitado: entrenado para frances, ingles y arabe.
- Salida estructurada garantizada: disenado para decodificacion restringida contra un esquema JSON, no para texto libre.
- Ejecucion en CPU: cuantizacion Q8_0 y formato GGUF para llama.cpp / llama-cpp-python.
- Modo sin razonamiento: se usa con enable_thinking=False, priorizando latencia y formato sobre cadenas de pensamiento.
- No se documentan capacidades de tool calling generico, agentes multi-paso, vision ni audio.

## Casos de uso

- Front-end de un asistente de viajes: el modelo actua como primera etapa del pipeline, convirtiendo la frase del usuario en una estructura ParsedQuery que las etapas posteriores (busqueda de vuelos, hoteles, reservas) pueden consumir directamente.
- Extraccion de slots en formularios conversacionales: a partir de una consulta como "quiero un vuelo a Tunez en agosto para dos personas", el modelo rellena los slots de destino, fecha y numero de viajeros en JSON.
- Enrutado de intenciones: la subcategoria asignada a cada peticion permite dirigir la conversacion al microservicio adecuado dentro de una arquitectura de agentes.
- Desambiguacion de peticiones multiples: al soportar de una a tres peticiones por turno, permite procesar consultas compuestas ("vuelo y hotel para la misma semana") en una sola pasada.
- Despliegue en infraestructura sin GPU: al ejecutarse en CPU con llama.cpp, encaja en entornos de bajo coste o en el borde (edge) donde no hay aceleradores disponibles.
- Prototipado rapido de asistentes verticales: sirve como plantilla para adaptar Qwen3-1.7B a otros dominios estructurados mediante LoRA y cuantizacion Q8_0.
- Atencion multilingue en agencia de viajes: cubre consultas en frances, ingles y arabe con un unico modelo de 1,7B, simplificando el mantenimiento frente a soluciones por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado en Q8_0, el fichero ronda 1,8 GB; la inferencia puede ejecutarse integramente en CPU con unos 2 GB de RAM disponibles.
- GPU recomendadas: no requiere GPU; en caso de usarse, cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp y llama-cpp-python 0.3.38 (version con la que se genero y valido el artefacto); compatible con Ollama y otros runners basados en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ejecutarse en CPU con un modelo de 1,7B en Q8_0, se espera una latencia de decodificacion moderada, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| travel-agent-qwen3-gguf | ~1,7B | no disponible | GGUF Q8_0 | Apache 2.0 | Extraccion JSON para viajes (fr/en/ar) |
| Qwen/Qwen3-1.7B (base) | ~1,7B | no disponible | safetensors | Apache 2.0 | Proposito general, multilingue |
| pinatcha/travel-agent-qwen3-lora | ~1,7B | no disponible | adaptador LoRA | Apache 2.0 | Misma tarea, sin cuantizar ni fusionar |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; las unicas referencias documentadas son el modelo base y el adaptador del mismo autor.

## Limitaciones y advertencias

- Modelo de tarea unica: no es un asistente conversacional general; fuera del contrato ParsedQuery su utilidad es marginal.
- Dependencia del prompt de sistema: el comportamiento correcto exige el prompt de sistema del proyecto y la decodificacion restringida; sin ellos la calidad de la salida no esta garantizada.
- Cobertura linguistica limitada a frances, ingles y arabe; el castellano no esta entre los idiomas declarados.
- Riesgo de alucinacion en los slots: al ser un modelo pequeno, puede inventar valores de fecha, destino o numero de viajeros si la consulta es ambigua; conviene validar el JSON contra el esquema y contra reglas de negocio.
- Sin datos de entrenamiento publicados: no se puede evaluar la composicion del dataset ni el riesgo de sesgos especificos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precision en la extraccion de slots.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene conservar los avisos de licencia del modelo base.
- Repositorio sin traccion (0 descargas, 0 likes en el momento de la consulta): no hay validacion de la comunidad ni historial de incidencias.

## Enlaces

- Hugging Face: https://huggingface.co/pinatcha/travel-agent-qwen3-gguf
- Adaptador LoRA: https://huggingface.co/pinatcha/travel-agent-qwen3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo y prompt de sistema: https://github.com/taghoutii/multilingual-travel-assistant
