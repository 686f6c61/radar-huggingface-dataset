# Nsmith15/consapia-router-light-GGUF

## Resumen

Consapia router (light) es un modelo de lenguaje de 1.700 millones de parametros obtenido por ajuste fino de HuggingFaceTB/SmolLM2-1.7B-Instruct, publicado por el usuario Nsmith15 bajo licencia Apache 2.0. Su proposito no es la generacion de texto abierta, sino actuar como enrutador: recibe una unica pregunta y devuelve un plan JSON compuesto por entre dos y seis sub-tareas tipadas que un sistema mayor puede ejecutar despues. Es, por tanto, un componente de orquestacion para pipelines de agentes, no un modelo conversacional generalista.

El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M con calibracion mediante importance matrix, pensado para inferencia en llama.cpp y en el runtime wllama (WebAssembly), de modo que puede ejecutarse en el navegador. El repositorio esta troceado en partes de 64 MB para permitir descargas paralelas desde cliente web, y se acompana de un manifiesto `consapia-gguf.json` que enumera los fragmentos que deben cargarse.

La relevancia actual del modelo es acotada pero concreta: cubre el nicho de enrutamiento ligero y determinista en el borde (edge), donde no es viable invocar un modelo grande para decidir como descomponer una consulta. Con 1,7 mil millones de parametros y cuantizacion de 4 bits, el peso total ronda los 2,1 GB, lo que lo hace desplegable en hardware modesto y en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct; detalles internos no disponibles) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (calibrada con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio troceado en partes de 64 MB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, y ha sido ajustado finamente para una tarea de enrutamiento estructurado: transformar una pregunta en un plan JSON de dos a seis sub-tareas tipadas. La model card no documenta el volumen de datos de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencias; tampoco detalla hiperparametros ni la naturaleza exacta de las "sub-tareas tipadas".

La innovacion tecnica declarada se situa en el plano de la distribucion y el despliegue mas que en el de la arquitectura: cuantizacion Q4_K_M calibrada con importance matrix para preservar calidad en 4 bits, troceado del GGUF en fragmentos de 64 MB para descarga concurrente desde navegador, y compatibilidad con wllama (llama.cpp compilado a WebAssembly). No se mencionan mecanismos como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Enrutamiento de preguntas: convierte una consulta en un plan JSON estructurado de entre dos y seis sub-tareas tipadas.
- Salida estructurada: el formato de respuesta es JSON, adecuado para consumo programatico por parte de un orquestador.
- Base conversacional e instruccional: al derivar de SmolLM2-1.7B-Instruct, conserva capacidad de seguir instrucciones, aunque el ajuste fino esta orientado a la tarea de enrutamiento.
- Ejecucion en navegador: compatible con wllama y llama.cpp, lo que permite inferencia local en cliente web.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso y agentes: soporte indirecto, en tanto que produce planes de sub-tareas que un sistema externo ejecuta.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Orquestacion de agentes en el navegador: el modelo decide como descomponer la pregunta del usuario en sub-tareas antes de delegar en APIs o en un modelo mayor, ejecutandose integramente en el cliente mediante wllama y evitando enviar la consulta a un servidor.
- Enrutamiento previo a un LLM grande: actua como primera etapa de un pipeline que clasifica y descompone la consulta para que un modelo de mayor tamano solo procese las sub-tareas ya delimitadas, reduciendo coste por token.
- Clasificacion y planificacion en asistentes de soporte: dado que devuelve sub-tareas tipadas, permite dirigir cada parte de una consulta al sistema adecuado (base de conocimiento, herramienta de facturacion, escalado a humano) sin ambiguedad.
- Despliegue en entornos con recursos limitados: con unos 2,1 GB en Q4_K_M, puede ejecutarse en CPU o en GPU de gama baja donde un modelo de 7B o superior no cabe, sirviendo de router en dispositivos de borde.
- Prototipado rapido de pipelines multi-herramienta: el plan JSON de 2 a 6 sub-tareas encaja directamente como entrada de un grafo de ejecucion, lo que acelera la validacion de flujos agente antes de invertir en un modelo mayor.
- Filtrado y preprocesado en aplicaciones web offline-first: al cargarse por fragmentos de 64 MB y ejecutarse en WebAssembly, permite ofrecer descomposicion de consultas en aplicaciones que funcionan sin conexion o con conectividad intermitente.
- Enrutamiento en sistemas de recuperacion aumentada: el modelo puede separar una pregunta compleja en sub-consultas tipadas que se lanzan contra distintos indices o bases de datos vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para los pesos en Q4_K_M, mas overhead de contexto y runtime; en la practica, entre 2,5 y 3,5 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas como RTX 3050, RTX 4060 o superiores son suficientes. Tambien viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, wllama (WebAssembly, en navegador), Ollama y cualquier runtime compatible con GGUF. El repositorio esta troceado en partes de 64 MB que deben cargarse segun el manifiesto `consapia-gguf.json`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Consapia router light (este modelo) | 1,71 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Enrutamiento a plan JSON de 2-6 sub-tareas |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (segun model card del modelo base) | safetensors, GGUF | Apache 2.0 | Instrucciones generales, conversacional |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun model card del modelo base) | safetensors, GGUF | Apache 2.0 | Instrucciones generales, muy ligero |

La comparacion con el modelo base es la mas directa: Consapia router light sacrifica generalidad conversacional a cambio de una salida JSON estrictamente estructurada para enrutamiento, y anade cuantizacion calibrada y troceado para despliegue web. Frente a SmolLM2-360M-Instruct, el modelo de 360 M es mas ligero y rapido pero no esta especializado en planes de sub-tareas. No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta orientado a producir planes JSON de 2 a 6 sub-tareas; fuera de esa tarea su comportamiento puede degradarse respecto al modelo base.
- Sin datos de evaluacion: no hay benchmarks publicados que cuantifiquen la calidad del enrutamiento ni la tasa de JSON malformado.
- Riesgo de alucinacion estructural: como todo modelo generativo, puede emitir JSON invalido, tipos de sub-tarea no previstos o un numero de sub-tareas fuera del rango 2-6; en produccion conviene validar la salida contra un esquema.
- Idiomas no declarados: se desconoce el soporte multilingue real; el autor no especifica idiomas.
- Contexto no documentado: se desconoce la ventana de contexto efectiva tras el ajuste fino, lo que complica dimensionar el enrutamiento de preguntas largas.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a los archivos LICENSE y NOTICE del modelo base, que deben revisarse por si imponen condiciones adicionales.
- Madurez y adopcion: 92 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- Dependencia del manifiesto: el troceado en partes de 64 MB exige cargar todos los fragmentos listados en `consapia-gguf.json`; una carga parcial produce un modelo invalido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nsmith15/consapia-router-light-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama
