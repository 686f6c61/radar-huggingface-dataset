# sangwan001/needle3

## Resumen

Needle 3 es un modelo de lenguaje orientado a la inferencia en dispositivo (on-device) desarrollado por Cactus Compute, publicado en Hugging Face bajo el identificador `sangwan001/needle3`. Su proposito principal es el tool calling, la funcion calling, la extraccion estructurada y la generacion de embeddings de texto en dispositivos de consumo, incluyendo entornos de borde y navegador mediante WebAssembly. El repositorio ocupa 0,3 GB, lo que sugiere un modelo de muy pequeno tamano, coherente con la etiqueta del proyecto "sub-50mb super intelligence for consumer devices".

El modelo se distribuye a traves de la libreria `cactus-compute`, un runtime propio que descarga y cachea el motor y los pesos en el primer uso. El repositorio incluye un artefacto `needle3.cact` y un checkpoint en formato safetensors en `checkpoints/needle3.safetensors`. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de Needle 3 radica en su enfoque en eficiencia extrema: frente a modelos de miles de millones de parametros, apuesta por un modelo compacto especializado en tareas estructuradas (function calling, extraccion) que puede ejecutarse localmente en dispositivos sin GPU dedicada. No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni longitud de contexto en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye un artefacto `.cact` propio del runtime Cactus) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`checkpoints/needle3.safetensors`) y `.cact` (`needle3.cact`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la model card disponible. El modelo se enmarca en el ecosistema Cactus Compute, cuyo runtime esta disenado para ejecucion en dispositivo y en navegador mediante WebAssembly, con soporte de cuantizacion. El tamano del repositorio (0,3 GB) y la referencia del proyecto a modelos "sub-50mb" indican un diseno de muy baja huella, aunque no se especifica si los 0,3 GB corresponden a los pesos completos o a artefactos adicionales del runtime.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card remite a la web del proyecto para detalles de benchmarks y del modelo.

## Capacidades

- Tool calling y function calling: el modelo esta disenado especificamente para invocar herramientas definidas por el usuario, como muestra el ejemplo con `@cactus.tool` y `cactus.Cactus(tools=[...])`.
- Extraccion estructurada: orientado a convertir texto libre en estructuras de datos, segun la guia "structured extraction with needle".
- Generacion de embeddings de texto: la model card lo describe como modelo para tool calling, extraccion estructurada y embeddings.
- Ejecucion on-device y en edge: pensado para dispositivos de consumo, con soporte de WebAssembly y cuantizacion.
- Integracion con agentes: el runtime permite construir un agente que ejecuta herramientas y devuelve resultados estructurados (`agent.run(...)["results"]`).
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistentes locales en navegador: gracias al soporte WebAssembly y a su tamano reducido, el modelo puede ejecutarse en el cliente sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Extraccion de datos estructurados en formularios: convertir texto libre de usuarios en JSON con campos definidos, usando la funcionalidad de structured extraction descrita por el proyecto.
- Automatizacion de function calling en aplicaciones moviles: integrar el modelo en apps iOS/Android para decidir que herramienta invocar (calendario, clima, contactos) sin depender de la nube.
- Agentes de borde para IoT: ejecutar un agente ligero en dispositivos con recursos limitados que traduzca comandos en lenguaje natural a llamadas a APIs locales.
- Preprocesado de pipelines RAG: usar los embeddings del modelo para indexar y recuperar documentos en un entorno local sin coste de API.
- Prototipado rapido de agentes con Python: el paquete `cactus-compute` permite definir herramientas con decoradores y probar agentes en pocas lineas, util para validar flujos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la web del proyecto (`https://cactuscompute.com/needle`) para consultar benchmarks, pero no se incluyen cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tamano del repositorio (0,3 GB) y el enfoque "sub-50mb" del proyecto, es plausible que quepa en memoria de dispositivos moviles y navegadores, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; el diseno apunta a CPU y aceleracion en dispositivo, no a GPU de datacenter.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: runtime propio `cactus-compute` (Python), con soporte de WebAssembly segun los tags. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria (modelos pequenos para tool calling on-device).

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion no cuantificado; al ser un modelo de muy pequeno tamano, es esperable una menor robustez en tareas abiertas, aunque no hay datos que lo confirmen.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento adecuado en castellano.
- Longitud de contexto desconocida, lo que limita la planificacion de casos de uso con entradas largas.
- Dependencia del runtime propietario `cactus-compute` y del formato `.cact`; la portabilidad a otros motores de inferencia no esta documentada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime Cactus y de los binarios distribuidos por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sangwan001/needle3
- Web del proyecto Needle: https://cactuscompute.com/needle
- Repositorio Cactus: https://github.com/cactus-compute/cactus
- Runtime y binarios: https://huggingface.co/Cactus-Compute/cactus
- Guia de API Python: https://cactuscompute.com/blog/needle-python-docs
- Diseno de herramientas: https://cactuscompute.com/blog/designing-tools-for-needle
- Extraccion estructurada: https://cactuscompute.com/blog/structured-extraction-with-needle
- Fine-tuning: https://cactuscompute.com/blog/finetuning-needle
