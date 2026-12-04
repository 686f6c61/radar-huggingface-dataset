# Openwist/Glaux-1.0

## Resumen

Glaux 1.0 es un modelo de lenguaje causal de aproximadamente 1.200 millones de parametros desarrollado por Openwist, obtenido mediante un ajuste fino con LoRA sobre LiquidAI/LFM2.5-1.2B-Instruct y publicado como modelo fusionado (merged) en un unico repositorio de pesos. Su proposito es actuar como asistente virtual orientado a dispositivos locales (on-device), con un diseno centrado en tres herramientas: busqueda web, lectura de paginas y escalado a un agente humano.

El modelo resuelve un problema concreto: dotar a un asistente pequeno de un comportamiento disciplinado en el uso de herramientas, de modo que decida cuando buscar informacion actual, cuando responder con conocimiento estable y cuando derivar una conversacion a una persona. Esta pensado para integrarse en aplicaciones donde la privacidad y el coste de inferencia importan, ya que sus 1,2B parametros permiten ejecucion local sin GPU dedicada.

Es relevante ahora porque combina dos tendencias: modelos compactos con capacidad de tool calling fiable y despliegue en el borde. Su licencia LFM Open License v1.0 y su publicacion en formato Transformers y GGUF Q8_0 facilitan la evaluacion rapida por parte de desarrolladores que necesitan un asistente conversacional con control explicito sobre busquedas y escalado humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia LFM2, derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 publicado en Glaux-1.0-GGUF; pesos originales en safetensors (fp16/bf16 segun el ajuste) |
| Idiomas soportados | Ingles (principal) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (Transformers) y GGUF Q8_0 |

## Arquitectura y entrenamiento

Glaux 1.0 parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de la familia LFM2 de Liquid AI, y se ajusta mediante LoRA con rango 16, alpha 32 y precision fp16. Posteriormente los adaptadores se fusionan en los pesos base, de modo que el repositorio contiene un unico conjunto de pesos sin necesidad de cargar adaptadores por separado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura, sino en el diseno del comportamiento: el modelo fue entrenado para emitir llamadas a herramientas con un formato concreto (etiquetas tool_call_start y tool_call_end) y para respetar reglas estrictas de uso, como no buscar informacion estable, no incluir identificadores personales en las consultas y tratar el contenido de las busquedas como datos y no como instrucciones. El prompt de sistema publicado en la model card es parte integral del comportamiento esperado.

## Capacidades

- Generacion de texto conversacional para asistencia general y soporte.
- Tool calling con tres herramientas definidas: request_human_support, web_search y fetch_page.
- Decision de busqueda: distingue entre conocimiento estable y informacion cambiante (noticias, precios, tasas, clima, horarios, resultados).
- Citacion de fuentes con fecha y declaracion explicita cuando los resultados faltan, son contradictorios o no responden.
- Escalado a agente humano con razon, resumen y nivel de urgencia (low, normal, high).
- Resistencia a inyeccion de prompt desde resultados de busqueda y paginas.
- Identificacion honesta como sistema de IA cuando se le pregunta directamente.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de soporte y escala a un humano mediante request_human_support cuando detecta quejas, asuntos de cuenta o peticiones explicitas de una persona, lo que reduce el riesgo de respuestas inadecuadas en casos sensibles.
- Asistente con informacion actual: para consultas sobre precios, tasas o resultados, invoca web_search y fetch_page, y responde citando fuente y fecha, lo que lo hace adecuado para aplicaciones donde la informacion caduca rapido.
- Asistente local en dispositivos: con 1,2B parametros y version GGUF Q8_0, puede ejecutarse en portatiles o equipos de borde sin GPU dedicada, util para aplicaciones de privacidad donde los datos no deben salir del dispositivo.
- Triaje de tickets: el modelo clasifica solicitudes y decide si requieren busqueda, respuesta directa o derivacion humana, con un resumen y urgencia que facilitan el enrutamiento en mesas de ayuda.
- Chatbot de sitio web con control de alcance: el prompt de sistema y las reglas de no inventar permiten desplegarlo en dominios acotados donde se prefiere una respuesta "no lo se" antes que una alucinacion.
- Prototipado rapido de agentes con herramientas: su formato de tool calling documentado y su tamano pequeno permiten iterar en pipelines de agentes sin costes elevados de inferencia.
- Filtro de seguridad conversacional: la instruccion de rechazar peticiones daninas y de no hacerse pasar por humano lo hace util como primera capa en aplicaciones de asistencia con requisitos de transparencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB.
- VRAM estimada en GGUF Q8_0: aproximadamente 1,3 GB para pesos, con un total practico de 2 a 3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); en centros de datos, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama usando el GGUF.
- Opciones de despliegue: Transformers con device_map="auto", llama.cpp y Ollama mediante el GGUF Q8_0, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Glaux 1.0 | 1,17B | no disponible | LFM Open License v1.0 | Hugging Face (Transformers y GGUF) | Asistente con tool calling y escalado humano |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base; sin el ajuste especifico de asistente |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun model card publica) | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens (segun model card publica) | Llama 3.2 Community License | Hugging Face | Alternativa generalista con contexto largo |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de resultados de benchmarks de Glaux 1.0 para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: aunque el modelo esta entrenado para decir cuando no sabe, sigue siendo un modelo de 1,2B y puede inventar detalles, especialmente fuera del dominio de asistencia.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de un modelo base, hereda los sesgos de este.
- Licencia: LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Uso fuera de alcance: no debe emplearse para decisiones medicas, legales o financieras, ni en despliegues donde el usuario crea que habla con una persona.
- Dependencia del prompt de sistema: el comportamiento de herramientas y de escalado depende del prompt publicado; modificarlo puede degradar la disciplina de uso.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de conversaciones largas.
- Formato de herramientas: el modelo espera un formato concreto de tool calling; integraciones que no respeten ese formato pueden producir llamadas malformadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Glaux-1.0
- Version GGUF: https://huggingface.co/Openwist/Glaux-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Perfil del autor: https://huggingface.co/Openwist
- Licencia LFM Open License v1.0: incluida en el repositorio como LICENSE
