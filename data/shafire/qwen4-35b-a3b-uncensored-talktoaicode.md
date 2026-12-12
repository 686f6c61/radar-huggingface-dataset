# shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE

## Resumen

Qwen4-35B-A3B-Uncensored-TALKTOAICODE es una edición de runtime en formato GGUF publicada por el usuario shafire sobre los pesos del modelo comunitario AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva del modelo original Qwen/Qwen4-35B-A3B. No se trata de un fine-tune nuevo: los tensores de pesos son idénticos a los del GGUF de origen y la única modificación es una plantilla de chat embebida con instrucciones orientadas a asistente y a flujos de agente, inspiradas en los proyectos TalkToAI Code y Agent Zero.

El paquete se distribuye como un único archivo GGUF con cuantización AD-IQ3_S de aproximadamente 31,1 GB, o bien como descarga dividida en dos fragmentos que contienen exactamente los mismos tensores. Según los metadatos del repositorio, el recuento de parámetros en safetensors es de 56.376.690.560, aunque el nombre comercial hace referencia a 35B y a una arquitectura con 3B de parámetros activos (MoE); el propio autor advierte de que el inspector de GGUF de Hugging Face puede mostrar un recuento distinto y remite a la documentación del modelo original.

Su relevancia es acotada y experimental: permite probar un modelo Qwen4 de gran tamaño en local con llama.cpp y una plantilla de agente preconfigurada, pero no se han publicado evaluaciones sistemáticas del paquete exacto. El autor reconoce que no se ha probado de extremo a extremo dentro de TalkToAI Code y que no hay mejoras de rendimiento demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; presumiblemente transformer MoE, sin confirmar en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 segun safetensors; el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ3_S (GGUF, ~31,1 GB); no se listan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico o dividido en dos shards), compatible con llama.cpp |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la documentacion proporcionada. El modelo base declarado es Qwen/Qwen4-35B-A3B, del que no se detallan en esta ficha ni el tipo de atencion, ni la composicion del dataset, ni si hubo RLHF o DPO. El nombre sugiere una arquitectura de mezcla de expertos con unos 3B de parametros activos, pero no hay confirmacion tecnica en los materiales consultados.

La modificacion introducida por shafire es exclusivamente de plantilla: se embebe una guia de estilo asistente y de agente (TalkToAI / Agent Zero) junto con una referencia de investigacion experimental denominada Quantum Key. El autor aclara de forma explicita que la inferencia es clasica, que no se ejecuta ninguna funcion cuantica antes de cada respuesta y que no se reclama simulacion cuantica ni mejora de calidad medida. Tambien indica que los pesos se mantienen intactos respecto al GGUF de AtomicChat (revision recompute-20261205, cuantizacion AD-IQ3_S).

## Capacidades

- Generacion de texto conversacional en local mediante llama.cpp y runtimes compatibles con GGUF.
- Asistencia a codigo: el paquete esta etiquetado como coding y orientado a flujos de desarrollo.
- Plantilla de chat embebida con instrucciones de asistente y de agente (estilo Agent Zero).
- Soporte de tool calling condicionado al host: el modelo no ejecuta herramientas por si mismo; el runtime debe proporcionarlas y controlarlas.
- Flujos de agente y razonamiento multi-paso guiados por la plantilla, sin evaluacion sistematica publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no confirmada; el autor indica que el soporte de vision no se ha evaluado para esta edicion.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el paquete esta pensado para entornos de desarrollo sin conexion; con ~31,1 GB en IQ3_S puede cargarse en estaciones de trabajo con suficiente RAM o VRAM y usarse como autocompletado o chat de codigo en el IDE.
- Experimentacion con agentes: la plantilla embebida incluye guia tipo Agent Zero, lo que facilita prototipar bucles de agente con tool calling siempre que el host implemente la ejecucion de herramientas.
- Investigacion sobre comportamiento de herramientas: el paper asociado compara cuando un modelo local deberia dejar de invocar herramientas; este paquete sirve como sujeto de prueba reproducible en ese tipo de estudios.
- Evaluacion de plantillas de chat: al mantener los pesos intactos, permite aislar el efecto de una plantilla de sistema personalizada frente al modelo base, util para investigacion de prompts.
- Despliegue en estaciones de trabajo con llama.cpp: integrable en aplicaciones de escritorio o servidores internos que ya usen llama.cpp o wrappers compatibles con GGUF.
- Pruebas de robustez y refusal: al estar etiquetado como uncensored, puede usarse en entornos controlados para estudiar comportamiento de rechazo, con la advertencia de que este aspecto no se ha evaluado sistematicamente.
- Docencia y divulgacion: util para demostrar el funcionamiento de un LLM local de gran tamano con cuantizacion agresiva y plantilla de agente en hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un unico smoke test con llama.cpp que respondio a una peticion aritmetica simple, y un estudio de evaluacion pareada sobre casos de herramientas que reporto 14 de 20 casos superados en Windows y 15 de 20 en Kaggle. Esos datos corresponden a casos de tool use, no a benchmarks estandar, y el propio autor advierte que no constituyen una evaluacion del paquete.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo IQ3_S ocupa ~31,1 GB; se necesita memoria adicional por encima del tamano del archivo para contexto y overhead del runtime. La division en dos shards no reduce el requisito de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, orientado a GPUs de clase profesional (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe integramente en GPUs de consumo de 24 GB; requeriria offloading parcial a RAM del sistema, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF que lean la plantilla de chat embebida; vLLM, TGI u Ollama no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del runtime, del offloading y del tamano de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE | 56,4B segun safetensors (nombre 35B) | no disponible | GGUF IQ3_S | Apache 2.0 | Plantilla de agente embebida, pesos sin cambios |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | mismo origen | no disponible | GGUF | no disponible | Fuente directa de los pesos |
| Qwen/Qwen4-35B-A3B | 35B segun nombre | no disponible | no disponible | no disponible | Modelo original, sin modificacion de plantilla |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Edicion experimental: el paquete exacto no se ha probado de extremo a extremo dentro de TalkToAI Code.
- Sin evaluacion sistematica de vision, refusal, tool use, velocidad ni calidad de razonamiento.
- El modelo no ejecuta herramientas por si mismo; el tool calling depende de que el host las proporcione y las controle.
- La plantilla puede ser sobrescrita por el sistema o la plantilla del host, alterando el comportamiento previsto.
- Etiqueta uncensored: mayor riesgo de contenido inapropiado o inseguro; revisar siempre el codigo y las acciones generadas.
- Riesgo de alucinacion inherente a los LLM, sin mitigaciones documentadas.
- Discrepancia entre el recuento de parametros de safetensors (56,4B) y el nombre del modelo (35B), no aclarada por el autor.
- La referencia a Quantum Key es solo textual: no hay computacion cuantica ni mejora de calidad medida.
- Licencia Apache 2.0, pero se remite a los terminos del modelo de origen; conviene revisar las condiciones del modelo base antes de uso comercial.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Revision fijada del GGUF de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/recompute-20261205/gguf
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de evaluacion pareada (PDF): https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf
- Paper en GitHub: https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md
- Artefactos de reproduccion: https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0
- TalkToAI Code: https://github.com/ResearchForumOnline/TalkToAi-Code
- AgentZERO: https://github.com/ResearchForumOnline/AgentZERO
- Funcion Quantum Key referenciada: https://github.com/ResearchForumOnline/AgentZERO/tree/2690116a1f6613ee5fb73ae01bd0ae2683321f8c/big_projects/quantum_key_solver
