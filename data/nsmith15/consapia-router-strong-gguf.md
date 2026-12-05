# Nsmith15/consapia-router-strong-GGUF

## Resumen

Consapia router (strong) es un modelo de lenguaje especializado en enrutamiento de consultas, desarrollado por Nsmith15 y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (fine-tuning) del modelo microsoft/Phi-4-mini-instruct, un transformer denso de aproximadamente 3.836 millones de parametros, distribuido exclusivamente en formato GGUF cuantizado Q4_K_M con calibracion mediante importance matrix (imatrix) para uso con llama.cpp y wllama.

La funcion del modelo es concreta y acotada: recibe una pregunta del usuario y la transforma en un plan JSON compuesto por entre 2 y 6 subtareas tipadas. Es, por tanto, un componente de orquestacion pensado para encadenarse con otros modelos o agentes dentro de una arquitectura mayor, no un modelo de proposito general. Esta especializacion lo aleja de los benchmarks clasicos de conocimiento y lo acerca a tareas de descomposicion y planificacion.

Su relevancia actual radica en dos factores: por un lado, el tamano reducido (unos 5 GB de repositorio en Q4_K_M) permite desplegarlo en entornos con recursos limitados o incluso en el navegador via wllama; por otro, la fragmentacion del GGUF en partes de 64 MB facilita la descarga paralela desde clientes web. No obstante, la informacion publica disponible es muy escasa: no hay datos de benchmarks, idiomas declarados ni detalles sobre el dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de microsoft/Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con importance matrix (imatrix); unica cuantizacion publicada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en partes de 64 MB, indexadas en `consapia-gguf.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de microsoft/Phi-4-mini-instruct, un transformer denso de aproximadamente 3.800 millones de parametros. Sobre esa base se ha realizado un ajuste fino orientado a una tarea especifica: la conversion de una unica pregunta en un plan estructurado en JSON con entre 2 y 6 subtareas tipadas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en el formato de distribucion: los pesos GGUF se han cuantizado a Q4_K_M con calibracion por importance matrix y se han troceado en partes de 64 MB, de modo que un cliente web (wllama) pueda lanzar descargas paralelas y reducir la latencia de carga. El repositorio incluye un fichero `consapia-gguf.json` que enumera todas las partes necesarias para reconstruir el modelo. No se documentan innovaciones en atencion, decodificacion especulativa ni esquemas hibridos.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Phi-4-mini-instruct.
- Enrutamiento de consultas: transforma una pregunta en un plan JSON de 2 a 6 subtareas tipadas.
- Salida estructurada en JSON, apta para consumo programatico por parte de orquestadores y agentes.
- Ejecucion local en llama.cpp y wllama (entorno navegador) gracias al formato GGUF y al troceado en partes.
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Tool calling / function calling: no documentado de forma explicita; la salida JSON de subtareas tipadas puede interpretarse como un mecanismo afín, pero no se confirma soporte nativo.
- Razonamiento multi-paso y agentes: orientado a la fase de planificacion, no a la ejecucion de las subtareas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Orquestacion de pipelines multi-agente: el modelo recibe la consulta inicial del usuario y emite un plan JSON con subtareas tipadas que un orquestador distribuye entre agentes especializados. Su tamano reducido permite ejecutarlo como primer eslabon sin coste elevado.
- Enrutamiento en asistentes con multiples herramientas: dada una pregunta, el modelo decide que 2-6 subtareas componen la respuesta y de que tipo son, lo que permite seleccionar despues la herramienta o modelo adecuado para cada una.
- Despliegue en navegador con wllama: gracias a la cuantizacion Q4_K_M y al troceado en partes de 64 MB, puede ejecutarse del lado del cliente para enrutar consultas antes de enviarlas a un backend, reduciendo llamadas innecesarias a la API.
- Preprocesado de consultas en sistemas RAG: el plan JSON generado puede usarse para descomponer una pregunta compleja en subconsultas que se lancen contra un indice vectorial, mejorando la cobertura de recuperacion.
- Clasificacion y descomposicion de tickets de soporte: en un sistema de atencion al cliente, el router traduce el mensaje del usuario en subtareas tipadas (consulta de pedido, gestion de devolucion, etc.) que se encaminan a los flujos correspondientes.
- Prototipado rapido de agentes en local: al ser un GGUF de ~5 GB, se puede integrar en un entorno de desarrollo con llama.cpp para iterar sobre la logica de planificacion sin depender de servicios en la nube.
- Filtrado previo en entornos de bajos recursos: como paso intermedio que decide la complejidad de una consulta antes de invocar un modelo mayor, optimizando coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3-4 GB en Q4_K_M (unos 5 GB de repositorio incluyen el conjunto de partes; los pesos cuantizados ocupan aproximadamente 2,3-2,5 GB, mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.); en el extremo profesional, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, wllama (navegador), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI, que tipicamente requieren safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Consapia router (strong) | ~3,84 B | no disponible | GGUF Q4_K_M | MIT | Enrutamiento y planificacion JSON |
| microsoft/Phi-4-mini-instruct | ~3,8 B | no disponible | safetensors, GGUF | MIT | Proposito general, instrucciones |
| Modelos router especializados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros routers especializados no esta disponible en la informacion proporcionada. El referente mas cercano es el propio modelo base, del que este ajuste hereda arquitectura y tamano pero del que difiere en proposito (planificacion JSON frente a instrucciones generales).

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de enrutamiento y planificacion JSON su rendimiento puede degradarse respecto al modelo base.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad en la tarea de enrutamiento.
- Idiomas no declarados: se desconoce el soporte multilingue real; probablemente herede el del modelo base, pero no esta confirmado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de consultas largas.
- Riesgo de alucinacion en la generacion del JSON: el modelo puede producir subtareas mal tipadas o planes invalidos, por lo que se recomienda validacion de esquema en produccion.
- Unica cuantizacion disponible (Q4_K_M): no hay versiones de mayor precision para escenarios que la requieran.
- Distribucion en multiples partes: requiere cargar todas las partes listadas en `consapia-gguf.json`; una parte faltante o corrupta invalida el modelo.
- Licencia MIT, pero la model card remite a los ficheros LICENSE y NOTICE del modelo base para los terminos aplicables; conviene revisarlos antes de uso comercial.
- Escasa trazabilidad: cero likes y ~132 descargas en el momento de la consulta, sin documentacion sobre el dataset de ajuste ni proceso de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nsmith15/consapia-router-strong-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
